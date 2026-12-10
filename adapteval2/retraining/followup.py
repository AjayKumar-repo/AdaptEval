# -*- coding: utf-8 -*-
"""Follow-up checks, written AFTER RESULTS.md was seen. Descriptive only; they do not replace the planned analysis.

Two XLM-R code-mixed runs did not learn the task and give one constant answer. Such a model passes every
invariance test, so this script (1) finds failed runs, (2) adds accuracy against the correct label,
(3) repeats the scores without failed runs, (4) splits the distractor test by order. Writes FOLLOWUP.md.
"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), "evaluation"))
from suite import load_eval_data  # noqa: E402

D = load_eval_data()
NT = json.load(open(os.path.join(HERE, "data", "new_tests.json"), encoding="utf-8"))
LABEL = json.load(open(os.path.join(os.path.dirname(os.path.dirname(HERE)), "data", "label_map.json"), encoding="utf-8"))  # predictions are label ids
ARMS, MODELS, SEEDS = ["base", "ordinary", "negation", "codemix"], ["xlmr", "mbert", "indicbert", "muril"], range(42, 47)
CM = D["seeds"]["INV_CODEMIX"]
new = np.array([x["symptom_ta"] in NT["held_out_phrases"] for x in CM])
gold = np.array([LABEL[x["department"]] for x in CM])
style = np.array([x["style"] for x in D["real"]])
DIS = NT["DISTRACTOR2"]
first = np.array([x["text"].find(x["phrase"]) < x["text"].find(x["other_phrase"]) for x in DIS])
other = np.array([LABEL[x["other_department"]] for x in DIS])
runs = {(a, m, s): json.load(open(os.path.join(HERE, "results", a, f"{m}_seed{s}.json"), encoding="utf-8"))["predictions"]
        for a in ARMS for m in MODELS for s in SEEDS}
arr = lambda p, t, k="pred": np.array(p[t][k])
acc = lambda p, t: arr(p, t) == arr(p, t, "gold")

L = ["# Follow-up checks (post hoc, descriptive)", "", "## Runs below 99% on the synthetic test", "",
     "| Training data | Model | Seed | Synthetic test | Different answers given | Authored |", "|---|---|---|---|---|---|"]
failed = set()
for k, p in runs.items():
    t, n = acc(p, "test").mean() * 100, len(set(p["test"]["pred"]))
    if t < 99:
        L.append(f"| {k[0]} | {k[1]} | {k[2]} | {t:.1f} | {n} | {acc(p, 'real').mean() * 100:.1f} |")
    if n == 1:
        failed.add(k)
COLS = {
    "New English: unchanged": lambda p: (arr(p, "INV_CODEMIX") == arr(p, "INV_CODEMIX", "base"))[new],
    "New English: correct": lambda p: (arr(p, "INV_CODEMIX") == gold)[new],
    "Trained English: correct": lambda p: (arr(p, "INV_CODEMIX") == gold)[~new],
    "Authored": lambda p: acc(p, "real"),
    "Formal": lambda p: acc(p, "real")[style == "F"],
    "Informal": lambda p: acc(p, "real")[style == "I"],
    "Code-mixed": lambda p: acc(p, "real")[style == "C"],
    "NEG2": lambda p: acc(p, "NEG2"),
    "DISTRACTOR2": lambda p: acc(p, "DISTRACTOR2"),
    "main first": lambda p: acc(p, "DISTRACTOR2")[first],
    "main last": lambda p: acc(p, "DISTRACTOR2")[~first],
    "chose other phrase": lambda p: arr(p, "DISTRACTOR2") == other,
}
for title, skip in (("All five seeds", set()), ("Without runs that give one constant answer", failed)):
    L += ["", f"## {title}", "", "| Model | Training data | Runs | " + " | ".join(COLS) + " |", "|---" * (3 + len(COLS)) + "|"]
    for m in MODELS:
        for a in ARMS:
            ps = [runs[a, m, s] for s in SEEDS if (a, m, s) not in skip]
            if skip and len(ps) == 5:
                continue
            L.append(f"| {m} | {a} | {len(ps)} | " + " | ".join(f"{np.mean([f(p).mean() for p in ps]) * 100:.1f}" for f in COLS.values()) + " |")
L += ["", f"New English phrases: {new.sum()} sentences from {len({x['symptom_ta'] for x in CM if x['symptom_ta'] in NT['held_out_phrases']})} phrases."]
open(os.path.join(HERE, "FOLLOWUP.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
print("\n".join(L))
