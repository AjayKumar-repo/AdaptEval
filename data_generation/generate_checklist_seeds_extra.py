# -*- coding: utf-8 -*-
import itertools
import json
import os
import random

from lexicons import DEPARTMENTS, SYMPTOMS
from templates import SINGLE_SYMPTOM_TEMPLATES
from checklist_templates_extra import (
    DISTRACTOR_TEMPLATES,
    WORDORDER_TEMPLATE_AB,
    WORDORDER_TEMPLATE_BA,
    make_typo,
)

rng = random.Random(7)

OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "data")
SEEDS_PATH = os.path.join(OUT_DIR, "checklist_seeds.json")

BASE_TEMPLATE = SINGLE_SYMPTOM_TEMPLATES[0]


def base_sentence(symptom_ta):
    return BASE_TEMPLATE.replace("{symptom}", symptom_ta)


def gen_inv_typo():
    examples = []
    for dept in DEPARTMENTS:
        for entry in SYMPTOMS[dept]:
            ta = entry["ta"]
            base_text = base_sentence(ta)
            seen = set()
            attempts = 0
            while len(seen) < 2 and attempts < 10:
                typo_word = make_typo(ta, rng)
                if typo_word != ta and typo_word not in seen:
                    seen.add(typo_word)
                    examples.append({
                        "text": base_sentence(typo_word),
                        "department": dept,
                        "base_text": base_text,
                        "symptom_ta": ta,
                        "symptom_variant": typo_word,
                    })
                attempts += 1
    return examples


def gen_mft_distractor():
    examples = []
    other_depts_map = {
        dept: [d for d in DEPARTMENTS if d != dept] for dept in DEPARTMENTS
    }
    for dept in DEPARTMENTS:
        for entry in SYMPTOMS[dept]:
            primary_ta = entry["ta"]
            for _ in range(2):
                other_dept = rng.choice(other_depts_map[dept])
                distractor_entry = rng.choice(SYMPTOMS[other_dept])
                distractor_ta = distractor_entry["ta"]
                template = rng.choice(DISTRACTOR_TEMPLATES)
                text = template.replace("{symptom1}", primary_ta).replace("{symptom2}", distractor_ta)
                examples.append({
                    "text": text,
                    "department": dept,
                    "distractor_department": other_dept,
                    "symptom_ta": primary_ta,
                    "distractor_symptom_ta": distractor_ta,
                })
    return examples


def gen_inv_wordorder():
    examples = []
    for dept in DEPARTMENTS:
        symptoms = [e["ta"] for e in SYMPTOMS[dept]]
        for sym_a, sym_b in itertools.combinations(symptoms, 2):
            base_text = WORDORDER_TEMPLATE_AB.replace("{symptomA}", sym_a).replace("{symptomB}", sym_b)
            swapped_text = WORDORDER_TEMPLATE_BA.replace("{symptomA}", sym_a).replace("{symptomB}", sym_b)
            examples.append({
                "text": swapped_text,
                "department": dept,
                "base_text": base_text,
                "symptom_a": sym_a,
                "symptom_b": sym_b,
            })
    return examples


def main():
    with open(SEEDS_PATH, "r", encoding="utf-8") as f:
        seeds = json.load(f)

    seeds["INV_TYPO"] = gen_inv_typo()
    seeds["MFT_DISTRACTOR"] = gen_mft_distractor()
    seeds["INV_WORDORDER"] = gen_inv_wordorder()

    with open(SEEDS_PATH, "w", encoding="utf-8") as f:
        json.dump(seeds, f, ensure_ascii=False, indent=2)

    print(f"Updated {SEEDS_PATH}")
    for cat in ["INV_TYPO", "MFT_DISTRACTOR", "INV_WORDORDER"]:
        print(f"  {cat}: {len(seeds[cat])} examples")
    print("\nAll categories now in checklist_seeds.json:")
    for cat, items in seeds.items():
        print(f"  {cat}: {len(items)}")


if __name__ == "__main__":
    main()