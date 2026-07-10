# -*- coding: utf-8 -*-
"""
Runs a CheckList-style behavioral test suite against a fine-tuned
Tamil department-routing model.

Usage (from project root, with venv activated):
    python evaluation/run_checklist.py --model xlmr
    python evaluation/run_checklist.py --model mbert
    python evaluation/run_checklist.py --model indicbert
    python evaluation/run_checklist.py --model muril

Reads:
    models/<model>/               <- fine-tuned model + tokenizer + label_map.json
    data/checklist_seeds.json     <- behavioral test seed examples

Writes:
    results/<model>_checklist_results.json
"""

import argparse
import json
import os

import torch
from transformers import AutoModelForSequenceClassification, AutoTokenizer

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT, "data")
RESULTS_DIR = os.path.join(ROOT, "results")

BATCH_SIZE = 32
NEGATION_CONF_THRESHOLD = 0.8
MAX_FAILURE_EXAMPLES = 15


def parse_args():
    parser = argparse.ArgumentParser(description="Run CheckList behavioral tests for AdaptEval.")
    parser.add_argument(
        "--model",
        required=True,
        help="Short model name matching a folder in models/ (e.g. xlmr, mbert, indicbert, muril)",
    )
    return parser.parse_args()


def load_model(model_dir):
    print(f"Loading model from {model_dir} ...")
    model_dir = model_dir.replace("\\", "/")
    tokenizer = AutoTokenizer.from_pretrained(model_dir)
    model = AutoModelForSequenceClassification.from_pretrained(model_dir)
    device = "cuda" if torch.cuda.is_available() else "cpu"
    model.to(device)
    model.eval()
    print(f"Model loaded on {device}.")
    return tokenizer, model, device


def batch_predict(texts, tokenizer, model, device, batch_size=BATCH_SIZE):
    id2label = model.config.id2label
    results = []
    with torch.no_grad():
        for i in range(0, len(texts), batch_size):
            batch = texts[i:i + batch_size]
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
                results.append((id2label[pred_id], conf))
    return results


def run_invariance_test(name, examples, tokenizer, model, device):
    base_texts = [ex["base_text"] for ex in examples]
    variant_texts = [ex["text"] for ex in examples]

    base_preds = batch_predict(base_texts, tokenizer, model, device)
    variant_preds = batch_predict(variant_texts, tokenizer, model, device)

    n = len(examples)
    n_invariant = 0
    n_base_correct = 0
    failures = []

    for ex, (base_pred, base_conf), (var_pred, var_conf) in zip(examples, base_preds, variant_preds):
        invariant = (base_pred == var_pred)
        base_correct = (base_pred == ex["department"])

        if invariant:
            n_invariant += 1
        if base_correct:
            n_base_correct += 1

        if not invariant and len(failures) < MAX_FAILURE_EXAMPLES:
            failures.append({
                "department_label": ex["department"],
                "base_text": ex["base_text"],
                "base_pred": base_pred,
                "base_conf": round(base_conf, 4),
                "variant_text": ex["text"],
                "variant_pred": var_pred,
                "variant_conf": round(var_conf, 4),
            })

    return {
        "category": name,
        "n_examples": n,
        "invariance_rate": round(n_invariant / n, 4) if n else None,
        "base_accuracy": round(n_base_correct / n, 4) if n else None,
        "failure_examples": failures,
    }


def run_negation_test(examples, tokenizer, model, device):
    texts = [ex["text"] for ex in examples]
    preds = batch_predict(texts, tokenizer, model, device)

    n = len(examples)
    n_pass = 0
    failures = []

    for ex, (pred, conf) in zip(examples, preds):
        ignores_negation = (pred == ex["department"]) and (conf > NEGATION_CONF_THRESHOLD)
        passed = not ignores_negation

        if passed:
            n_pass += 1
        elif len(failures) < MAX_FAILURE_EXAMPLES:
            failures.append({
                "department_label": ex["department"],
                "text": ex["text"],
                "pred": pred,
                "conf": round(conf, 4),
            })

    return {
        "category": "MFT_NEGATION",
        "n_examples": n,
        "pass_rate": round(n_pass / n, 4) if n else None,
        "confidence_threshold": NEGATION_CONF_THRESHOLD,
        "failure_examples": failures,
    }


