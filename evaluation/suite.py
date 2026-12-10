# -*- coding: utf-8 -*-
"""
Evaluates one fine-tuned model on the synthetic test set, the behavioral suite
and the authored complaints, keeping every prediction for significance tests.
"""

import csv
import json
import os

import numpy as np
import torch

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _rows(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def load_eval_data():
    with open(os.path.join(ROOT, "data", "checklist_seeds.json"), encoding="utf-8") as f:
        seeds = json.load(f)
    return {
        "test": _rows("data", "test.csv"),
        "real": _rows("real_data", "real_complaints_draft.csv"),
        "seeds": seeds,
    }


def all_texts(data):
    texts = [r["text"] for r in data["test"] + data["real"]]
    for items in data["seeds"].values():
        for ex in items:
            texts.append(ex["text"])
            if "base_text" in ex:
                texts.append(ex["base_text"])
    return texts


def predict(texts, tokenizer, model, batch_size=32):
    model.eval()
    out = []
    with torch.no_grad():
        for i in range(0, len(texts), batch_size):
            enc = tokenizer(texts[i:i + batch_size], padding=True, truncation=True,
                            max_length=64, return_tensors="pt").to(model.device)
            out.append(torch.softmax(model(**enc).logits.float(), dim=-1).cpu().numpy())
    probs = np.concatenate(out)
    return probs.argmax(1), probs.max(1)


def evaluate(tokenizer, model, label_map, data):
    metrics, preds = {}, {}

    def run(name, items):
        y = np.array([label_map[x["department"]] for x in items])
        p, c = predict([x["text"] for x in items], tokenizer, model)
        preds[name] = {"pred": p.tolist(), "gold": y.tolist()}
        return y, p, c

    y, p, c = run("test", data["test"])
    metrics["test_accuracy"] = float((p == y).mean())
    metrics["test_mean_confidence"] = float(c.mean())

    y, p, _ = run("real", data["real"])
    style = np.array([x["style"] for x in data["real"]])
    metrics["real_accuracy"] = float((p == y).mean())
    for s in "FIC":
        metrics[f"real_{s}"] = float((p == y)[style == s].mean())

    for name, items in data["seeds"].items():
        y, p, _ = run(name, items)
        if name == "MFT_NEGATION":
            # No correct department exists for these sentences, so this is a
            # diagnostic only: how often the negated symptom still decides.
            metrics["DIAG_routes_to_negated_dept"] = float((p == y).mean())
        elif name == "MFT_NEGATION_CONTRAST":
            ok = p == y
            neg = np.array([label_map[x["negated_department"]] for x in items])
            groups = np.array([x["group"] for x in items])
            order = np.array([x["order"] for x in items])
            metrics[name] = float(ok.mean())
            metrics[name + "_all4"] = float(np.mean([ok[groups == g].all() for g in np.unique(groups)]))
            metrics[name + "_to_negated"] = float((p == neg).mean())
            for o in ("neg_first", "pos_first"):
                metrics[f"{name}_{o}"] = float(ok[order == o].mean())
        elif name == "MFT_DISTRACTOR":
            other = np.array([label_map[x["distractor_department"]] for x in items])
            metrics[name] = float((p == y).mean())
            metrics[name + "_to_distractor"] = float((p == other).mean())
        else:
            b, _ = predict([x["base_text"] for x in items], tokenizer, model)
            preds[name]["base"] = b.tolist()
            metrics[name] = float((p == b).mean())
    return metrics, preds
