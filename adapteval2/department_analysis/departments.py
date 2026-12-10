# -*- coding: utf-8 -*-
"""Per-department accuracy and confusion matrices on the 200 authored sentences, from the saved
AdaptEval 1.0 predictions (results_v2/final, five seeds). No training. Writes DEPARTMENTS.md and confusion_<model>.csv."""
import json
import os
import sys

import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "evaluation"))
from suite import load_eval_data  # noqa: E402

LABEL = json.load(open(os.path.join(ROOT, "data", "label_map.json"), encoding="utf-8"))
NAME = {v: k for k, v in LABEL.items()}
DEPTS = sorted(LABEL, key=LABEL.get)
MODELS = {"xlmr": "XLM-R", "mbert": "mBERT", "indicbert": "IndicBERT", "muril": "MuRIL"}
real = load_eval_data()["real"]
gold = np.array([LABEL[x["department"]] for x in real])

preds = {}
for m in MODELS:
    preds[MODELS[m]] = []
    for s in range(42, 47):
        p = json.load(open(os.path.join(ROOT, "results_v2", "final", f"{m}_seed{s}.json"), encoding="utf-8"))["predictions"]["real"]
        assert p["gold"] == gold.tolist()
        preds[MODELS[m]].append(np.array(p["pred"]))
tr = pd.read_csv(os.path.join(ROOT, "data", "train.csv"))
clf = make_pipeline(TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 4)), LogisticRegression(max_iter=2000, C=10)).fit(tr.text, tr.department)
preds["TF-IDF"] = [np.array([LABEL[d] for d in clf.predict([x["text"] for x in real])])]

L = ["# Accuracy per department on the 200 authored sentences (%, mean over seeds; 20 sentences each)", "",
     "| Department | " + " | ".join(preds) + " |", "|---" * (len(preds) + 1) + "|"]
for k, d in enumerate(DEPTS):
    L.append(f"| {d} | " + " | ".join(f"{np.mean([(p == gold)[gold == k].mean() for p in ps]) * 100:.1f}" for ps in preds.values()) + " |")
L.append("| Overall | " + " | ".join(f"{np.mean([(p == gold).mean() for p in ps]) * 100:.1f}" for ps in preds.values()) + " |")
L += ["", "## Most frequent confusions (summed over seeds; share of that department's predictions)", ""]
for name, ps in preds.items():
    cm = sum(pd.crosstab(pd.Categorical(gold, range(10)), pd.Categorical(p, range(10)), dropna=False).values for p in ps)
    pd.DataFrame(cm, index=DEPTS, columns=DEPTS).to_csv(os.path.join(HERE, f"confusion_{name.replace('-', '').lower()}.csv"))
    off = [(cm[i, j], i, j) for i in range(10) for j in range(10) if i != j]
    top = sorted(off, reverse=True)[:4]
    pred_counts = cm.sum(0)
    L.append(f"- **{name}**: " + "; ".join(f"{DEPTS[i]} → {DEPTS[j]} {c / cm[i].sum() * 100:.0f}%" for c, i, j in top)
             + f". Most predicted: {DEPTS[pred_counts.argmax()]} ({pred_counts.max() / cm.sum() * 100:.0f}% of all predictions)")
open(os.path.join(HERE, "DEPARTMENTS.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
print("\n".join(L))
