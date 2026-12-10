# Retraining experiment: results

Percent; five seeds per model and training set.

## Main comparisons, against the same amount of ordinary data (Holm correction over 20)

| Added data | Test | Model | Ordinary | With added data | Difference | 95% CI | Corrected p |
|---|---|---|---|---|---|---|---|
| negation | NEG2, new patterns, seen phrases | XLM-R | 49.9 | 98.3 | +48.4 | 47.3 to 49.4 | 0.004 * |
| negation | NEG2, new patterns, seen phrases | mBERT | 49.8 | 77.3 | +27.5 | 23.7 to 31.3 | 0.004 * |
| negation | NEG2, new patterns, seen phrases | IndicBERT | 47.0 | 71.6 | +24.6 | 19.6 to 30.3 | 0.004 * |
| negation | NEG2, new patterns, seen phrases | MuRIL | 51.2 | 99.3 | +48.1 | 46.9 to 49.2 | 0.004 * |
| negation | NEG2, new patterns, new phrases | XLM-R | 49.8 | 97.1 | +47.3 | 45.9 to 48.8 | 0.004 * |
| negation | NEG2, new patterns, new phrases | mBERT | 49.7 | 76.2 | +26.5 | 22.9 to 29.9 | 0.004 * |
| negation | NEG2, new patterns, new phrases | IndicBERT | 47.5 | 68.6 | +21.0 | 15.6 to 27.2 | 0.004 * |
| negation | NEG2, new patterns, new phrases | MuRIL | 50.8 | 98.0 | +47.2 | 45.8 to 48.5 | 0.004 * |
| codemix | INV_CODEMIX, new English phrases | XLM-R | 39.2 | 68.2 | +29.0 | 2.7 to 58.0 | 0.320 |
| codemix | INV_CODEMIX, new English phrases | mBERT | 15.7 | 23.1 | +7.5 | -10.6 to 28.2 | 1.000 |
| codemix | INV_CODEMIX, new English phrases | IndicBERT | 14.9 | 34.9 | +20.0 | 0.4 to 40.0 | 0.428 |
| codemix | INV_CODEMIX, new English phrases | MuRIL | 82.4 | 76.9 | -5.5 | -15.7 to 2.0 | 1.000 |
| negation | Authored sentences | XLM-R | 60.8 | 58.2 | -2.6 | -8.5 to 3.2 | 1.000 |
| negation | Authored sentences | mBERT | 40.6 | 41.7 | +1.1 | -3.4 to 5.6 | 1.000 |
| negation | Authored sentences | IndicBERT | 29.6 | 26.3 | -3.3 | -9.4 to 3.0 | 1.000 |
| negation | Authored sentences | MuRIL | 76.4 | 78.0 | +1.6 | -1.7 to 4.9 | 1.000 |
| codemix | Authored sentences | XLM-R | 60.8 | 44.9 | -15.9 | -41.6 to 8.7 | 1.000 |
| codemix | Authored sentences | mBERT | 40.6 | 56.6 | +16.0 | 10.0 to 22.0 | 0.004 * |
| codemix | Authored sentences | IndicBERT | 29.6 | 43.2 | +13.6 | 4.4 to 23.1 | 0.062 |
| codemix | Authored sentences | MuRIL | 76.4 | 77.8 | +1.4 | -2.4 to 5.4 | 1.000 |

## All scores (mean ± SD over seeds)

### NEG2, new patterns, seen phrases (n = 600)

| Training data | XLM-R | mBERT | IndicBERT | MuRIL | TF-IDF |
|---|---|---|---|---|---|
| base | 49.8 ± 0.4 | 49.4 ± 0.3 | 44.3 ± 12.1 | 50.9 ± 0.8 | 50.0 |
| ordinary | 49.9 ± 0.3 | 49.8 ± 0.2 | 47.0 ± 4.3 | 51.2 ± 0.9 | 50.0 |
| negation | 98.3 ± 1.0 | 77.3 ± 4.6 | 71.6 ± 4.4 | 99.3 ± 0.6 | 50.0 |
| codemix | 34.3 ± 21.3 | 50.1 ± 0.6 | 50.3 ± 2.0 | 50.8 ± 0.4 | 50.0 |

### NEG2, new patterns, new phrases (n = 600)

