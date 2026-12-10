# -*- coding: utf-8 -*-
"""Compares the 20 repeated runs on the original data with the AdaptEval 1.0 runs. Read-only; prints a table."""
import glob, json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
old = {}
for p in glob.glob(os.path.join(ROOT, "results_v2", "final", "**", "*.json"), recursive=True):
    d = json.load(open(p, encoding="utf-8"))
    if isinstance(d, dict) and "predictions" in d:
        old[d["model"], d["seed"]] = d
print("| Model | Seed | Changed predictions (all shared test sets) | Validation loss 1.0 / repeat | Synthetic 1.0 / repeat | Authored 1.0 / repeat |\n|---|---|---|---|---|---|")
for m in ("xlmr", "mbert", "indicbert", "muril"):
    for s in range(42, 47):
        n = json.load(open(os.path.join(HERE, "results", "base", f"{m}_seed{s}.json"), encoding="utf-8")); o = old[m, s]
        sets = [k for k in o["predictions"] if k in n["predictions"]]
        ch = sum(int((np.array(o["predictions"][k]["pred"]) != np.array(n["predictions"][k]["pred"])).sum()) for k in sets)
        tot = sum(len(o["predictions"][k]["pred"]) for k in sets)
        v = lambda k: f"{o['metrics'][k]*100:.1f} / {n['metrics'][k]*100:.1f}"
        print(f"| {m} | {s} | {ch} of {tot} | {o.get('best_val_loss', float('nan')):.5f} / {n['best_val_loss']:.5f} | {v('test_accuracy')} | {v('real_accuracy')} |")
