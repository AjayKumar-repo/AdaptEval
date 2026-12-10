# AdaptEval 2: follow-up experiments

| Folder | What it contains |
|---|---|
| [`retraining/`](retraining/) | Retrains each model with 600 ordinary, negated or code-mixed sentences (4 arms × 4 models × 5 seeds = 80 runs) and tests on wording the added data does not contain. `RESULTS.md` is the planned analysis, `FOLLOWUP.md` the checks added after the results were seen. |
| [`department_analysis/`](department_analysis/) | Per-label accuracy and confusion matrices on the 200 authored sentences, from the saved `results_v2/final` predictions. Draws Fig. 2 of the paper. |

Both rebuild their tables from saved predictions without a GPU:

```bash
python adapteval2/retraining/analyze.py
python adapteval2/department_analysis/departments.py
python adapteval2/department_analysis/draw_confusion.py   # needs Pillow
```
