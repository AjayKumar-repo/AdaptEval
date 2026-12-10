# Accuracy per department on the 200 authored sentences (%, mean over seeds; 20 sentences each)

| Department | XLM-R | mBERT | IndicBERT | MuRIL | TF-IDF |
|---|---|---|---|---|---|
| General Medicine | 54.0 | 49.0 | 41.0 | 68.0 | 70.0 |
| Cardiology | 62.0 | 41.0 | 12.0 | 62.0 | 40.0 |
| Orthopedics | 67.0 | 55.0 | 27.0 | 94.0 | 60.0 |
| ENT | 84.0 | 54.0 | 28.0 | 100.0 | 60.0 |
| Dermatology | 32.0 | 23.0 | 17.0 | 80.0 | 25.0 |
| Gastroenterology | 45.0 | 47.0 | 19.0 | 90.0 | 40.0 |
| Pediatrics | 85.0 | 30.0 | 23.0 | 80.0 | 30.0 |
| Gynecology | 47.0 | 36.0 | 25.0 | 40.0 | 45.0 |
| Neurology | 31.0 | 31.0 | 57.0 | 49.0 | 35.0 |
| Ophthalmology | 90.0 | 60.0 | 24.0 | 97.0 | 65.0 |
| Overall | 59.7 | 42.6 | 27.3 | 76.0 | 47.0 |

## Most frequent confusions (summed over seeds; share of that department's predictions)

- **XLM-R**: Gastroenterology → Cardiology 19%; Gastroenterology → General Medicine 17%; Neurology → Ophthalmology 14%; Neurology → Pediatrics 13%. Most predicted: ENT (15% of all predictions)
- **mBERT**: Dermatology → General Medicine 24%; Cardiology → Orthopedics 24%; Orthopedics → ENT 20%; Gynecology → Orthopedics 18%. Most predicted: Orthopedics (19% of all predictions)
- **IndicBERT**: Cardiology → Neurology 38%; General Medicine → Neurology 38%; Gastroenterology → Neurology 36%; Gynecology → Neurology 34%. Most predicted: Neurology (35% of all predictions)
- **MuRIL**: Neurology → Orthopedics 19%; Pediatrics → Gastroenterology 19%; Gynecology → Gastroenterology 18%; General Medicine → Gastroenterology 17%. Most predicted: Gastroenterology (16% of all predictions)
- **TF-IDF**: Dermatology → General Medicine 45%; ENT → General Medicine 40%; Gynecology → General Medicine 35%; Pediatrics → General Medicine 35%. Most predicted: General Medicine (38% of all predictions)