| Training data | XLM-R | mBERT | IndicBERT | MuRIL | TF-IDF |
|---|---|---|---|---|---|
| base | 49.6 ± 0.2 | 49.9 ± 0.5 | 46.0 ± 10.0 | 50.8 ± 0.1 | 50.0 |
| ordinary | 49.8 ± 0.5 | 49.7 ± 0.4 | 47.5 ± 4.5 | 50.8 ± 0.3 | 50.0 |
| negation | 97.1 ± 1.2 | 76.2 ± 4.2 | 68.6 ± 4.5 | 98.0 ± 1.3 | 50.0 |
| codemix | 34.1 ± 22.0 | 49.8 ± 0.6 | 49.4 ± 4.4 | 50.5 ± 0.6 | 50.0 |

### INV_CODEMIX, new English phrases (n = 51)

| Training data | XLM-R | mBERT | IndicBERT | MuRIL | TF-IDF |
|---|---|---|---|---|---|
| base | 43.5 ± 4.9 | 16.5 ± 5.6 | 19.6 ± 6.9 | 81.2 ± 1.8 | 9.8 |
| ordinary | 39.2 ± 5.5 | 15.7 ± 8.0 | 14.9 ± 8.2 | 82.4 ± 3.1 | 9.8 |
| negation | 43.9 ± 5.3 | 16.5 ± 6.0 | 17.3 ± 7.4 | 83.9 ± 2.9 | 9.8 |
| codemix | 68.2 ± 29.4 | 23.1 ± 2.9 | 34.9 ± 11.3 | 76.9 ± 2.6 | 29.4 |

### INV_CODEMIX, trained English phrases (n = 96)

| Training data | XLM-R | mBERT | IndicBERT | MuRIL | TF-IDF |
|---|---|---|---|---|---|
| base | 46.0 ± 7.9 | 15.2 ± 4.3 | 14.0 ± 3.8 | 85.4 ± 1.6 | 11.5 |
| ordinary | 45.2 ± 4.8 | 11.9 ± 5.0 | 12.9 ± 5.5 | 83.8 ± 3.9 | 11.5 |
| negation | 48.1 ± 6.0 | 13.5 ± 4.5 | 12.1 ± 2.3 | 86.9 ± 0.9 | 11.5 |
| codemix | 98.3 ± 1.6 | 82.7 ± 9.7 | 86.5 ± 15.4 | 100.0 ± 0.0 | 92.7 |

### Authored sentences (n = 200)

| Training data | XLM-R | mBERT | IndicBERT | MuRIL | TF-IDF |
|---|---|---|---|---|---|
| base | 59.7 ± 4.3 | 42.6 ± 1.7 | 26.9 ± 7.0 | 76.0 ± 1.9 | 47.0 |
| ordinary | 60.8 ± 2.0 | 40.6 ± 2.6 | 29.6 ± 3.9 | 76.4 ± 1.4 | 48.5 |
| negation | 58.2 ± 5.2 | 41.7 ± 2.2 | 26.3 ± 4.3 | 78.0 ± 1.0 | 46.0 |
| codemix | 44.9 ± 31.9 | 56.6 ± 2.2 | 43.2 ± 8.5 | 77.8 ± 0.6 | 60.0 |

### Authored, formal (n = 70)

| Training data | XLM-R | mBERT | IndicBERT | MuRIL | TF-IDF |
|---|---|---|---|---|---|
| base | 73.4 ± 5.0 | 62.9 ± 2.3 | 35.1 ± 14.1 | 83.1 ± 1.2 | 67.1 |
| ordinary | 75.4 ± 3.4 | 62.0 ± 3.7 | 42.0 ± 6.3 | 83.7 ± 2.4 | 70.0 |
| negation | 73.4 ± 4.8 | 62.3 ± 5.0 | 35.1 ± 7.2 | 82.0 ± 2.2 | 70.0 |
| codemix | 48.0 ± 34.7 | 65.7 ± 3.2 | 39.1 ± 5.1 | 82.9 ± 1.0 | 67.1 |

### Authored, informal (n = 70)

| Training data | XLM-R | mBERT | IndicBERT | MuRIL | TF-IDF |
|---|---|---|---|---|---|
| base | 65.4 ± 5.9 | 47.4 ± 4.9 | 30.9 ± 6.1 | 71.1 ± 1.2 | 58.6 |
| ordinary | 65.4 ± 3.3 | 45.4 ± 5.1 | 32.0 ± 5.8 | 71.4 ± 1.0 | 60.0 |
| negation | 58.9 ± 8.9 | 46.9 ± 4.0 | 30.0 ± 6.5 | 72.9 ± 1.7 | 52.9 |
| codemix | 40.6 ± 28.1 | 50.6 ± 4.8 | 42.0 ± 9.1 | 73.7 ± 0.8 | 58.6 |

