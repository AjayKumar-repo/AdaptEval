# -*- coding: utf-8 -*-
import random


DISTRACTOR_TEMPLATES = [
    "எனக்கு {symptom1} இருக்கிறது, மேலும் கொஞ்சம் {symptom2} இருக்கிறது.",
    "முக்கியமாக எனக்கு {symptom1} இருக்கிறது. அதோடு லேசாக {symptom2}வும் இருக்கிறது.",
    "எனக்கு {symptom1} இருக்கிறது. வேறொன்றும் இல்லை, ஆனால் {symptom2} கொஞ்சம் இருக்கு.",
]

WORDORDER_TEMPLATE_AB = "எனக்கு {symptomA} மற்றும் {symptomB} இருக்கிறது."
WORDORDER_TEMPLATE_BA = "எனக்கு {symptomB} மற்றும் {symptomA} இருக்கிறது."


def make_typo(word, rng):
    if len(word) < 2:
        return word
    chars = list(word)
    idx = rng.randint(0, len(chars) - 2)
    mode = rng.choice(["swap", "dup"])
    if mode == "swap":
        chars[idx], chars[idx + 1] = chars[idx + 1], chars[idx]
    else:
        chars.insert(idx, chars[idx])
    return "".join(chars)