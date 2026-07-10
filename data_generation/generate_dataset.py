# -*- coding: utf-8 -*-
"""
Generates a synthetic Tamil "patient complaint -> hospital department" dataset.

Output:
  data/train.csv
  data/val.csv
  data/test.csv
  data/label_map.json

Each CSV has columns: text, label, department
"""

import csv
import json
import os
import random

from lexicons import DEPARTMENTS, SYMPTOMS, DURATIONS, SEVERITIES
from templates import ALL_TEMPLATES

random.seed(42)

OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "data")
os.makedirs(OUT_DIR, exist_ok=True)

# How many examples to generate per department
PER_DEPARTMENT_TARGET = 350


def fill_template(template, symptom, symptom2=None):
    text = template
    text = text.replace("{symptom}", symptom)
    if "{symptom2}" in text and symptom2 is not None:
        text = text.replace("{symptom2}", symptom2)
    if "{duration}" in text:
        text = text.replace("{duration}", random.choice(DURATIONS))
    if "{severity}" in text:
        text = text.replace("{severity}", random.choice(SEVERITIES))
    return text


def generate_for_department(dept, target_count):
    symptoms = SYMPTOMS[dept]
    examples = set()

    # Single-symptom examples: every (symptom, template) combo
    for entry in symptoms:
        for template in ALL_TEMPLATES["single"]:
            text = fill_template(template, entry["ta"])
            examples.add(text)

    # Double-symptom examples: sample pairs to avoid combinatorial blowup
    if len(symptoms) >= 2:
        pairs = []
        for i in range(len(symptoms)):
            for j in range(len(symptoms)):
                if i != j:
                    pairs.append((symptoms[i], symptoms[j]))
        random.shuffle(pairs)
        for s1, s2 in pairs:
            for template in ALL_TEMPLATES["double"]:
                text = fill_template(template, s1["ta"], s2["ta"])
                examples.add(text)
                if len(examples) >= target_count * 2:
                    break
            if len(examples) >= target_count * 2:
                break

    examples = list(examples)
    random.shuffle(examples)

    # If we have more than target, sample down; if fewer, keep all (and
    # allow duplicates with different duration/severity fillers to pad).
    if len(examples) > target_count:
        examples = examples[:target_count]
    else:
        # pad by re-rolling duration/severity templates
        i = 0
        existing = set(examples)
        attempts = 0
        while len(examples) < target_count and attempts < target_count * 10:
            entry = random.choice(symptoms)
            template = random.choice(ALL_TEMPLATES["single"])
            text = fill_template(template, entry["ta"])
            if text not in existing:
                examples.append(text)
                existing.add(text)
            attempts += 1

    return examples


def main():
    rows = []
    for dept in DEPARTMENTS:
        examples = generate_for_department(dept, PER_DEPARTMENT_TARGET)
        for text in examples:
            rows.append({"text": text, "department": dept})

    random.shuffle(rows)

    # label map
    label_map = {dept: i for i, dept in enumerate(DEPARTMENTS)}
    for row in rows:
        row["label"] = label_map[row["department"]]

    # split 70/15/15, stratified per department
    by_dept = {dept: [] for dept in DEPARTMENTS}
    for row in rows:
        by_dept[row["department"]].append(row)

    train, val, test = [], [], []
    for dept, dept_rows in by_dept.items():
        random.shuffle(dept_rows)
        n = len(dept_rows)
        n_train = int(n * 0.7)
        n_val = int(n * 0.15)
        train.extend(dept_rows[:n_train])
        val.extend(dept_rows[n_train:n_train + n_val])
        test.extend(dept_rows[n_train + n_val:])

    random.shuffle(train)
    random.shuffle(val)
    random.shuffle(test)

    for name, split in [("train", train), ("val", val), ("test", test)]:
        path = os.path.join(OUT_DIR, f"{name}.csv")
        with open(path, "w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["text", "label", "department"])
            writer.writeheader()
            for row in split:
                writer.writerow(row)
        print(f"{name}: {len(split)} examples -> {path}")

    with open(os.path.join(OUT_DIR, "label_map.json"), "w", encoding="utf-8") as f:
        json.dump(label_map, f, ensure_ascii=False, indent=2)

    print(f"\nTotal examples: {len(rows)}")
    print("Per-department counts:")
    for dept in DEPARTMENTS:
        print(f"  {dept}: {len(by_dept[dept])}")


if __name__ == "__main__":
    main()
