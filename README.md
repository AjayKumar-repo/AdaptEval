# AdaptEval

**Behavioral Testing Suite for Tamil Medical NLP**

AdaptEval is a behavioral evaluation framework that exposes a critical blind spot in multilingual NLP: models can achieve near-perfect accuracy on synthetic benchmarks while collapsing on real-world text. Using a department-routing task over Tamil medical symptom descriptions, this project fine-tunes four multilingual encoder models, subjects them to a CheckList-style battery of linguistic stress tests, and validates the findings against hand-verified real patient complaints.

---

## Key Finding

All four models reach **~100% accuracy** on a synthetic held-out test set. On real Tamil patient text, accuracy collapses to **31–74%**.

| Model | Synthetic Accuracy | Real-World Accuracy | Drop |
|---|---|---|---|
| XLM-RoBERTa | 100% | 67.5% | −32.5 pts |
| mBERT | 100% | 35.0% | −65.0 pts |
| IndicBERT | 99.7% | 31.0% | −68.7 pts |
| MuRIL | 100% | 74.0% | −26.0 pts |

Standard accuracy metrics cannot distinguish between these models — behavioral testing can.

---

## Overview

The project asks a simple question: *does a model that scores 100% actually understand the language, or is it pattern-matching to superficial cues?*

To answer this, AdaptEval:

1. Builds a synthetic Tamil medical symptom dataset spanning 10 hospital departments, with canonical, synonym, and Tanglish (code-mixed) variants of each symptom.
2. Fine-tunes four multilingual encoder models on a department-routing classification task.
3. Runs a 7-category CheckList-style behavioral test suite — synonym substitution, code-mixing, negation, intensifiers, typos, distractor symptoms, and word-order changes — all held out from training.
4. Validates behavioral predictions against 200 real, hand-verified Tamil patient complaints across formal, informal, and code-mixed registers.

---

## Models Evaluated

| Model | Developer | Parameters | Distinguishing Feature |
|---|---|---|---|
| XLM-RoBERTa-base | Meta AI | 270M | Large-scale multilingual CommonCrawl pretraining |
| mBERT | Google | 178M | Wikipedia pretraining, 104 languages |
| IndicBERT | AI4Bharat | 33M | ALBERT architecture, 12 Indic languages only |
| MuRIL | Google | 236M | 17 Indian languages + transliteration augmentation |

---

## Behavioral Test Results

| Test Category | XLM-R | mBERT | IndicBERT | MuRIL |
|---|---|---|---|---|
| INV_SYNONYM | 66.7% | 62.6% | 50.3% | **87.1%** |
| INV_CODEMIX | 49.7% | 16.3% | 7.5% | **83.0%** |
| MFT_NEGATION | 0.0% | 17.7% | 49.0% | **100%** |
| DIR_INTENSIFIER | 100% | 100% | 93.9% | 100% |
| INV_TYPO | 86.7% | **88.8%** | 86.7% | 82.7% |
| MFT_DISTRACTOR | 52.0% | **53.1%** | 48.0% | 46.9% |
| INV_WORDORDER | 100% | 100% | 100% | 100% |

**Notable findings:**
- **Negation is a universal weak point.** XLM-RoBERTa completely fails on negated Tamil symptoms (0%) — a routing error with real clinical consequences.
- **Pretraining strategy outweighs model size.** MuRIL (236M) outperforms the larger XLM-RoBERTa (270M) on 5 of 7 categories due to transliteration-augmented pretraining.
- **Distractor handling is unsolved.** All four models hover near-random (~50%) when a sentence contains an unrelated secondary symptom.
- **Behavioral scores predict real-world collapse.** MuRIL's strongest behavioral profile correctly predicted its best real-data performance; IndicBERT's 7.5% code-mix score foreshadowed its near-total real-world collapse on Tanglish input.

---

## Repository Structure

