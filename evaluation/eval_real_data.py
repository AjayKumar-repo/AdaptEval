# -*- coding: utf-8 -*-
"""
Evaluates all 4 fine-tuned models on the real Tamil patient complaint dataset.

Usage (from project root, with venv activated):
    python evaluation/eval_real_data.py

Reads:
    real_data/real_complaints_draft.csv   <- 200 real Tamil sentences
    models/xlmr/                          <- fine-tuned models
    models/mbert/
    models/indicbert/
    models/muril/

Writes:
    results/real_data_results.json
    results/real_data_results.csv
"""

import csv
import json
import os
import sys

import torch
from transformers import AutoModelForSequenceClassification, AutoTokenizer

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REAL_DATA_PATH = os.path.join(ROOT, "real_data", "real_complaints_draft.csv")
RESULTS_DIR = os.path.join(ROOT, "results")

MODELS = ["xlmr", "mbert", "indicbert", "muril"]
BATCH_SIZE = 32


def load_model(model_short_name):
    model_dir = os.path.join(ROOT, "models", model_short_name)
    model_dir = model_dir.replace("\\", "/")
    print(f"  Loading {model_short_name} from {model_dir}...")
    tokenizer = AutoTokenizer.from_pretrained(model_dir)
    model = AutoModelForSequenceClassification.from_pretrained(model_dir)
    device = "cuda" if torch.cuda.is_available() else "cpu"
    model.to(device)
    model.eval()
    return tokenizer, model, device


def predict_batch(texts, tokenizer, model, device):
    id2label = model.config.id2label
    results = []
    with torch.no_grad():
        for i in range(0, len(texts), BATCH_SIZE):
            batch = texts[i:i + BATCH_SIZE]
            enc = tokenizer(
                batch,
                padding=True,
                truncation=True,
                max_length=64,
                return_tensors="pt",
            ).to(device)
            logits = model(**enc).logits
            probs = torch.softmax(logits, dim=-1)
            confs, preds = torch.max(probs, dim=-1)
            for pred_id, conf in zip(preds.tolist(), confs.tolist()):
                results.append((id2label[pred_id], round(conf, 4)))
    return results


def load_real_data():
    rows = []
    with open(REAL_DATA_PATH, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            rows.append(row)
    print(f"Loaded {len(rows)} real examples.")
    return rows


def compute_metrics(rows, preds, model_name):
    """Compute accuracy overall and per style (F/I/C) and per department."""
    correct = 0
    by_style = {"F": {"correct": 0, "total": 0},
                "I": {"correct": 0, "total": 0},
                "C": {"correct": 0, "total": 0}}
    by_dept = {}
    failures = []

    for row, (pred, conf) in zip(rows, preds):
        true_dept = row["department"]
        style = row["style"]
        is_correct = (pred == true_dept)

        if is_correct:
            correct += 1
        else:
            if len(failures) < 20:
                failures.append({
                    "text": row["text"],
                    "true": true_dept,
                    "pred": pred,
                    "conf": conf,
                    "style": style,
                    "notes": row.get("notes", ""),
                })

        if style in by_style:
            by_style[style]["total"] += 1
            if is_correct:
                by_style[style]["correct"] += 1

        if true_dept not in by_dept:
            by_dept[true_dept] = {"correct": 0, "total": 0}
        by_dept[true_dept]["total"] += 1
        if is_correct:
            by_dept[true_dept]["correct"] += 1

    n = len(rows)
    return {
        "model": model_name,
        "overall_accuracy": round(correct / n, 4),
        "by_style": {
            style: {
                "accuracy": round(v["correct"] / v["total"], 4) if v["total"] else None,
                "correct": v["correct"],
                "total": v["total"],
            }
            for style, v in by_style.items()
        },
        "by_department": {
            dept: {
                "accuracy": round(v["correct"] / v["total"], 4) if v["total"] else None,
                "correct": v["correct"],
                "total": v["total"],
            }
            for dept, v in by_dept.items()
        },
        "failure_examples": failures,
    }


def main():
    os.makedirs(RESULTS_DIR, exist_ok=True)
    rows = load_real_data()
    texts = [r["text"] for r in rows]

    all_results = {}

    for model_name in MODELS:
        model_dir = os.path.join(ROOT, "models", model_name)
        if not os.path.exists(model_dir):
            print(f"\n[skip] {model_name}: models/{model_name}/ not found")
            continue

        print(f"\n--- Evaluating: {model_name} ---")
        tokenizer, model, device = load_model(model_name)
        preds = predict_batch(texts, tokenizer, model, device)
        metrics = compute_metrics(rows, preds, model_name)
        all_results[model_name] = metrics

        print(f"  Overall accuracy : {metrics['overall_accuracy']:.2%}")
        print(f"  Formal (F)       : {metrics['by_style']['F']['accuracy']:.2%}")
        print(f"  Informal (I)     : {metrics['by_style']['I']['accuracy']:.2%}")
        print(f"  Code-mixed (C)   : {metrics['by_style']['C']['accuracy']:.2%}")

        # Free GPU memory before loading next model
        del model
        torch.cuda.empty_cache()

    # Print comparison table
    print("\n" + "=" * 65)
    print("REAL DATA ACCURACY SUMMARY")
    print("=" * 65)
    print(f"{'Model':<12} {'Overall':<10} {'Formal':<10} {'Informal':<10} {'CodeMix':<10}")
    print("-" * 65)
    for name, res in all_results.items():
        print(
            f"{name:<12}"
            f"{res['overall_accuracy']:.2%}     "
            f"{res['by_style']['F']['accuracy']:.2%}     "
            f"{res['by_style']['I']['accuracy']:.2%}     "
            f"{res['by_style']['C']['accuracy']:.2%}"
        )

    # Save JSON
    json_path = os.path.join(RESULTS_DIR, "real_data_results.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(all_results, f, ensure_ascii=False, indent=2)

    # Save CSV summary
    csv_path = os.path.join(RESULTS_DIR, "real_data_results.csv")
    with open(csv_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["model", "overall", "formal_F", "informal_I", "codemix_C"])
        for name, res in all_results.items():
            writer.writerow([
                name,
                res["overall_accuracy"],
                res["by_style"]["F"]["accuracy"],
                res["by_style"]["I"]["accuracy"],
                res["by_style"]["C"]["accuracy"],
            ])

    print(f"\nResults saved to:\n  {json_path}\n  {csv_path}")


if __name__ == "__main__":
    main()
