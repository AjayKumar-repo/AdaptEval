# -*- coding: utf-8 -*-
"""
Fine-tunes a chosen multilingual/Indic encoder model for Tamil
patient-complaint -> department routing.

Usage (from project root, with venv activated):
    python training/train.py --model xlmr
    python training/train.py --model mbert
    python training/train.py --model indicbert
    python training/train.py --model muril

Valid --model values are defined in training/model_registry.py.

Outputs (per model):
    models/<model>/                  <- saved model + tokenizer
    models/<model>/eval_results.json
    models/<model>/label_map.json
"""

import argparse
import json
import os

import numpy as np
import pandas as pd
import torch
from datasets import Dataset
from sklearn.metrics import accuracy_score, precision_recall_fscore_support
from transformers import (
    AutoModelForSequenceClassification,
    AutoTokenizer,
    DataCollatorWithPadding,
    Trainer,
    TrainingArguments,
)

from model_registry import get_model_config

# ---------------------------------------------------------------------------
# Paths / config
# ---------------------------------------------------------------------------
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT, "data")

MAX_LENGTH = 64  # complaints are short sentences; keeps memory usage low
SEED = 42

# Conservative eval batch size, fine across all these model sizes on 4GB VRAM
PER_DEVICE_EVAL_BATCH_SIZE = 16


def load_split(name):
    path = os.path.join(DATA_DIR, f"{name}.csv")
    return pd.read_csv(path)


def parse_args():
    parser = argparse.ArgumentParser(description="Fine-tune an encoder model for AdaptEval.")
    parser.add_argument(
        "--model",
        required=True,
        help="Short model name from model_registry.py (e.g. xlmr, mbert, indicbert, muril)",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    cfg = get_model_config(args.model)

    model_out_dir = os.path.join(ROOT, "models", args.model)
    run_dir = os.path.join(ROOT, "training_runs", args.model)

    print(f"\n=== Fine-tuning: {cfg['display_name']} ({cfg['hf_id']}) ===\n")

    torch.manual_seed(SEED)

    with open(os.path.join(DATA_DIR, "label_map.json"), "r", encoding="utf-8") as f:
        label_map = json.load(f)
    id2label = {v: k for k, v in label_map.items()}
    label2id = label_map
    num_labels = len(label_map)

    print(f"Loaded label map with {num_labels} departments.")

    train_df = load_split("train")
    val_df = load_split("val")
    test_df = load_split("test")

    train_ds = Dataset.from_pandas(train_df[["text", "label"]], preserve_index=False)
    val_ds = Dataset.from_pandas(val_df[["text", "label"]], preserve_index=False)
    test_ds = Dataset.from_pandas(test_df[["text", "label"]], preserve_index=False)

    print(f"Train: {len(train_ds)} | Val: {len(val_ds)} | Test: {len(test_ds)}")

    tokenizer_kwargs = cfg.get("tokenizer_kwargs", {})
    tokenizer = AutoTokenizer.from_pretrained(cfg["hf_id"], **tokenizer_kwargs)

    def tokenize(batch):
        return tokenizer(
            batch["text"],
            truncation=True,
            max_length=MAX_LENGTH,
        )

    train_ds = train_ds.map(tokenize, batched=True)
    val_ds = val_ds.map(tokenize, batched=True)
    test_ds = test_ds.map(tokenize, batched=True)

    data_collator = DataCollatorWithPadding(tokenizer=tokenizer)

    model_kwargs = cfg.get("model_kwargs", {})
    model = AutoModelForSequenceClassification.from_pretrained(
    cfg["hf_id"],
    num_labels=num_labels,
    id2label=id2label,
    label2id=label2id,
    **model_kwargs,
    )

    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"Using device: {device}")
    if device == "cuda":
        print(f"GPU: {torch.cuda.get_device_name(0)}")

    def compute_metrics(eval_pred):
        logits, labels = eval_pred
        preds = np.argmax(logits, axis=-1)
        acc = accuracy_score(labels, preds)
        precision, recall, f1, _ = precision_recall_fscore_support(
            labels, preds, average="macro", zero_division=0
        )
        return {
            "accuracy": acc,
            "precision_macro": precision,
            "recall_macro": recall,
            "f1_macro": f1,
        }

    training_args = TrainingArguments(
        output_dir=run_dir,
        per_device_train_batch_size=cfg["batch_size"],
        per_device_eval_batch_size=PER_DEVICE_EVAL_BATCH_SIZE,
        gradient_accumulation_steps=cfg["grad_accum"],
        num_train_epochs=cfg["epochs"],
        learning_rate=cfg["lr"],
        eval_strategy="epoch",
        save_strategy="epoch",
        save_total_limit=2,
        load_best_model_at_end=True,
        metric_for_best_model="f1_macro",
        greater_is_better=True,
        logging_strategy="steps",
        logging_steps=20,
        fp16=torch.cuda.is_available(),
        report_to="none",
        seed=SEED,
    )

    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=train_ds,
        eval_dataset=val_ds,
        data_collator=data_collator,
        processing_class=tokenizer,
        compute_metrics=compute_metrics,
    )

    print("\nStarting training...\n")
    trainer.train()

    print("\nEvaluating on validation set (best checkpoint)...")
    val_metrics = trainer.evaluate(eval_dataset=val_ds)
    print(val_metrics)

    print("\nEvaluating on held-out test set...")
    test_metrics = trainer.evaluate(eval_dataset=test_ds, metric_key_prefix="test")
    print(test_metrics)

    # Save final model + tokenizer
    os.makedirs(model_out_dir, exist_ok=True)
    trainer.save_model(model_out_dir)
    tokenizer.save_pretrained(model_out_dir)

    # Save eval results + label map + model metadata alongside the model
    all_metrics = {
        "model_short_name": args.model,
        "hf_id": cfg["hf_id"],
        "display_name": cfg["display_name"],
        "params_millions": cfg["params_millions"],
        "val": val_metrics,
        "test": test_metrics,
    }
    with open(os.path.join(model_out_dir, "eval_results.json"), "w", encoding="utf-8") as f:
        json.dump(all_metrics, f, indent=2)

    with open(os.path.join(model_out_dir, "label_map.json"), "w", encoding="utf-8") as f:
        json.dump(label_map, f, ensure_ascii=False, indent=2)

    print(f"\nModel saved to: {model_out_dir}")


if __name__ == "__main__":
    main()