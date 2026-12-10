# -*- coding: utf-8 -*-
"""Writes TAMIL_REVIEW.md: every new sentence pattern with real examples, for a native speaker to check."""
import json
import os
import build_data as B

D = json.load(open(os.path.join(B.HERE, "data", "new_tests.json"), encoding="utf-8"))
A, C = "முழங்கால் வலி", "காய்ச்சல்"      # knee pain, fever
A2, C2 = "எலும்பு முறிவு", "மங்கலான பார்வை"  # harder phrases: fracture, blurry vision
DUR = B.DURATIONS[0]
n, out = 0, []


def table(title, note, rows):
    global n
    out.extend(["", "## " + title, "", note, "", "| No. | Tamil | Intended meaning |", "|---|---|---|"])
    for lines, meaning in rows:
        n += 1
        out.append(f"| **{n}** | {'<br>'.join(lines)} | {meaning} |")


def two(patterns, right, wrong, x=(A, C), y=(A2, C2)):
    return [t.replace("{%s}" % right, p[0]).replace("{%s}" % wrong, p[1]) for p in (x, y) for t in patterns]


M = {"kidaiyathu": "I have knee pain, not fever", "illai": "Doctor, no fever. I have knee pain",
     "illai_aanal": "No fever, but I have knee pain (already used in the paper)", "illamal": "I have knee pain without fever",
     "illa": "I have knee pain, no fever (spoken style)", "main_problem": "My main problem is knee pain. I also have a slight fever",
     "troubles_most": "Knee pain troubles me most; there is only a little fever",
     "came_because": "I came because of knee pain; there is only a little fever"}
S = ["I have been having fever for two days", "Hello, I have had fever for two days", "I have had fever for two days, I need medicine",
     "I have had trouble with fever for two days"]
T = ["For two days I have had fever, and also body pain", "Doctor, I have had fever for two days. I also have body pain"]

out += ["# Tamil sentences to check", "",
        "Please read each numbered row as a native speaker. Is it **natural enough** to say or type, and does it have the **intended meaning**?",
        "Rows show both word orders. Sections 1, 2 and 4 also show the pattern with harder phrases (fracture, blurry vision).", "",
        "Reply with the numbers that are wrong and how you would write them, or say that all are fine. Claude drafted these patterns, so please don't assume they are right."]
table("1. Negation sentences for training", "The correct label is the problem the person **has**.",
      [(two(p, "pos", "neg"), M[k]) for k, p in B.NEG_TRAIN.items()])
table("2. Negation sentences for testing only", "The models never see these patterns in training.",
      [(two(p, "pos", "neg"), M[k]) for k, p in B.NEG_TEST.items()])
f = lambda t, names: B.fill((t, DUR, "காய்ச்சல்", "உடல் வலி" if "{b}" in t else ""), names)
table("3. Ordinary and code-mixed sentences for training", "The second line is the same sentence with English phrases.",
      [([f(t, lambda s: s), f(t, lambda s: B.EN[s])], m) for t, m in zip(B.SINGLE + B.DOUBLE, S + T)])
table("4. New main-problem test", "The correct label is the **main** problem. Is it always clear which one that is?",
      [(two(p, "main", "other"), M[k]) for k, p in B.DISTRACTOR.items()])
out += ["", "## Phrases kept out of the added training sentences", "",
        "They are used to test whether a fix carries over to other phrases. Nothing to check here.", "",
        ", ".join(f"{s} ({B.EN[s]})" for s in D["held_out_phrases"])]
open(os.path.join(B.HERE, "TAMIL_REVIEW.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
print("\n".join(out))
