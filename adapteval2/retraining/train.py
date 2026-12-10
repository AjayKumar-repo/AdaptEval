# -*- coding: utf-8 -*-
"""One run of the retraining experiment.

    python adapteval2/retraining/train.py --model muril --arm negation --seed 42

Same procedure as training/train_v2.py. The only difference is the data: arms other
than "base" add 600 training and 100 validation sentences. Writes results/<arm>/.
"""
import argparse
import json
import os
import shutil
import sys

import numpy as np
import pandas as pd
import torch

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "training"))
import train_v2 as T  # noqa: E402  (also puts evaluation/ on the path)
from suite import predict  # noqa: E402

ARMS = ["base", "ordinary", "negation", "codemix"]


def load_split(split, arm):
    df = pd.read_csv(os.path.join(ROOT, "data", f"{split}.csv"))
    if arm != "base":
        df = pd.concat([df, pd.read_csv(os.path.join(HERE, "data", f"{arm}_{split}.csv"))], ignore_index=True)
    return df


def new_tests():
    with open(os.path.join(HERE, "data", "new_tests.json"), encoding="utf-8") as f:
        d = json.load(f)
    return {k: d[k] for k in ("NEG2", "DISTRACTOR2")}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--arm", choices=ARMS, required=True)
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--lr", type=float, default=5e-5)  # chosen for all four models in 1.0
    args = ap.parse_args()

    cfg = T.get_model_config(args.model)
    T.set_seed(args.seed)
    with open(os.path.join(ROOT, "data", "label_map.json"), encoding="utf-8") as f:
        label_map = json.load(f)
    train_df, val_df = load_split("train", args.arm), load_split("val", args.arm)
    data, extra = T.load_eval_data(), new_tests()

    tok = T.load_tokenizer(cfg["hf_id"], args.model, **cfg.get("tokenizer_kwargs", {}))
    model = T.AutoModelForSequenceClassification.from_pretrained(
        cfg["hf_id"], num_labels=len(label_map), dtype=torch.float32,
        id2label={v: k for k, v in label_map.items()}, label2id=label_map, **cfg.get("model_kwargs", {}))
    ids = set(tok.all_special_ids)
    texts = list(train_df.text) + list(val_df.text) + T.all_texts(data) + [x["text"] for v in extra.values() for x in v]
    for enc in tok(texts, truncation=True, max_length=T.MAX_LENGTH)["input_ids"]:
        ids.update(enc)
    model.set_input_embeddings(T.CompactEmbedding(model.get_input_embeddings(), torch.tensor(sorted(ids))))

    def to_ds(df):
        ds = T.Dataset.from_pandas(df[["text", "label"]], preserve_index=False)
        return ds.map(lambda b: tok(b["text"], truncation=True, max_length=T.MAX_LENGTH), batched=True)

    run_dir = os.path.join(HERE, "runs", f"{args.arm}_{args.model}_{args.seed}")
    shutil.rmtree(run_dir, ignore_errors=True)
    trainer = T.Trainer(
        model=model,
        args=T.TrainingArguments(
            output_dir=run_dir, per_device_train_batch_size=cfg["batch_size"],
            gradient_accumulation_steps=cfg["grad_accum"], per_device_eval_batch_size=16,
            num_train_epochs=T.MAX_EPOCHS, learning_rate=args.lr, weight_decay=0.0,
            eval_strategy="epoch", save_strategy="epoch", save_total_limit=1, save_only_model=True,
            load_best_model_at_end=True, metric_for_best_model="eval_loss", greater_is_better=False,
            logging_steps=50, fp16=True, report_to="none", disable_tqdm=True, seed=args.seed),
        train_dataset=to_ds(train_df), eval_dataset=to_ds(val_df),
        data_collator=T.DataCollatorWithPadding(tok),
        callbacks=[T.EarlyStoppingCallback(T.PATIENCE, T.MIN_DELTA)])
    trainer.train()
    best = trainer.state.best_metric
    check = trainer.evaluate()["eval_loss"]
    assert abs(check - best) < 0.01, f"best checkpoint was not restored ({check} vs {best})"

    metrics, preds = T.evaluate(tok, model, label_map, data)
    for name, items in extra.items():
        y = np.array([label_map[x["department"]] for x in items])
        p, _ = predict([x["text"] for x in items], tok, model)
        preds[name] = {"pred": p.tolist(), "gold": y.tolist()}
        metrics[name] = float((p == y).mean())
    out = os.path.join(HERE, "results", args.arm)
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, f"{args.model}_seed{args.seed}.json")
    with open(path + ".tmp", "w", encoding="utf-8") as f:
        json.dump({"model": args.model, "arm": args.arm, "seed": args.seed, "lr": args.lr, "n_train": len(train_df),
                   "best_val_loss": best, "val_history": [[h["epoch"], h["eval_loss"]] for h in trainer.state.log_history if "eval_loss" in h],
                   "metrics": metrics, "predictions": preds}, f, ensure_ascii=False)
    os.replace(path + ".tmp", path)
    shutil.rmtree(run_dir, ignore_errors=True)
    print("METRICS", json.dumps({k: round(v, 4) for k, v in metrics.items()}))


if __name__ == "__main__":
    main()
