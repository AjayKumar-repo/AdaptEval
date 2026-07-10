# -*- coding: utf-8 -*-
"""
Generates seed examples for the CheckList-style behavioral test suite.

These are NOT used for training. Output: data/checklist_seeds.json

Structure:
{
  "INV_SYNONYM": [ {"text": ..., "department": ..., "base_text": ...}, ... ],
  "INV_CODEMIX": [ {"text": ..., "department": ..., "base_text": ...}, ... ],
  "MFT_NEGATION": [ {"text": ..., "department": ..., "symptom": ...}, ... ],
  "DIR_INTENSIFIER": [ {"text": ..., "department": ..., "base_text": ...}, ... ]
}

For INV_* categories, "base_text" is the equivalent sentence using the
canonical training-style phrasing (ta + templates.py SINGLE_SYMPTOM_TEMPLATES[0]),
so the test harness can compare predict(base_text) vs predict(text).
"""

import json
import os
import random

from lexicons import DEPARTMENTS, SYMPTOMS, DURATIONS, SEVERITIES
from checklist_templates import (
    INV_SYNONYM_TEMPLATES,
    INV_CODEMIX_TEMPLATES,
    DURATIONS_EN,
    MFT_NEGATION_TEMPLATES,
    DIR_INTENSIFIER_TEMPLATES,
)
from templates import SINGLE_SYMPTOM_TEMPLATES

random.seed(123)

OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "data")
os.makedirs(OUT_DIR, exist_ok=True)

BASE_TEMPLATE = SINGLE_SYMPTOM_TEMPLATES[0]  # "எனக்கு {symptom} இருக்கிறது."


def base_sentence(symptom_ta):
    return BASE_TEMPLATE.replace("{symptom}", symptom_ta)


def main():
    seeds = {
        "INV_SYNONYM": [],
        "INV_CODEMIX": [],
        "MFT_NEGATION": [],
        "DIR_INTENSIFIER": [],
    }

    for dept in DEPARTMENTS:
        for entry in SYMPTOMS[dept]:
            ta = entry["ta"]
            ta_alt = entry["ta_alt"]
            tanglish = entry["tanglish"]

            # INV_SYNONYM: use ta_alt in place of ta
            for template in INV_SYNONYM_TEMPLATES:
                text = template.replace("{symptom}", ta_alt)
                text = text.replace("{duration}", random.choice(DURATIONS))
                text = text.replace("{severity}", random.choice(SEVERITIES))
                seeds["INV_SYNONYM"].append({
                    "text": text,
                    "department": dept,
                    "base_text": base_sentence(ta),
                    "symptom_ta": ta,
                    "symptom_variant": ta_alt,
                })

            # INV_CODEMIX: use tanglish term embedded in Tamil sentence
            for template in INV_CODEMIX_TEMPLATES:
                text = template.replace("{symptom}", tanglish)
                text = text.replace("{duration_en}", random.choice(DURATIONS_EN))
                seeds["INV_CODEMIX"].append({
                    "text": text,
                    "department": dept,
                    "base_text": base_sentence(ta),
                    "symptom_ta": ta,
                    "symptom_variant": tanglish,
                })

            # MFT_NEGATION: negate the symptom
            for template in MFT_NEGATION_TEMPLATES:
                text = template.replace("{symptom}", ta)
                seeds["MFT_NEGATION"].append({
                    "text": text,
                    "department": dept,
                    "symptom_ta": ta,
                })

            # DIR_INTENSIFIER: add intensifier, department should not change
            for template in DIR_INTENSIFIER_TEMPLATES:
                text = template.replace("{symptom}", ta)
                seeds["DIR_INTENSIFIER"].append({
                    "text": text,
                    "department": dept,
                    "base_text": base_sentence(ta),
                    "symptom_ta": ta,
                })

    out_path = os.path.join(OUT_DIR, "checklist_seeds.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(seeds, f, ensure_ascii=False, indent=2)

    print(f"Saved CheckList seeds -> {out_path}")
    for cat, items in seeds.items():
        print(f"  {cat}: {len(items)} examples")


if __name__ == "__main__":
    main()