```
AdaptEval/
├── data/                    # Synthetic dataset (train/val/test) + checklist seeds
│   ├── train.csv
│   ├── val.csv
│   ├── test.csv
│   ├── checklist_seeds.json
│   └── label_map.json
├── data_generation/         # Scripts used to generate the synthetic dataset
│   ├── lexicons.py
│   ├── templates.py
│   ├── checklist_templates.py
│   ├── checklist_templates_extra.py
│   ├── generate_dataset.py
│   ├── generate_checklist_seeds.py
│   └── generate_checklist_seeds_extra.py
├── training/                # Model fine-tuning
│   ├── model_registry.py    # Config for all 4 models
│   └── train.py             # Fine-tuning entry point (--model flag)
├── evaluation/              # Behavioral + real-data evaluation
│   ├── run_checklist.py
│   └── eval_real_data.py
├── real_data/                # Hand-verified real Tamil patient complaints
│   └── real_complaints_draft.csv
├── results/                 # All evaluation outputs (JSON/CSV)
├── requirements.txt
└── .gitignore
```

> **Note:** Fine-tuned model checkpoints and training logs are excluded from version control due to size. See [Reproducing Results](#reproducing-results) below to regenerate them.

---

## Setup

**Requirements:** Python 3.11, CUDA-capable GPU recommended (CUDA 12.1 used in development)

```bash
git clone https://github.com/AjayKumar-repo/AdaptEval.git
cd AdaptEval

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

pip install -r requirements.txt
```

Some models (e.g., IndicBERT) are gated on Hugging Face Hub and require an access token:

```bash
export HF_TOKEN=your_huggingface_token   # Windows: set HF_TOKEN=your_huggingface_token
```

---

## Usage

### 1. Generate the synthetic dataset
```bash
python data_generation/generate_dataset.py
python data_generation/generate_checklist_seeds.py
python data_generation/generate_checklist_seeds_extra.py
```

### 2. Fine-tune a model
```bash
python training/train.py --model xlmr       # options: xlmr, mbert, indicbert, muril
```

### 3. Run behavioral tests
```bash
python evaluation/run_checklist.py --model xlmr
```

### 4. Evaluate on real data
```bash
python evaluation/eval_real_data.py --model xlmr
```

Results are written to `results/` as JSON and CSV.

---

## Reproducing Results

Trained checkpoints and training logs are not included in this repository (see `.gitignore`). To reproduce the full results table, run the training step above for each of the four models, then run both evaluation scripts against each. Expect roughly 15–30 minutes per model on a single consumer GPU (e.g., RTX 3050), excluding data generation.

---

## Dataset Details

- **Synthetic data:** 2,466 examples generated from 11 templates across 10 departments (General Medicine, Cardiology, Orthopedics, ENT, Dermatology, Gastroenterology, Pediatrics, Gynecology, Neurology, Ophthalmology), split 1,722 / 365 / 379 (train/val/test), stratified by department.
- **Behavioral test cases:** 832 examples across 7 categories, fully held out from training.
- **Real-world validation set:** 200 real Tamil patient complaints (20 per department) across three registers — formal Tamil, informal Tamil, and Tanglish — authored with AI assistance and verified by a native Tamil speaker.

---

## Roadmap

- [ ] McNemar's significance testing across model pairs
- [ ] Second annotator + inter-annotator agreement (Cohen's Kappa) on the real-data set
- [ ] LLM comparison pipeline (Qwen, Sarvam) alongside fine-tuned encoders
- [ ] Migration of accompanying paper to the official IEEE JBHI template

---

## Citation

If you use this work, please cite:

```bibtex
@misc{adapteval2026,
  title  = {AdaptEval: Behavioral Testing Suite for Tamil Medical NLP},
  author = {Ajay Kumar},
  year   = {2026},
  note   = {https://github.com/AjayKumar-repo/AdaptEval}
}
```

---

## License

*Add your chosen license here (e.g., MIT, Apache 2.0). See [choosealicense.com](https://choosealicense.com) if undecided.*

---

## Author

**Ajay Kumar** — B.Tech, AI/ML, Vel Tech Rangarajan Dr. Sagunthala R&D Institute of Science and Technology
