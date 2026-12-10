# -*- coding: utf-8 -*-
"""
Generates MFT_NEGATION_CONTRAST, which replaces the confidence-threshold
negation test, and adds it to data/checklist_seeds.json.

Each group takes symptoms A and B from different departments and builds four
sentences: both polarities x both orders.

    A இல்லை, ஆனால் B இருக்கிறது.   -> department(B)
    B இருக்கிறது, ஆனால் A இல்லை.   -> department(B)
    B இல்லை, ஆனால் A இருக்கிறது.   -> department(A)
    A இருக்கிறது, ஆனால் B இல்லை.   -> department(A)

Every sentence has a correct department, so no confidence threshold is needed.
All four contain the same words: a model that ignores negation, or always takes
the first / last symptom, scores at most 50% and never passes a whole group.
"""

import itertools
import json
import os
import random

from lexicons import DEPARTMENTS, SYMPTOMS

N_GROUPS = 75
rng = random.Random(2026)
SEEDS_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "checklist_seeds.json")

# Not symptoms that one can "have / not have", so the frame is ungrammatical.
EXCLUDE = {"தடுப்பூசி தேவை", "குழந்தை சாப்பிடுவதில்லை", "கர்ப்பப் பரிசோதனை"}

NEG_FIRST = "{neg} இல்லை, ஆனால் {pos} இருக்கிறது."
POS_FIRST = "{pos} இருக்கிறது, ஆனால் {neg} இல்லை."


def main():
    items = [(e["ta"], d) for d in DEPARTMENTS for e in SYMPTOMS[d] if e["ta"] not in EXCLUDE]
    pairs = [
        (a, b) for a, b in itertools.combinations(items, 2)
        if a[1] != b[1] and a[0] not in b[0] and b[0] not in a[0]
    ]
    rng.shuffle(pairs)

    # Pick pairs greedily so that every symptom is used about equally often.
    used = {s: 0 for s, _ in items}
    chosen = []
    while len(chosen) < N_GROUPS:
        best = min(pairs, key=lambda p: (max(used[p[0][0]], used[p[1][0]]), used[p[0][0]] + used[p[1][0]]))
        pairs.remove(best)
        used[best[0][0]] += 1
        used[best[1][0]] += 1
        chosen.append(best)

    examples = []
    for gid, (a, b) in enumerate(chosen):
        for neg, pos in ((a, b), (b, a)):
            for order, template in (("neg_first", NEG_FIRST), ("pos_first", POS_FIRST)):
                examples.append({
                    "text": template.replace("{neg}", neg[0]).replace("{pos}", pos[0]),
                    "department": pos[1],
                    "negated_department": neg[1],
                    "order": order,
                    "group": gid,
                    "symptom_ta": pos[0],
                    "negated_symptom_ta": neg[0],
                })

    with open(SEEDS_PATH, encoding="utf-8") as f:
        seeds = json.load(f)
    seeds["MFT_NEGATION_CONTRAST"] = examples
    with open(SEEDS_PATH, "w", encoding="utf-8") as f:
        json.dump(seeds, f, ensure_ascii=False, indent=2)
    print(f"MFT_NEGATION_CONTRAST: {len(examples)} examples in {len(chosen)} groups; "
          f"symptom use {min(used.values())}-{max(used.values())}")
    for e in examples[:8]:
        print(" ", e["text"], "->", e["department"])


if __name__ == "__main__":
    main()