def run_distractor_test(examples, tokenizer, model, device):
    texts = [ex["text"] for ex in examples]
    preds = batch_predict(texts, tokenizer, model, device)

    n = len(examples)
    n_pass = 0
    n_fooled_by_distractor = 0
    failures = []

    for ex, (pred, conf) in zip(examples, preds):
        passed = (pred == ex["department"])
        if passed:
            n_pass += 1
        else:
            if pred == ex["distractor_department"]:
                n_fooled_by_distractor += 1
            if len(failures) < MAX_FAILURE_EXAMPLES:
                failures.append({
                    "text": ex["text"],
                    "department_label": ex["department"],
                    "distractor_department": ex["distractor_department"],
                    "pred": pred,
                    "conf": round(conf, 4),
                })

    return {
        "category": "MFT_DISTRACTOR",
        "n_examples": n,
        "pass_rate": round(n_pass / n, 4) if n else None,
        "fooled_by_distractor_rate": round(n_fooled_by_distractor / n, 4) if n else None,
        "failure_examples": failures,
    }


def main():
    args = parse_args()
    os.makedirs(RESULTS_DIR, exist_ok=True)

    model_dir = os.path.join(ROOT, "models", args.model)
    tokenizer, model, device = load_model(model_dir)

    with open(os.path.join(DATA_DIR, "checklist_seeds.json"), "r", encoding="utf-8") as f:
        seeds = json.load(f)

    all_results = {}

    print("\nRunning INV_SYNONYM (synonym-substitution invariance)...")
    all_results["INV_SYNONYM"] = run_invariance_test(
        "INV_SYNONYM", seeds["INV_SYNONYM"], tokenizer, model, device)

    print("Running INV_CODEMIX (code-mixed/Tanglish invariance)...")
    all_results["INV_CODEMIX"] = run_invariance_test(
        "INV_CODEMIX", seeds["INV_CODEMIX"], tokenizer, model, device)

    print("Running MFT_NEGATION (negation handling)...")
    all_results["MFT_NEGATION"] = run_negation_test(
        seeds["MFT_NEGATION"], tokenizer, model, device)

    print("Running DIR_INTENSIFIER (intensifier invariance)...")
    all_results["DIR_INTENSIFIER"] = run_invariance_test(
        "DIR_INTENSIFIER", seeds["DIR_INTENSIFIER"], tokenizer, model, device)

    print("Running INV_TYPO (typo robustness)...")
    all_results["INV_TYPO"] = run_invariance_test(
        "INV_TYPO", seeds["INV_TYPO"], tokenizer, model, device)

    print("Running MFT_DISTRACTOR (primary-intent under distraction)...")
    all_results["MFT_DISTRACTOR"] = run_distractor_test(
        seeds["MFT_DISTRACTOR"], tokenizer, model, device)

    print("Running INV_WORDORDER (symptom order invariance)...")
    all_results["INV_WORDORDER"] = run_invariance_test(
        "INV_WORDORDER", seeds["INV_WORDORDER"], tokenizer, model, device)

    # Print summary
    print("\n" + "=" * 60)
    print(f"CHECKLIST BEHAVIORAL TEST SUMMARY — model: {args.model}")
    print("=" * 60)

    for cat, res in all_results.items():
        print(f"\n[{cat}]  (n={res['n_examples']})")
        if "invariance_rate" in res:
            print(f"  Invariance rate : {res['invariance_rate']:.2%}")
            print(f"  Base accuracy   : {res['base_accuracy']:.2%}")
        if "pass_rate" in res:
            print(f"  Pass rate       : {res['pass_rate']:.2%}")
        if "fooled_by_distractor_rate" in res:
            print(f"  Fooled by distractor: {res['fooled_by_distractor_rate']:.2%}")
        print(f"  Failure examples shown: {len(res['failure_examples'])}")

    # Save results
    out_path = os.path.join(RESULTS_DIR, f"{args.model}_checklist_results.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump({"model_short_name": args.model, "results": all_results},
                  f, ensure_ascii=False, indent=2)

    print(f"\nFull results saved to: {out_path}")


if __name__ == "__main__":
    main()