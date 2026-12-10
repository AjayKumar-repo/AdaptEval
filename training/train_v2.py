# -*- coding: utf-8 -*-
"""
Fine-tunes one model with one seed, then runs the full evaluation suite.

    python training/train_v2.py --model muril --seed 42 [--lr 5e-5] [--save-model] [--tag pilot]

Differences from train.py:
  * The best epoch is chosen by validation LOSS. Validation F1 reaches 1.0 after
    epoch 1 on this data, so choosing by F1 kept a barely trained model.
  * Up to MAX_EPOCHS with early stopping.
  * Tokenizers load through tokenization.load_tokenizer (IndicBERT fix).
  * Only vocabulary rows that occur in the data are held in memory. The other
    rows get zero gradient and no weight decay, so results are unaffected.

Writes results_v2/<tag>/<model>_seed<seed>.json (and models_v2/ with --save-model).
"""

import argparse
import json
import os
import shutil
import sys

import numpy as np
import pandas as pd
import torch
from datasets import Dataset
from sklearn.metrics import accuracy_score, f1_score
from torch import nn
from transformers import (
    AutoModelForSequenceClassification,
    DataCollatorWithPadding,
    EarlyStoppingCallback,
    Trainer,
    TrainingArguments,
    set_seed,
)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "evaluation"))

from model_registry import get_model_config  # noqa: E402
from suite import all_texts, evaluate, load_eval_data  # noqa: E402
from tokenization import load_tokenizer  # noqa: E402

MAX_LENGTH = 64
MAX_EPOCHS = 15
PATIENCE = 4  # IndicBERT plateaus for its first epochs
MIN_DELTA = 0.002


class CompactEmbedding(nn.Module):
    """Embedding restricted to the token ids in use. Unknown ids raise an error."""

    def __init__(self, full, ids):
        super().__init__()
        remap = torch.full((full.num_embeddings,), -1, dtype=torch.long)
        remap[ids] = torch.arange(len(ids))
        self.register_buffer("remap", remap, persistent=False)
        pad = full.padding_idx
        self.emb = nn.Embedding(len(ids), full.embedding_dim,
                                padding_idx=None if pad is None else int(remap[pad]))
        self.emb.weight.data.copy_(full.weight.data[ids])

    @property
    def weight(self):
        return self.emb.weight

    def forward(self, input_ids):
        return self.emb(self.remap[input_ids])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--lr", type=float, default=None)
    ap.add_argument("--epochs", type=int, default=MAX_EPOCHS)
    ap.add_argument("--tag", default="final")
    ap.add_argument("--save-model", action="store_true")
    ap.add_argument("--val-only", action="store_true", help="tuning runs: do not touch test data")
    args = ap.parse_args()

    cfg = get_model_config(args.model)
    lr = args.lr or cfg["lr"]
    set_seed(args.seed)

    with open(os.path.join(ROOT, "data", "label_map.json"), encoding="utf-8") as f:
        label_map = json.load(f)
    train_df, val_df = (pd.read_csv(os.path.join(ROOT, "data", f"{s}.csv")) for s in ("train", "val"))
    data = load_eval_data()

    tok = load_tokenizer(cfg["hf_id"], args.model, **cfg.get("tokenizer_kwargs", {}))
    model = AutoModelForSequenceClassification.from_pretrained(
        cfg["hf_id"], num_labels=len(label_map), dtype=torch.float32,
        id2label={v: k for k, v in label_map.items()}, label2id=label_map,
        **cfg.get("model_kwargs", {}))

    ids = set(tok.all_special_ids)
    texts = list(train_df.text) + list(val_df.text) + all_texts(data)
    for enc in tok(texts, truncation=True, max_length=MAX_LENGTH)["input_ids"]:
        ids.update(enc)
    ids = torch.tensor(sorted(ids))
    full = model.get_input_embeddings()
    n_params = sum(p.numel() for p in model.parameters())
    model.set_input_embeddings(CompactEmbedding(full, ids))
    if not args.save_model:
        del full
    print(f"{args.model} seed={args.seed} lr={lr}: {n_params/1e6:.1f}M params, "
          f"{len(ids)} vocabulary rows in use")

    def to_ds(df):
        ds = Dataset.from_pandas(df[["text", "label"]], preserve_index=False)
        return ds.map(lambda b: tok(b["text"], truncation=True, max_length=MAX_LENGTH), batched=True)

    def compute_metrics(p):
        pred = np.argmax(p[0], axis=-1)
        return {"accuracy": accuracy_score(p[1], pred), "f1_macro": f1_score(p[1], pred, average="macro")}

    run_dir = os.path.join(ROOT, "training_runs_v2", f"{args.tag}_{args.model}_{args.seed}_{lr}")
    shutil.rmtree(run_dir, ignore_errors=True)  # leftovers of a crashed attempt
    trainer = Trainer(
        model=model,
        args=TrainingArguments(
            output_dir=run_dir,
            per_device_train_batch_size=cfg["batch_size"],
            gradient_accumulation_steps=cfg["grad_accum"],
            per_device_eval_batch_size=16,
            num_train_epochs=args.epochs,
            learning_rate=lr,
            weight_decay=0.0,
            eval_strategy="epoch",
            save_strategy="epoch",
            save_total_limit=1,
            save_only_model=True,
            load_best_model_at_end=True,
            metric_for_best_model="eval_loss",
            greater_is_better=False,
            logging_steps=50,
            fp16=True,
            report_to="none",
            disable_tqdm=True,
            seed=args.seed,
        ),
        train_dataset=to_ds(train_df),
        eval_dataset=to_ds(val_df),
        data_collator=DataCollatorWithPadding(tok),
        compute_metrics=compute_metrics,
        callbacks=[EarlyStoppingCallback(PATIENCE, MIN_DELTA)],
    )
    trainer.train()
    history = [{k: h[k] for k in ("epoch", "eval_loss", "eval_f1_macro")}
               for h in trainer.state.log_history if "eval_loss" in h]
    best = trainer.state.best_metric
    check = trainer.evaluate()["eval_loss"]
    assert abs(check - best) < 0.01, f"best checkpoint was not restored ({check} vs {best})"

    result = {"model": args.model, "seed": args.seed, "lr": lr, "params": n_params,
              "best_val_loss": best, "val_history": history}
    if not args.val_only:
        result["metrics"], result["predictions"] = evaluate(tok, model, label_map, data)

    out_dir = os.path.join(ROOT, "results_v2", args.tag)
    os.makedirs(out_dir, exist_ok=True)
    name = f"{args.model}_seed{args.seed}" + (f"_lr{lr}" if args.val_only else "")
    with open(os.path.join(out_dir, name + ".json"), "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=1)
    print("VAL", [(round(h["epoch"]), round(h["eval_loss"], 4)) for h in history])
    print("METRICS", json.dumps({k: round(v, 4) for k, v in result.get("metrics", {}).items()}))

    if args.save_model:
        compact = model.get_input_embeddings()
        full.weight.data[ids] = compact.emb.weight.data.cpu()
        model.cpu()
        model.set_input_embeddings(full)
        dest = os.path.join(ROOT, "models_v2", args.model)
        model.save_pretrained(dest)
        tok.save_pretrained(dest)
        print("saved", dest)
    shutil.rmtree(run_dir, ignore_errors=True)


if __name__ == "__main__":
    main()