### Authored, code-mixed (n = 60)

| Training data | XLM-R | mBERT | IndicBERT | MuRIL | TF-IDF |
|---|---|---|---|---|---|
| base | 37.0 ± 5.3 | 13.3 ± 5.1 | 12.7 ± 3.0 | 73.3 ± 3.9 | 10.0 |
| ordinary | 38.3 ± 2.6 | 10.0 ± 3.1 | 12.3 ± 1.9 | 73.7 ± 3.4 | 10.0 |
| negation | 39.7 ± 4.0 | 11.7 ± 1.2 | 11.7 ± 3.9 | 79.3 ± 2.5 | 10.0 |
| codemix | 46.3 ± 33.2 | 53.0 ± 1.8 | 49.3 ± 13.0 | 76.7 ± 2.0 | 53.3 |

### DISTRACTOR2 (n = 300)

| Training data | XLM-R | mBERT | IndicBERT | MuRIL | TF-IDF |
|---|---|---|---|---|---|
| base | 49.3 ± 1.0 | 46.5 ± 2.4 | 41.4 ± 10.4 | 48.7 ± 0.5 | 49.3 |
| ordinary | 48.9 ± 0.8 | 48.1 ± 1.7 | 42.7 ± 6.3 | 48.5 ± 1.3 | 49.3 |
| negation | 42.7 ± 6.9 | 33.7 ± 8.2 | 26.6 ± 11.3 | 48.7 ± 4.3 | 48.7 |
| codemix | 33.6 ± 20.9 | 48.4 ± 0.8 | 46.8 ± 3.2 | 48.5 ± 0.9 | 49.3 |

### INV_SYNONYM (n = 147)

| Training data | XLM-R | mBERT | IndicBERT | MuRIL | TF-IDF |
|---|---|---|---|---|---|
| base | 69.9 ± 5.8 | 63.1 ± 3.2 | 40.3 ± 7.0 | 83.0 ± 0.7 | 68.7 |
| ordinary | 69.0 ± 3.2 | 61.2 ± 2.8 | 37.3 ± 3.7 | 80.5 ± 3.4 | 71.4 |
| negation | 65.2 ± 5.6 | 60.4 ± 1.8 | 35.5 ± 4.2 | 83.4 ± 2.7 | 67.3 |
| codemix | 82.3 ± 16.5 | 61.9 ± 3.6 | 37.8 ± 3.8 | 81.0 ± 2.3 | 70.7 |

### Synthetic test (n = 379)

| Training data | XLM-R | mBERT | IndicBERT | MuRIL | TF-IDF |
|---|---|---|---|---|---|
| base | 100.0 ± 0.0 | 100.0 ± 0.0 | 97.2 ± 6.4 | 100.0 ± 0.0 | 100.0 |
| ordinary | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 |
| negation | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 |
| codemix | 65.2 ± 47.7 | 100.0 ± 0.0 | 99.9 ± 0.1 | 100.0 ± 0.0 | 100.0 |

### NEG2 illai_aanal, seen phrases (n = 200)

| Training data | XLM-R | mBERT | IndicBERT | MuRIL | TF-IDF |
|---|---|---|---|---|---|
| base | 49.8 ± 0.4 | 50.2 ± 0.4 | 44.7 ± 11.6 | 50.8 ± 0.7 | 50.0 |
| ordinary | 50.2 ± 1.2 | 50.4 ± 0.4 | 47.4 ± 3.4 | 50.4 ± 0.7 | 50.0 |
| negation | 100.0 ± 0.0 | 100.0 ± 0.0 | 99.8 ± 0.3 | 100.0 ± 0.0 | 50.0 |
| codemix | 34.3 ± 21.3 | 50.6 ± 0.7 | 50.8 ± 1.7 | 50.3 ± 0.3 | 50.0 |

### NEG2 illai_aanal, new phrases (n = 200)

| Training data | XLM-R | mBERT | IndicBERT | MuRIL | TF-IDF |
|---|---|---|---|---|---|
| base | 49.8 ± 0.8 | 50.7 ± 0.6 | 45.8 ± 10.2 | 50.3 ± 0.3 | 50.0 |
| ordinary | 49.9 ± 0.5 | 50.2 ± 0.3 | 47.7 ± 3.8 | 50.1 ± 0.8 | 50.0 |
| negation | 100.0 ± 0.0 | 99.8 ± 0.3 | 93.4 ± 5.0 | 100.0 ± 0.0 | 50.0 |
| codemix | 33.8 ± 21.7 | 50.1 ± 0.4 | 49.5 ± 4.3 | 50.4 ± 1.0 | 50.0 |

