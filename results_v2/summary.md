# AdaptEval v2 results

Percent, mean ± SD over seeds.

| Model | Seeds | Learning rate | Validation loss |
|---|---|---|---|
| XLM-R | [42, 43, 44, 45, 46] | 5e-05 | 0.0002 (max 0.0003) |
| mBERT | [42, 43, 44, 45, 46] | 5e-05 | 0.0005 (max 0.0005) |
| IndicBERT | [42, 43, 44, 45, 46] | 5e-05 | 0.0032 (max 0.0101) |
| MuRIL | [42, 43, 44, 45, 46] | 5e-05 | 0.0071 (max 0.0072) |

| Measure | XLM-R | mBERT | IndicBERT | MuRIL | TF-IDF |
|---|---|---|---|---|---|
| Synthetic test accuracy | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 |
| Mean confidence on test | 100.0 ± 0.0 | 100.0 ± 0.0 | 99.7 ± 0.4 | 99.3 ± 0.0 | – |
| INV_SYNONYM | 69.9 ± 5.8 | 63.1 ± 3.2 | 40.5 ± 5.9 | 83.0 ± 0.7 | 68.7 |
| INV_CODEMIX | 45.2 ± 6.0 | 15.6 ± 4.6 | 14.6 ± 3.7 | 83.9 ± 1.4 | 10.9 |
| Negation (contrastive; 50 = ignores negation) | 50.1 ± 0.4 | 50.1 ± 0.7 | 49.7 ± 3.5 | 50.5 ± 0.4 | 50.0 |
| Negation, all 4 variants correct | 0.0 ± 0.0 | 0.0 ± 0.0 | 1.3 ± 1.3 | 0.0 ± 0.0 | 0.0 |
| Negation, negated symptom first | 49.3 ± 2.5 | 50.7 ± 2.4 | 46.3 ± 1.0 | 50.3 ± 1.1 | 50.0 |
| Negation, negated symptom last | 50.9 ± 3.0 | 49.5 ± 1.6 | 53.1 ± 6.2 | 50.8 ± 1.5 | 50.0 |
| Old negation sentences routed to negated dept | 100.0 ± 0.0 | 99.2 ± 0.9 | 94.7 ± 5.7 | 100.0 ± 0.0 | 100.0 |
| DIR_INTENSIFIER | 98.2 ± 4.1 | 99.6 ± 0.9 | 88.2 ± 10.8 | 100.0 ± 0.0 | 100.0 |
| INV_TYPO | 87.1 ± 3.4 | 93.7 ± 2.0 | 52.0 ± 9.5 | 79.8 ± 2.8 | 99.0 |
| MFT_DISTRACTOR | 44.9 ± 6.8 | 47.1 ± 5.7 | 50.4 ± 5.5 | 54.7 ± 5.5 | 48.0 |
| INV_WORDORDER | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 |
| Authored complaints, overall | 59.7 ± 4.3 | 42.6 ± 1.7 | 27.3 ± 6.8 | 76.0 ± 1.9 | 47.0 |
| Formal | 73.4 ± 5.0 | 62.9 ± 2.3 | 37.4 ± 9.4 | 83.1 ± 1.2 | 67.1 |
| Informal | 65.4 ± 5.9 | 47.4 ± 4.9 | 31.1 ± 7.1 | 71.1 ± 1.2 | 58.6 |
| Code-mixed | 37.0 ± 5.3 | 13.3 ± 5.1 | 11.0 ± 4.5 | 73.3 ± 3.9 | 10.0 |

## Exact McNemar tests (seed 42, Holm-corrected)

Test sentences share templates and symptoms, so they are not independent; treat p-values as approximate.

