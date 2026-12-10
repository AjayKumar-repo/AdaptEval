# -*- coding: utf-8 -*-
"""Analysis of the retraining experiment. Written before the retrained models' results were seen.

    python adapteval2/retraining/analyze.py

Main comparisons (decision log, entry 39), each against the "ordinary" arm, per model:
  (a) negation arm on NEG2 (patterns not used in training), seen and new phrases
  (b) code-mixed arm on INV_CODEMIX, English phrases not used in training
  (c) negation and code-mixed arms on the 200 authored sentences
Bootstrap over seeds and groups of related sentences, Holm correction over all main comparisons.
Everything else is descriptive. Writes RESULTS.md.
"""
import glob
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

ARMS = ["base", "ordinary", "negation", "codemix"]
MODELS = {"xlmr": "XLM-R", "mbert": "mBERT", "indicbert": "IndicBERT", "muril": "MuRIL"}
R = 10000
rng = np.random.default_rng(1)

D = load_eval_data()
with open(os.path.join(HERE, "data", "new_tests.json"), encoding="utf-8") as f:
    NT = json.load(f)
HELD = set(NT["held_out_phrases"])
NEG2, DIS2, CM, SYN, REAL = NT["NEG2"], NT["DISTRACTOR2"], D["seeds"]["INV_CODEMIX"], D["seeds"]["INV_SYNONYM"], D["real"]
ITEMS = {"test": D["test"], "real": REAL, "NEG2": NEG2, "DISTRACTOR2": DIS2, **D["seeds"]}


def A(items, f):
    return np.array([f(x) for x in items])


# name: (test set, mask, cluster ids)
pair = lambda x: "|".join(sorted((x["phrase"], x["other_phrase"])))
VIEWS = {
    "NEG2, new patterns, seen phrases": ("NEG2", A(NEG2, lambda x: x["phrases"] == "seen"), A(NEG2, pair)),
    "NEG2, new patterns, new phrases": ("NEG2", A(NEG2, lambda x: x["phrases"] == "new"), A(NEG2, pair)),
    "INV_CODEMIX, new English phrases": ("INV_CODEMIX", A(CM, lambda x: x["symptom_ta"] in HELD), A(CM, lambda x: x["symptom_ta"])),
    "INV_CODEMIX, trained English phrases": ("INV_CODEMIX", A(CM, lambda x: x["symptom_ta"] not in HELD), A(CM, lambda x: x["symptom_ta"])),
    "Authored sentences": ("real", np.ones(len(REAL), bool), np.arange(len(REAL)).astype(str)),
    "Authored, formal": ("real", A(REAL, lambda x: x["style"] == "F"), np.arange(len(REAL)).astype(str)),
    "Authored, informal": ("real", A(REAL, lambda x: x["style"] == "I"), np.arange(len(REAL)).astype(str)),
    "Authored, code-mixed": ("real", A(REAL, lambda x: x["style"] == "C"), np.arange(len(REAL)).astype(str)),
    "DISTRACTOR2": ("DISTRACTOR2", np.ones(len(DIS2), bool), A(DIS2, pair)),
    "INV_SYNONYM": ("INV_SYNONYM", np.ones(len(SYN), bool), A(SYN, lambda x: x["symptom_ta"])),
    "Synthetic test": ("test", np.ones(len(D["test"]), bool), np.arange(len(D["test"])).astype(str)),
}
for c in ("illai_aanal", "illamal", "illa"):
    for k in ("seen", "new"):
        VIEWS[f"NEG2 {c}, {k} phrases"] = ("NEG2", A(NEG2, lambda x: x["construction"] == c and x["phrases"] == k), A(NEG2, pair))

runs = {}
for a in ARMS:
    for m in MODELS:
        fs = sorted(glob.glob(os.path.join(HERE, "results", a, f"{m}_seed*.json")))
        assert len(fs) == 5, f"{a} {m}: {len(fs)} of 5 runs finished"
        runs[a, m] = [json.load(open(p, encoding="utf-8")) for p in fs]


def ok(a, m, test):
    """seed x item correctness (invariance tests: same prediction as on the base sentence, as in the paper)"""
    return np.array([np.array(r["predictions"][test]["pred"]) == np.array(r["predictions"][test].get("base", r["predictions"][test]["gold"]))
                     for r in runs[a, m]], float)


