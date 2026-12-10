# -*- coding: utf-8 -*-
"""
Summarizes results_v2/final: mean +/- SD over seeds, a TF-IDF baseline, and exact
McNemar tests on seed 42 with Holm correction. Writes results_v2/summary.md.
"""

import glob
import itertools
import json
import os

import numpy as np
import pandas as pd
from scipy.stats import binomtest
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

from suite import ROOT, load_eval_data

MODELS = {"xlmr": "XLM-R", "mbert": "mBERT", "indicbert": "IndicBERT", "muril": "MuRIL"}
ROWS = [
    ("test_accuracy", "Synthetic test accuracy"), ("test_mean_confidence", "Mean confidence on test"),
    ("INV_SYNONYM", "INV_SYNONYM"), ("INV_CODEMIX", "INV_CODEMIX"),
    ("MFT_NEGATION_CONTRAST", "Negation (contrastive; 50 = ignores negation)"),
    ("MFT_NEGATION_CONTRAST_all4", "Negation, all 4 variants correct"),
    ("MFT_NEGATION_CONTRAST_neg_first", "Negation, negated symptom first"),
    ("MFT_NEGATION_CONTRAST_pos_first", "Negation, negated symptom last"),
    ("DIAG_routes_to_negated_dept", "Old negation sentences routed to negated dept"),
    ("DIR_INTENSIFIER", "DIR_INTENSIFIER"), ("INV_TYPO", "INV_TYPO"),
    ("MFT_DISTRACTOR", "MFT_DISTRACTOR"), ("INV_WORDORDER", "INV_WORDORDER"),
    ("real_accuracy", "Authored complaints, overall"), ("real_F", "Formal"),
    ("real_I", "Informal"), ("real_C", "Code-mixed"),
]


def baseline(data):
    train = pd.read_csv(os.path.join(ROOT, "data", "train.csv"))
    clf = make_pipeline(TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 4)),
                        LogisticRegression(max_iter=2000, C=10)).fit(train.text, train.department)
    P = lambda items, key="text": clf.predict([x[key] for x in items])
    gold = lambda items: np.array([x["department"] for x in items])
    out = {"test_accuracy": (P(data["test"]) == gold(data["test"])).mean()}
    ok, style = P(data["real"]) == gold(data["real"]), np.array([x["style"] for x in data["real"]])
    out["real_accuracy"] = ok.mean()
    out.update({f"real_{s}": ok[style == s].mean() for s in "FIC"})
    for name, items in data["seeds"].items():
        p = P(items)
        if name == "MFT_NEGATION":
            out["DIAG_routes_to_negated_dept"] = (p == gold(items)).mean()
        elif "base_text" in items[0]:
            out[name] = (p == P(items, "base_text")).mean()
        else:
            out[name] = (p == gold(items)).mean()
            if name == "MFT_NEGATION_CONTRAST":
                hit = pd.DataFrame({"ok": p == gold(items), "g": [x["group"] for x in items], "o": [x["order"] for x in items]})
                out[name + "_all4"] = hit.groupby("g").ok.all().mean()
                for o, v in hit.groupby("o").ok.mean().items():
                    out[f"{name}_{o}"] = v
    return out


def main():
    runs = {m: [json.load(open(f, encoding="utf-8")) for f in
                sorted(glob.glob(os.path.join(ROOT, "results_v2", "final", f"{m}_seed*.json")))] for m in MODELS}
    base = baseline(load_eval_data())
    L = ["# AdaptEval v2 results", "", "Percent, mean ± SD over seeds.", "",
         "| Model | Seeds | Learning rate | Validation loss |", "|---|---|---|---|"]
    for m, n in MODELS.items():
        v = [r["best_val_loss"] for r in runs[m]]
        L.append(f"| {n} | {[r['seed'] for r in runs[m]]} | {runs[m][0]['lr']} | {np.mean(v):.4f} (max {max(v):.4f}) |")
    L += ["", "| Measure | " + " | ".join(MODELS.values()) + " | TF-IDF |", "|---" * 6 + "|"]
    for key, label in ROWS:
        cells = []
        for m in MODELS:
            v = np.array([r["metrics"][key] for r in runs[m]]) * 100
            cells.append(f"{v.mean():.1f} ± {v.std(ddof=1) if len(v) > 1 else 0:.1f}")
        L.append(f"| {label} | " + " | ".join(cells) + (f" | {base[key]*100:.1f} |" if key in base else " | – |"))

    def ok(m, c):
        d = next(r for r in runs[m] if r["seed"] == 42)["predictions"][c]
        return np.array(d["pred"]) == np.array(d.get("base", d["gold"]))

    tests = []
    for c in ["INV_SYNONYM", "INV_CODEMIX", "MFT_NEGATION_CONTRAST", "INV_TYPO", "MFT_DISTRACTOR", "real"]:
        for a, b in itertools.combinations(MODELS, 2):
            x, y = ok(a, c), ok(b, c)
            n1, n2 = int((x & ~y).sum()), int((~x & y).sum())
            tests.append([c, MODELS[a], MODELS[b], n1, n2, binomtest(n1, n1 + n2).pvalue if n1 + n2 else 1.0])
    running = 0.0
    for i, t in enumerate(sorted(tests, key=lambda t: t[5])):
        running = max(running, min(1.0, t[5] * (len(tests) - i)))
        t.append(running)
    L += ["", "## Exact McNemar tests (seed 42, Holm-corrected)", "",
          "Test sentences share templates and symptoms, so they are not independent; treat p-values as approximate.", "",
          "| Category | A | B | Only A right | Only B right | p | p (Holm) |", "|---" * 7 + "|"]
    L += [f"| {c} | {a} | {b} | {n1} | {n2} | {p:.3g} | {h:.3g} |" for c, a, b, n1, n2, p, h in tests]
    out = os.path.join(ROOT, "results_v2", "summary.md")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
