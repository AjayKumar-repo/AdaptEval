# Superseded v1 scripts and results

Kept for the record only. Do not cite these numbers; use `results_v2/`.

- **Negation test:** it counted a failure only above 0.8 confidence. MuRIL "passed" 100% because its confidence never exceeded 0.12, while it chose the negated symptom's department in all 147 cases.
- **Checkpoint selection:** the best epoch was chosen by validation F1, which can reach 1.0 after one epoch, so the saved MuRIL and mBERT models were trained for a single epoch.
- **IndicBERT tokenizer:** Tamil vowel signs were stripped from the input.
- **Single seed**, no baseline and no significance tests.

The scripts expect the original folder layout and will not run from here.