def score(a, m, view):
    test, mask, _ = VIEWS[view]
    return ok(a, m, test)[:, mask].mean(1) * 100


def compare(a, b, m, view):
    """a - b in points, 95% CI and two-sided bootstrap p; same sentences, independent seeds"""
    test, mask, cl = VIEWS[view]
    ids = pd.factorize(cl[mask])[0]
    n = ids.max() + 1
    size = np.bincount(ids, minlength=n)
    S = {x: np.array([np.bincount(ids, weights=row, minlength=n) for row in ok(x, m, test)[:, mask]]) for x in (a, b)}
    w = rng.multinomial(n, np.ones(n) / n, R)
    boot = {x: np.einsum("rk,rk->r", (rng.multinomial(5, np.ones(5) / 5, R) / 5) @ S[x], w) / (w @ size) for x in (a, b)}
    d = (boot[a] - boot[b]) * 100
    p = min(1, 2 * min((d <= 0).sum() + 1, (d >= 0).sum() + 1) / (R + 1))
    return score(a, m, view).mean() - score(b, m, view).mean(), *np.percentile(d, [2.5, 97.5]), p


def tfidf(arm):
    tr = pd.read_csv(os.path.join(ROOT, "data", "train.csv"))
    if arm != "base":
        tr = pd.concat([tr, pd.read_csv(os.path.join(HERE, "data", f"{arm}_train.csv"))])
    clf = make_pipeline(TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 4)), LogisticRegression(max_iter=2000, C=10)).fit(tr.text, tr.department)
    out = {}
    for v, (test, mask, _) in VIEWS.items():
        items = ITEMS[test]
        gold = clf.predict([x["base_text"] for x in items]) if "base_text" in items[0] else A(items, lambda x: x["department"])
        out[v] = (clf.predict([x["text"] for x in items]) == gold)[mask].mean() * 100
    return out


MAIN = [("negation", "NEG2, new patterns, seen phrases"), ("negation", "NEG2, new patterns, new phrases"),
        ("codemix", "INV_CODEMIX, new English phrases"), ("negation", "Authored sentences"), ("codemix", "Authored sentences")]
rows = [[arm, view, m, *compare(arm, "ordinary", m, view)] for arm, view in MAIN for m in MODELS]
top = 0
for i, r in enumerate(sorted(rows, key=lambda r: r[6])):
    top = max(top, min(1, r[6] * (len(rows) - i)))
    r.append(top)

L = ["# Retraining experiment: results", "", "Percent; five seeds per model and training set.", "",
     f"## Main comparisons, against the same amount of ordinary data (Holm correction over {len(rows)})", "",
     "| Added data | Test | Model | Ordinary | With added data | Difference | 95% CI | Corrected p |", "|---|---|---|---|---|---|---|---|"]
for arm, view, m, d, lo, hi, p, q in rows:
    L.append(f"| {arm} | {view} | {MODELS[m]} | {score('ordinary', m, view).mean():.1f} | {score(arm, m, view).mean():.1f} | {d:+.1f} | {lo:.1f} to {hi:.1f} | {q:.3f}{' *' if q < .05 else ''} |")
L += ["", "## All scores (mean ± SD over seeds)"]
tf = {a: tfidf(a) for a in ARMS}
for v, (_, mask, _) in VIEWS.items():
    L += ["", f"### {v} (n = {mask.sum()})", "", "| Training data | " + " | ".join(MODELS.values()) + " | TF-IDF |", "|---" * 6 + "|"]
    for a in ARMS:
        L.append(f"| {a} | " + " | ".join(f"{score(a, m, v).mean():.1f} ± {score(a, m, v).std(ddof=1):.1f}" for m in MODELS) + f" | {tf[a][v]:.1f} |")
L += ["", "## Negation groups with all four variants correct", "", "| Training data | Phrases | " + " | ".join(MODELS.values()) + " |", "|---" * 6 + "|"]
g = A(NEG2, lambda x: x["group"])
for a in ARMS:
    for k in ("seen", "new"):
        sel = np.unique(g[VIEWS[f"NEG2, new patterns, {k} phrases"][1]])
        L.append(f"| {a} | {k} | " + " | ".join(
            f"{np.mean([[o[g == i].all() for i in sel] for o in ok(a, m, 'NEG2')]) * 100:.1f}" for m in MODELS) + " |")
with open(os.path.join(HERE, "RESULTS.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(L) + "\n")
print("\n".join(L))