| Category | A | B | Only A right | Only B right | p | p (Holm) |
|---|---|---|---|---|---|---|
| INV_SYNONYM | XLM-R | mBERT | 21 | 5 | 0.00249 | 0.0424 |
| INV_SYNONYM | XLM-R | IndicBERT | 51 | 6 | 5.68e-10 | 1.53e-08 |
| INV_SYNONYM | XLM-R | MuRIL | 12 | 24 | 0.0652 | 0.913 |
| INV_SYNONYM | mBERT | IndicBERT | 40 | 11 | 5.7e-05 | 0.0012 |
| INV_SYNONYM | mBERT | MuRIL | 7 | 35 | 1.51e-05 | 0.000332 |
| INV_SYNONYM | IndicBERT | MuRIL | 9 | 66 | 7.66e-12 | 2.22e-10 |
| INV_CODEMIX | XLM-R | mBERT | 62 | 8 | 1.83e-11 | 5.11e-10 |
| INV_CODEMIX | XLM-R | IndicBERT | 68 | 6 | 2.14e-14 | 6.65e-13 |
| INV_CODEMIX | XLM-R | MuRIL | 0 | 50 | 1.78e-15 | 5.68e-14 |
| INV_CODEMIX | mBERT | IndicBERT | 16 | 8 | 0.152 | 1 |
| INV_CODEMIX | mBERT | MuRIL | 3 | 107 | 3.42e-28 | 1.2e-26 |
| INV_CODEMIX | IndicBERT | MuRIL | 1 | 113 | 1.11e-32 | 3.99e-31 |
| MFT_NEGATION_CONTRAST | XLM-R | mBERT | 30 | 27 | 0.791 | 1 |
| MFT_NEGATION_CONTRAST | XLM-R | IndicBERT | 43 | 35 | 0.428 | 1 |
| MFT_NEGATION_CONTRAST | XLM-R | MuRIL | 62 | 63 | 1 | 1 |
| MFT_NEGATION_CONTRAST | mBERT | IndicBERT | 47 | 42 | 0.672 | 1 |
| MFT_NEGATION_CONTRAST | mBERT | MuRIL | 40 | 44 | 0.744 | 1 |
| MFT_NEGATION_CONTRAST | IndicBERT | MuRIL | 52 | 61 | 0.452 | 1 |
| INV_TYPO | XLM-R | mBERT | 1 | 12 | 0.00342 | 0.0547 |
| INV_TYPO | XLM-R | IndicBERT | 33 | 6 | 1.43e-05 | 0.000329 |
| INV_TYPO | XLM-R | MuRIL | 11 | 9 | 0.824 | 1 |
| INV_TYPO | mBERT | IndicBERT | 41 | 3 | 1.62e-09 | 4.21e-08 |
| INV_TYPO | mBERT | MuRIL | 15 | 2 | 0.00235 | 0.0423 |
| INV_TYPO | IndicBERT | MuRIL | 4 | 29 | 1.09e-05 | 0.000262 |
| MFT_DISTRACTOR | XLM-R | mBERT | 17 | 20 | 0.743 | 1 |
| MFT_DISTRACTOR | XLM-R | IndicBERT | 11 | 22 | 0.0801 | 1 |
| MFT_DISTRACTOR | XLM-R | MuRIL | 11 | 25 | 0.0288 | 0.432 |
| MFT_DISTRACTOR | mBERT | IndicBERT | 15 | 23 | 0.256 | 1 |
| MFT_DISTRACTOR | mBERT | MuRIL | 15 | 26 | 0.117 | 1 |
| MFT_DISTRACTOR | IndicBERT | MuRIL | 17 | 20 | 0.743 | 1 |
| real | XLM-R | mBERT | 56 | 12 | 6.21e-08 | 1.55e-06 |
| real | XLM-R | IndicBERT | 81 | 13 | 3.6e-13 | 1.08e-11 |
| real | XLM-R | MuRIL | 11 | 40 | 5.7e-05 | 0.0012 |
| real | mBERT | IndicBERT | 40 | 16 | 0.00184 | 0.035 |
| real | mBERT | MuRIL | 7 | 80 | 8.26e-17 | 2.72e-15 |
| real | IndicBERT | MuRIL | 6 | 103 | 6.62e-24 | 2.25e-22 |
