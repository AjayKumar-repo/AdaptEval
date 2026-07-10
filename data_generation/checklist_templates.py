# -*- coding: utf-8 -*-
"""
Templates RESERVED for behavioral testing (CheckList suite). These are
structurally different from templates.py and/or use lexicon variants
(ta_alt / tanglish) that never appear in the training data.

Categories:
  - INV_SYNONYM:   same meaning, alternate Tamil phrasing (ta_alt) -> prediction
                   should be INVariant to the training-set prediction on the
                   equivalent ta phrasing.
  - INV_CODEMIX:   same meaning, Tanglish/code-mixed symptom term -> prediction
                   should be INVariant.
  - MFT_NEGATION:  explicit negation of the symptom -> this is a Minimum
                   Functional Test where we EXPECT the model's confidence to
                   drop / behavior to differ from the affirmative case (the
                   "correct" department becomes ambiguous or the complaint
                   becomes a non-complaint). Used to probe whether the model
                   is just doing keyword spotting.
  - DIR_INTENSIFIER: adding an intensifier should not flip the predicted
                     department (Directional expectation: prediction unchanged,
                     possibly confidence increases).
"""

# Synonym-substitution templates (use {symptom} with ta_alt instead of ta)
INV_SYNONYM_TEMPLATES = [
    "எனக்கு {symptom} இருக்கிறது.",
    "{symptom} {severity} இருக்கிறது.",
    "எனக்கு {duration} {symptom} இருக்கிறது.",
]

# Code-mixed (Tanglish) templates (use {symptom} = tanglish term embedded in Tamil sentence)
INV_CODEMIX_TEMPLATES = [
    "Doctor, எனக்கு {symptom} இருக்கு.",
    "எனக்கு {symptom} problem இருக்கிறது.",
    "Last {duration_en} {symptom} இருக்கு, என்ன பண்ணலாம்?",
]

DURATIONS_EN = ["2 days", "1 week", "morning"]

# Negation templates - the symptom is explicitly negated
MFT_NEGATION_TEMPLATES = [
    "எனக்கு {symptom} இல்லை, வேறு ஒரு பிரச்சனை இருக்கிறது.",
    "{symptom} இப்போது இல்லை, ஆனால் முன்பு இருந்தது.",
    "எனக்கு {symptom} கிடையாது.",
]

# Intensifier templates - should not change predicted department vs. plain statement
DIR_INTENSIFIER_TEMPLATES = [
    "எனக்கு {symptom} மிகவும் கடுமையாக இருக்கிறது, உடனே பார்க்க வேண்டும்.",
    "{symptom} தாங்க முடியாத அளவுக்கு அதிகமாக இருக்கிறது!",
]
