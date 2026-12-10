# Synthetic data and behavioral suite

| File | Contents |
|---|---|
| `train.csv`, `val.csv`, `test.csv` | 2,466 synthetic Tamil sentences (1,722 / 365 / 379), built from 49 symptoms and 11 templates across 10 labels. All splits share the same symptoms and templates. |
| `checklist_seeds.json` | The behavioral suite: 985 scored cases in 7 categories, keyed by test name (`INV_SYNONYM`, `INV_CODEMIX`, `MFT_NEGATION_CONTRAST`, ...). `MFT_NEGATION` is the older negation set and is a diagnostic only. |
| `label_map.json` | Label name to id. |

Use these files as provided: `data_generation/generate_dataset.py` does not give identical splits on every run. Licensed under [CC BY 4.0](../LICENSE-DATA.md).
