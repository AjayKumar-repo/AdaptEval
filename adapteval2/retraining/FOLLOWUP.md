# Follow-up checks (post hoc, descriptive)

## Runs below 99% on the synthetic test

| Training data | Model | Seed | Synthetic test | Different answers given | Authored |
|---|---|---|---|---|---|
| base | indicbert | 46 | 85.8 | 10 | 15.0 |
| codemix | xlmr | 42 | 12.9 | 1 | 10.0 |
| codemix | xlmr | 45 | 12.9 | 1 | 10.0 |

## All five seeds

| Model | Training data | Runs | New English: unchanged | New English: correct | Trained English: correct | Authored | Formal | Informal | Code-mixed | NEG2 | DISTRACTOR2 | main first | main last | chose other phrase |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| xlmr | base | 5 | 43.5 | 43.5 | 46.0 | 59.7 | 73.4 | 65.4 | 37.0 | 49.7 | 49.3 | 50.1 | 48.5 | 50.7 |
| xlmr | ordinary | 5 | 39.2 | 39.2 | 45.2 | 60.8 | 75.4 | 65.4 | 38.3 | 49.9 | 48.9 | 48.3 | 49.6 | 51.1 |
| xlmr | negation | 5 | 43.9 | 43.9 | 48.1 | 58.2 | 73.4 | 58.9 | 39.7 | 97.7 | 42.7 | 40.0 | 45.3 | 57.3 |
| xlmr | codemix | 5 | 68.2 | 32.9 | 63.3 | 44.9 | 48.0 | 40.6 | 46.3 | 34.2 | 33.6 | 34.9 | 32.3 | 34.9 |
| mbert | base | 5 | 16.5 | 16.5 | 15.2 | 42.6 | 62.9 | 47.4 | 13.3 | 49.6 | 46.5 | 46.9 | 46.0 | 50.5 |
| mbert | ordinary | 5 | 15.7 | 15.7 | 11.9 | 40.6 | 62.0 | 45.4 | 10.0 | 49.8 | 48.1 | 48.4 | 47.9 | 51.7 |
| mbert | negation | 5 | 16.5 | 16.5 | 13.5 | 41.7 | 62.3 | 46.9 | 11.7 | 76.8 | 33.7 | 33.6 | 33.7 | 64.9 |
| mbert | codemix | 5 | 23.1 | 23.1 | 82.7 | 56.6 | 65.7 | 50.6 | 53.0 | 50.0 | 48.4 | 48.5 | 48.3 | 51.5 |
| indicbert | base | 5 | 19.6 | 19.2 | 12.9 | 26.9 | 35.1 | 30.9 | 12.7 | 45.1 | 41.4 | 44.9 | 37.9 | 42.7 |
| indicbert | ordinary | 5 | 14.9 | 14.9 | 12.9 | 29.6 | 42.0 | 32.0 | 12.3 | 47.3 | 42.7 | 46.0 | 39.3 | 46.4 |
| indicbert | negation | 5 | 17.3 | 17.3 | 12.1 | 26.3 | 35.1 | 30.0 | 11.7 | 70.1 | 26.6 | 32.0 | 21.2 | 48.9 |
| indicbert | codemix | 5 | 34.9 | 34.9 | 86.5 | 43.2 | 39.1 | 42.0 | 49.3 | 49.9 | 46.8 | 48.3 | 45.3 | 47.4 |
| muril | base | 5 | 81.2 | 81.2 | 85.4 | 76.0 | 83.1 | 71.1 | 73.3 | 50.8 | 48.7 | 53.7 | 43.6 | 51.3 |
| muril | ordinary | 5 | 82.4 | 82.4 | 83.8 | 76.4 | 83.7 | 71.4 | 73.7 | 51.0 | 48.5 | 53.9 | 43.2 | 51.5 |
| muril | negation | 5 | 83.9 | 83.9 | 86.9 | 78.0 | 82.0 | 72.9 | 79.3 | 98.6 | 48.7 | 52.7 | 44.8 | 51.3 |
| muril | codemix | 5 | 76.9 | 76.9 | 100.0 | 77.8 | 82.9 | 73.7 | 76.7 | 50.7 | 48.5 | 50.8 | 46.3 | 51.5 |

## Without runs that give one constant answer

| Model | Training data | Runs | New English: unchanged | New English: correct | Trained English: correct | Authored | Formal | Informal | Code-mixed | NEG2 | DISTRACTOR2 | main first | main last | chose other phrase |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| xlmr | codemix | 3 | 47.1 | 47.1 | 97.2 | 68.2 | 73.3 | 61.0 | 70.6 | 50.0 | 48.9 | 51.1 | 46.7 | 51.1 |

New English phrases: 51 sentences from 17 phrases.