### NEG2 illamal, seen phrases (n = 200)

| Training data | XLM-R | mBERT | IndicBERT | MuRIL | TF-IDF |
|---|---|---|---|---|---|
| base | 49.8 ± 0.7 | 48.8 ± 0.6 | 45.2 ± 11.7 | 52.5 ± 2.1 | 50.0 |
| ordinary | 50.0 ± 1.0 | 49.2 ± 0.8 | 47.6 ± 4.6 | 53.1 ± 1.6 | 50.0 |
| negation | 95.0 ± 2.9 | 84.4 ± 8.4 | 68.2 ± 10.2 | 97.9 ± 1.7 | 50.0 |
| codemix | 34.6 ± 21.6 | 49.3 ± 0.6 | 50.6 ± 2.6 | 52.6 ± 1.3 | 50.0 |

### NEG2 illamal, new phrases (n = 200)

| Training data | XLM-R | mBERT | IndicBERT | MuRIL | TF-IDF |
|---|---|---|---|---|---|
| base | 49.3 ± 0.4 | 49.5 ± 0.6 | 46.4 ± 9.8 | 52.7 ± 1.0 | 50.0 |
| ordinary | 49.4 ± 0.5 | 49.6 ± 0.4 | 47.2 ± 4.7 | 52.7 ± 0.8 | 50.0 |
| negation | 91.3 ± 3.7 | 82.0 ± 6.7 | 64.5 ± 9.7 | 94.0 ± 4.0 | 50.0 |
| codemix | 34.5 ± 22.4 | 49.7 ± 1.2 | 49.4 ± 3.2 | 51.7 ± 1.2 | 50.0 |

### NEG2 illa, seen phrases (n = 200)

| Training data | XLM-R | mBERT | IndicBERT | MuRIL | TF-IDF |
|---|---|---|---|---|---|
| base | 49.8 ± 0.3 | 49.2 ± 0.8 | 43.0 ± 13.2 | 49.4 ± 1.1 | 50.0 |
| ordinary | 49.6 ± 0.5 | 49.9 ± 1.1 | 46.1 ± 5.0 | 50.0 ± 0.9 | 50.0 |
| negation | 100.0 ± 0.0 | 47.5 ± 8.2 | 46.9 ± 13.0 | 100.0 ± 0.0 | 50.0 |
| codemix | 34.1 ± 21.1 | 50.3 ± 1.0 | 49.5 ± 2.4 | 49.6 ± 1.1 | 50.0 |

### NEG2 illa, new phrases (n = 200)

| Training data | XLM-R | mBERT | IndicBERT | MuRIL | TF-IDF |
|---|---|---|---|---|---|
| base | 49.7 ± 0.7 | 49.4 ± 1.1 | 45.7 ± 10.0 | 49.3 ± 0.8 | 50.0 |
| ordinary | 50.0 ± 0.9 | 49.4 ± 0.8 | 47.7 ± 5.1 | 49.5 ± 0.4 | 50.0 |
| negation | 100.0 ± 0.0 | 46.9 ± 6.7 | 47.8 ± 5.3 | 100.0 ± 0.0 | 50.0 |
| codemix | 33.9 ± 21.8 | 49.7 ± 0.6 | 49.4 ± 6.2 | 49.4 ± 0.4 | 50.0 |

## Negation groups with all four variants correct

| Training data | Phrases | XLM-R | mBERT | IndicBERT | MuRIL |
|---|---|---|---|---|---|
| base | seen | 0.0 | 0.0 | 0.1 | 0.5 |
| base | new | 0.0 | 0.1 | 0.5 | 0.5 |
| ordinary | seen | 0.0 | 0.0 | 0.7 | 0.7 |
| ordinary | new | 0.0 | 0.0 | 0.3 | 0.7 |
| negation | seen | 93.5 | 51.7 | 40.1 | 97.2 |
| negation | new | 88.7 | 48.5 | 32.8 | 92.4 |
| codemix | seen | 0.1 | 0.0 | 1.5 | 0.7 |
| codemix | new | 0.0 | 0.0 | 0.7 | 0.3 |
