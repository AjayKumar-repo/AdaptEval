<div align="center">

# AdaptEval

### Testing the Behavioral Adaptability of Multilingual Language Models in Low-Resource Tamil

[![Python 3.11](https://img.shields.io/badge/python-3.11-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![PyTorch 2.5](https://img.shields.io/badge/PyTorch-2.5.1-EE4C2C?logo=pytorch&logoColor=white)](https://pytorch.org/)
[![Transformers](https://img.shields.io/badge/%F0%9F%A4%97%20Transformers-5.11-FFD21E)](https://huggingface.co/docs/transformers)
[![Code: MIT](https://img.shields.io/badge/code-MIT-green)](LICENSE)
[![Data: CC BY 4.0](https://img.shields.io/badge/data-CC%20BY%204.0-lightgrey)](LICENSE-DATA.md)
[![Paper](https://img.shields.io/badge/paper-PDF-b31b1b)](paper/adapteval_ieee_v7.pdf)

**Four multilingual encoders score 100% on synthetic Tamil data.<br>On 200 separately authored sentences they score 27–76%, and none of them understands negation.**

[Paper](paper/adapteval_ieee_v7.pdf) ·
[Key findings](#key-findings) ·
[Results](#results) ·
[Quick start](#quick-start) ·
[Reproduce](#reproducing-the-results) ·
[Citation](#citation)

</div>

---

AdaptEval tests whether a fine-tuned model still responds correctly when a Tamil input is **reworded, code-mixed, misspelled or negated**. It fine-tunes four multilingual encoders on synthetic data, runs a CheckList-style behavioral suite, evaluates on 200 separately authored Tamil sentences, and tests whether targeted training data repairs the failures.

The example task routes short complaints to ten hospital departments, but the study is about **language behavior, not clinical performance**. The department labels are only a convenient ten-way classification task.

> [!IMPORTANT]
> **v2 replaces the results published here in July 2026.** The earlier negation result (MuRIL 100%) was an artifact of the test. See [`legacy_v1/`](legacy_v1/README.md) for what was wrong.

<p align="center">
  <img src="assets/results_overview.png" alt="Left: every model scores 100% on the synthetic test but 27.3% to 76.0% on authored sentences. Right: 600 negation examples raise accuracy on new negation wording from about 50% to 70.1% to 98.6%." width="100%">
</p>

## Key findings

| | Finding |
|---|---|
| 🎯 | **Synthetic accuracy hides failures.** Every system scores 100% on synthetic data, but the encoders score 27.3% to 76.0% on the authored sentences. mBERT and IndicBERT fall below a TF-IDF baseline. |
| 🚫 | **No model handles negation.** A system that ignores negation scores at most 50% on the contrastive test, and all four encoders score about 50%. |
| 🔁 | **Negation can be learned from 600 examples.** XLM-R (97.7%) and MuRIL (98.6%) handle new negation wording almost perfectly; mBERT and IndicBERT fail on the colloquial pattern. |
| 🌐 | **Code-mixed examples mostly add vocabulary.** Models learn the English phrases they are shown, with no significant gain on new ones. MuRIL is the most robust to code-mixing. |
| 🧭 | **No model uses a stated main problem.** On the redesigned distractor test every mean stays at or below 50%. |

## How it works

```mermaid
flowchart LR
    A["Synthetic Tamil data<br/>2,466 sentences"] --> B["Fine-tune 4 encoders<br/>XLM-R · mBERT · IndicBERT · MuRIL<br/>5 seeds each"]
    B --> C["Behavioral suite<br/>985 CheckList cases"]
    B --> D["200 authored sentences<br/>formal · informal · Tanglish"]
    C --> E["Retrain with 600 targeted sentences<br/>ordinary · negation · code-mixed<br/>80 runs"]
    D --> E
    E --> F["Cluster bootstrap + Holm correction<br/>20 planned comparisons"]
```

### What the tests look like

| Test | Input | Expected |
|---|---|---|
| **Negation (contrastive)** | காய்ச்சல் இல்லை, ஆனால் முழங்கால் வலி இருக்கிறது.<br/><sub>"No fever, but there is knee pain."</sub> | Orthopedics, not General Medicine |
| | முழங்கால் வலி இருக்கிறது, ஆனால் காய்ச்சல் இல்லை.<br/><sub>"There is knee pain, but no fever."</sub> | Orthopedics |
| **Code-mixing (invariance)** | எனக்கு காய்ச்சல் இருக்கிறது. → Doctor, எனக்கு fever இருக்கு. | Same label for both |

Each negation pair swaps the order of the two clauses, so a model that ignores the word இல்லை ("no") can get at most one of the pair right.

## Results

Mean ± SD over five seeds (42–46). TF-IDF is a character n-gram logistic regression baseline.

| Measure (%) | XLM-R | mBERT | IndicBERT | MuRIL | TF-IDF |
|---|:-:|:-:|:-:|:-:|:-:|
| Synthetic test accuracy | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 |
| **Authored sentences** | 59.7 ± 4.3 | 42.6 ± 1.7 | 27.3 ± 6.8 | **76.0 ± 1.9** | 47.0 |
| – Formal | 73.4 ± 5.0 | 62.9 ± 2.3 | 37.4 ± 9.4 | 83.1 ± 1.2 | 67.1 |
| – Informal | 65.4 ± 5.9 | 47.4 ± 4.9 | 31.1 ± 7.1 | 71.1 ± 1.2 | 58.6 |
| – Code-mixed | 37.0 ± 5.3 | 13.3 ± 5.1 | 11.0 ± 4.5 | 73.3 ± 3.9 | 10.0 |

<details>
<summary><b>Behavioral suite, all seven categories</b></summary>

| Measure (%) | XLM-R | mBERT | IndicBERT | MuRIL | TF-IDF |
|---|:-:|:-:|:-:|:-:|:-:|
| INV_SYNONYM | 69.9 ± 5.8 | 63.1 ± 3.2 | 40.5 ± 5.9 | 83.0 ± 0.7 | 68.7 |
| INV_CODEMIX | 45.2 ± 6.0 | 15.6 ± 4.6 | 14.6 ± 3.7 | 83.9 ± 1.4 | 10.9 |
| MFT_NEGATION (contrastive) | 50.1 ± 0.4 | 50.1 ± 0.7 | 49.7 ± 3.5 | 50.5 ± 0.4 | 50.0 |
| DIR_INTENSIFIER | 98.2 ± 4.1 | 99.6 ± 0.9 | 88.2 ± 10.8 | 100.0 ± 0.0 | 100.0 |
| INV_TYPO | 87.1 ± 3.4 | 93.7 ± 2.0 | 52.0 ± 9.5 | 79.8 ± 2.8 | 99.0 |
| MFT_DISTRACTOR | 44.9 ± 6.8 | 47.1 ± 5.7 | 50.4 ± 5.5 | 54.7 ± 5.5 | 48.0 |
| INV_WORDORDER | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 |

Significance tests and further measures are in [`results_v2/summary.md`](results_v2/summary.md). Per-example predictions for every run are in `results_v2/final/`.

</details>

### Retraining with targeted data

Each model is retrained with 600 added sentences (plus 100 for validation) that are ordinary, negated or code-mixed, five seeds each (80 runs). Targeted data is compared with the same amount of ordinary data, on wording the added sentences do not contain. The comparisons were fixed before training.

| Test (%) | Added data | XLM-R | mBERT | IndicBERT | MuRIL | TF-IDF |
|---|---|:-:|:-:|:-:|:-:|:-:|
| Negation, new wording | Ordinary | 49.9 | 49.8 | 47.3 | 51.0 | 50.0 |
| | Negation | **97.7** | **76.8** | **70.1** | **98.6** | 50.0 |
| Code-mixing, new English phrases | Ordinary | 39.2 | 15.7 | 14.9 | 82.4 | 9.8 |
| | Code-mixed | 68.2\* | 23.1 | 34.9 | 76.9 | 29.4 |
| Authored sentences | Ordinary | 60.8 | 40.6 | 29.6 | 76.4 | 48.5 |
| | Negation | 58.2 | 41.7 | 26.3 | 78.0 | 46.0 |
| | Code-mixed | 44.9\* | **56.6** | 43.2 | 77.8 | 60.0 |

**Bold:** significant against ordinary data after Holm correction over 20 comparisons.
\* Two of the five XLM-R code-mixed runs did not learn the task and always give one label, which passes every invariance test. Without them: 47.1 and 68.2.

Negation training does not improve accuracy on the authored sentences, because none of them denies one problem and reports another. Full results are in [`RESULTS.md`](adapteval2/retraining/RESULTS.md) (planned analysis) and [`FOLLOWUP.md`](adapteval2/retraining/FOLLOWUP.md) (checks added after the results were seen). When the original-data runs were repeated, 17 of 20 gave identical predictions; three IndicBERT runs differed (`repro_check.py`).

### Where the errors go

<details>
<summary><b>Confusion matrices on the 200 authored sentences (Fig. 2 of the paper)</b></summary>
<br>

<p align="center">
  <img src="assets/confusion_matrices.png" alt="Confusion matrices for MuRIL, XLM-RoBERTa, mBERT and IndicBERT, summed over five seeds, each row in percent." width="90%">
</p>

Summed over five seeds; each row sums to 100. The errors are systematic and differ between models: MuRIL sends Gynecology to Gastroenterology (18%) and Neurology to Orthopedics (19%), while IndicBERT assigns 34–38% of four other labels' sentences to Neurology. Per-label accuracy is in [`DEPARTMENTS.md`](adapteval2/department_analysis/DEPARTMENTS.md).

</details>

## Quick start

Requires Python 3.11 and a CUDA GPU (4 GB is enough).

```bash
git clone https://github.com/AjayKumar-repo/AdaptEval.git
cd AdaptEval
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install torch==2.5.1 --index-url https://download.pytorch.org/whl/cu121
pip install -r requirements.txt
```

IndicBERT is gated on Hugging Face: request access, then set `HF_TOKEN`.

> [!WARNING]
> Always load tokenizers with `load_tokenizer` from `training/tokenization.py`. With transformers 5.11, a plain `AutoTokenizer` strips Tamil vowel signs for IndicBERT, even after saving a corrected tokenizer.

## Reproducing the results

All tables can be rebuilt from the saved predictions, without a GPU:

```bash
python evaluation/summarize_v2.py                      # main results (Table II)
python adapteval2/retraining/analyze.py                # retraining experiment (Table IV)
python adapteval2/department_analysis/departments.py   # per-label accuracy and confusion matrices
```

On Windows, set `PYTHONIOENCODING=utf-8` first so the Tamil output can be printed.

<details>
<summary><b>Rerunning the training</b></summary>

Main experiment: learning-rate tuning, then 5 seeds × 4 models. Finished runs are skipped, so first move `results_v2/final` and `results_v2/pilot` elsewhere. It took about 1.5–2 hours on an RTX 3050 laptop GPU.

```bash
python training/run_all_v2.py
```

A single model:

```bash
python training/train_v2.py --model muril --seed 42 --lr 5e-5 --tag mytest
```

Retraining experiment: `python adapteval2/retraining/run_all.py` reruns all 80 runs (about 3 hours on the same GPU) and skips runs that already have a results file.

Use the data files as provided. `generate_dataset.py` does not give identical splits on every run, because it iterates over Python sets. The behavioral suite can be regenerated by running `generate_checklist_seeds.py`, `generate_checklist_seeds_extra.py` and `generate_negation_contrast.py` in that order.

</details>

## Repository structure

```
AdaptEval/
├── data/                        Synthetic splits, behavioral suite, label map
├── data_generation/             Lexicons, templates and generators
├── real_data/                   200 authored sentences (constructed, not patient records)
├── training/
│   ├── model_registry.py        Model ids and batch sizes
│   ├── tokenization.py          Tokenizer loading, with the IndicBERT fix
│   ├── train_v2.py              One model, one seed: train, then evaluate
│   └── run_all_v2.py            Full experiment: tuning, then 5 seeds × 4 models
├── evaluation/
│   ├── suite.py                 All test sets and metrics
│   └── summarize_v2.py          Tables, baseline and McNemar tests
├── results_v2/                  Behavioral test results reported in the paper
├── adapteval2/
│   ├── retraining/              Targeted-data experiment: data, 80 runs, analysis
│   └── department_analysis/     Per-label accuracy and confusion matrices (Fig. 2)
├── paper/                       The paper (PDF and Word)
├── assets/                      README figures and the script that draws them
└── legacy_v1/                   Superseded v1 scripts and results
```

## Data

| Set | Size | Description |
|---|---|---|
| Synthetic | 2,466 | 49 symptoms × 11 templates across 10 labels, split 1,722 / 365 / 379. All splits share the same symptoms and templates. |
| Behavioral suite | 985 | 7 CheckList categories. Negation uses the 300 cases under `MFT_NEGATION_CONTRAST`; the 147 older `MFT_NEGATION` sentences have no correct label and are a diagnostic only. Of the 97 word-order sentences, 64 also occur in the training set, so that category is a sanity check. |
| Authored sentences | 200 | 20 per label in three registers: formal Tamil (70), informal Tamil (70) and Tanglish (60). Written by Ajay Kumar A, a native Tamil speaker. Constructed examples, not patient records. |
| Retraining sets | 3 × 700 | Ordinary, negated and code-mixed sentences, with new test wording, in `adapteval2/retraining/data/`. |

> [!NOTE]
> *Correction (December 2026):* earlier versions of this README described the authored set as "real" patient complaints "authored with AI assistance". According to the author, both descriptions were wrong: the complaints are constructed, and no AI tools were used to write them.

## Limitations

The study covers one task in one language and four encoder models. The authored sentences are constructed and have no inter-annotator agreement. Test sentences share templates, so p-values are approximate.

> [!CAUTION]
> This is research code. It must not be used to route patients or for any clinical decision.

## Citation

If you use this work, please cite it. GitHub's **Cite this repository** button gives the same entry.

```bibtex
@misc{adapteval2026,
  title  = {AdaptEval: Testing the Behavioral Adaptability of Multilingual Language Models in Low-Resource Tamil},
  author = {Ajay Kumar A and S. Alex David},
  year   = {2026},
  note   = {https://github.com/AjayKumar-repo/AdaptEval}
}
```

## License

- **Code:** [MIT](LICENSE)
- **Data and results** (`data/`, `real_data/`, `results_v2/`, `adapteval2/retraining/data/`, `adapteval2/retraining/results/`, `adapteval2/department_analysis/` CSV and figures, `legacy_v1/results/`): [CC BY 4.0](LICENSE-DATA.md)
- **The paper** in `paper/` is covered by neither license; its copyright stays with the authors.

## Authors

**Ajay Kumar A** — B.Tech, AI/ML, Vel Tech Rangarajan Dr. Sagunthala R&D Institute of Science and Technology<br>
**Dr. S. Alex David** — Supervisor
