# -*- coding: utf-8 -*-
"""
Sentence templates for the TRAINING set.

Placeholders:
  {symptom}   -> primary symptom phrase (Tamil)
  {symptom2}  -> secondary symptom phrase (Tamil), only used in two-symptom templates
  {duration}  -> duration phrase
  {severity}  -> severity phrase

IMPORTANT: A separate, non-overlapping set of templates (negation, code-mixed,
synonym-substituted) is defined in checklist_templates.py and is NEVER used for
generating training data. This keeps the behavioral test suite from just testing
memorized surface patterns.
"""

# Single-symptom templates
SINGLE_SYMPTOM_TEMPLATES = [
    "எனக்கு {symptom} இருக்கிறது.",
    "எனக்கு {duration} {symptom} இருக்கிறது.",
    "{symptom} {severity} இருக்கிறது.",
    "டாக்டர், எனக்கு {symptom} வருகிறது, என்ன செய்யலாம்?",
    "நேற்று முதல் {symptom} தொடங்கியிருக்கிறது.",
    "எனக்கு {duration} {symptom} {severity} இருக்கிறது.",
    "{symptom} இருப்பதால் டாக்டரை பார்க்க வேண்டும்.",
    "என் உடல்நிலை சரியில்லை, {symptom} இருக்கிறது.",
]

# Two-symptom templates (symptom and symptom2 drawn from the same department)
DOUBLE_SYMPTOM_TEMPLATES = [
    "எனக்கு {symptom} மற்றும் {symptom2} இருக்கிறது.",
    "எனக்கு {duration} {symptom}வும் {symptom2}வும் இருக்கிறது.",
    "{symptom}, {symptom2} ஆகியவை {severity} இருக்கின்றன.",
]

ALL_TEMPLATES = {
    "single": SINGLE_SYMPTOM_TEMPLATES,
    "double": DOUBLE_SYMPTOM_TEMPLATES,
}
