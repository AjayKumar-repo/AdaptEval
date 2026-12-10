# -*- coding: utf-8 -*-
"""Builds the added training blocks and new tests for the retraining experiment.

    python adapteval2/retraining/build_data.py

Writes only to adapteval2/retraining/. Every new sentence comes from the patterns
below and the 1.0 lexicon. Held-out phrases never occur in an added training block.
"""
import csv
import itertools
import json
import os
import random
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "data_generation"))
from lexicons import DEPARTMENTS, DURATIONS, SYMPTOMS  # noqa: E402

rng = random.Random(2027)
TRAIN_GROUPS, VAL_GROUPS, TEST_GROUPS = 150, 25, 50  # groups of four sentences
DISTRACTOR_GROUPS = 75

# One phrase is affirmed (pos), one negated (neg). Each entry: (neg first, pos first)
NEG_TRAIN = {
    "kidaiyathu": ("எனக்கு {neg} கிடையாது, {pos} இருக்கிறது.", "எனக்கு {pos} இருக்கிறது, {neg} கிடையாது."),
    "illai": ("டாக்டர், {neg} இல்லை. {pos} இருக்கிறது.", "டாக்டர், {pos} இருக்கிறது. {neg} இல்லை."),
}
NEG_TEST = {
    "illai_aanal": ("{neg} இல்லை, ஆனால் {pos} இருக்கிறது.", "{pos} இருக்கிறது, ஆனால் {neg} இல்லை."),  # the 1.0 pattern
    "illamal": ("எனக்கு {neg} இல்லாமல் {pos} இருக்கிறது.", "எனக்கு {pos} இருக்கிறது, {neg} இல்லாமல்."),
    "illa": ("எனக்கு {neg} இல்ல, {pos} இருக்கு.", "எனக்கு {pos} இருக்கு, {neg} இல்ல."),
}
# Ordinary sentences. The code-mixed block is the same sentences with the English phrase.
SINGLE = [
    "{dur} எனக்கு {a} இருந்து வருகிறது.",
    "வணக்கம், {dur} {a} இருக்கிறது.",
    "{dur} {a} இருக்கிறது, மருந்து வேண்டும்.",
    "{dur} {a} தொந்தரவு இருக்கிறது.",
]
DOUBLE = [
    "எனக்கு {dur} {a} இருக்கிறது, கூடவே {b} இருக்கிறது.",
    "டாக்டர், {dur} {a} இருக்கிறது. {b} கூட இருக்கிறது.",
]
# Main problem named in the sentence: (main first, main last)
DISTRACTOR = {
    "main_problem": ("என் முக்கிய பிரச்சனை {main}. கூடவே {other} லேசாக இருக்கிறது.",
                     "{other} லேசாக இருக்கிறது. ஆனால் என் முக்கிய பிரச்சனை {main}."),
    "troubles_most": ("{main} தான் அதிகமாக தொந்தரவு தருகிறது, {other} கொஞ்சம்தான் இருக்கிறது.",
                      "{other} கொஞ்சம்தான் இருக்கிறது, {main} தான் அதிகமாக தொந்தரவு தருகிறது."),
    "came_because": ("நான் {main} காரணமாக வந்திருக்கிறேன், {other} சிறிதளவு மட்டுமே உள்ளது.",
                     "{other} சிறிதளவு மட்டுமே உள்ளது, நான் {main} காரணமாக வந்திருக்கிறேன்."),
}
# Not something one can "have / not have" (same list as the 1.0 negation test)
EXCLUDE = {"தடுப்பூசி தேவை", "குழந்தை சாப்பிடுவதில்லை", "கர்ப்பப் பரிசோதனை"}

DEPT = {e["ta"]: d for d in DEPARTMENTS for e in SYMPTOMS[d]}
EN = {e["ta"]: e["tanglish"] for d in DEPARTMENTS for e in SYMPTOMS[d]}
USABLE = [s for s in DEPT if s not in EXCLUDE]


def hold_out():
    held = []
    for d in DEPARTMENTS:
        mine = [s for s in USABLE if DEPT[s] == d]
        free = [s for s in mine if not any(s != o and (s in o or o in s) for o in DEPT)]
        held += rng.sample(free, 2 if len(mine) >= 5 else 1)
    return held


def pick_pairs(phrases, n, banned=()):
    """n pairs from different departments, using departments and then phrases evenly."""
    pairs = [p for p in itertools.combinations(phrases, 2)
             if DEPT[p[0]] != DEPT[p[1]] and p[0] not in p[1] and p[1] not in p[0] and frozenset(p) not in banned]
    rng.shuffle(pairs)
    nd, ns, out = Counter(), Counter(), []
    for _ in range(n):
        best = min(pairs, key=lambda p: (sum(nd[DEPT[s]] for s in p), sum(ns[s] for s in p)))
        pairs.remove(best)
        out.append(best)
        for s in best:
            nd[DEPT[s]] += 1
            ns[s] += 1
    return out


def four(pair, patterns, right, wrong, **extra):
    rows = []
    for x, y in (pair, pair[::-1]):  # x gives the label
        for order, t in enumerate(patterns):
            rows.append({"text": t.replace("{%s}" % right, x).replace("{%s}" % wrong, y), "department": DEPT[x],
                         "other_department": DEPT[y], "phrase": x, "other_phrase": y, "label_first": bool(order) if right == "pos" else not order, **extra})
    return rows


def ordinary(seen, per_dept):
    """per_dept distinct sentences per department, half with two phrases where possible."""
    out = []
    for d in DEPARTMENTS:
        mine = [s for s in seen if DEPT[s] == d]
        two = [(t, dur, a, b) for t in DOUBLE for dur in DURATIONS for a, b in itertools.permutations(mine, 2)
               if a not in b and b not in a]
        one = [(t, dur, a, "") for t in SINGLE for dur in DURATIONS for a in mine]
        rng.shuffle(two)
        rng.shuffle(one)
        k = min(len(two), per_dept // 2)
        rows = two[:k] + one[:per_dept - k]
        assert len(rows) == per_dept, (d, len(rows))
        rng.shuffle(rows)
        out.append(rows)
    return out


def fill(r, names):
    t, dur, a, b = r
    return t.replace("{dur}", dur).replace("{a}", names(a)).replace("{b}", names(b) if b else "")


def write_csv(name, rows):
    labels = json.load(open(os.path.join(ROOT, "data", "label_map.json"), encoding="utf-8"))
    with open(os.path.join(HERE, "data", name), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["text", "label", "department"])
        w.writerows((t, labels[d], d) for t, d in rows)


def main():
    held = hold_out()
    seen = [s for s in USABLE if s not in held]

    # Tests first, so that their pairs can be kept out of training
    pairs = {"seen": pick_pairs(seen, TEST_GROUPS), "new": pick_pairs(held, TEST_GROUPS)}
    neg_test, gid = [], 0
    for kind, ps in pairs.items():
        for construction, patterns in NEG_TEST.items():
            for p in ps:
                neg_test += four(p, patterns, "pos", "neg", construction=construction, phrases=kind, group=gid)
                gid += 1
    names = list(DISTRACTOR)
    dis_test = []
    for g, p in enumerate(pick_pairs(USABLE, DISTRACTOR_GROUPS)):
        dis_test += four(p, DISTRACTOR[names[g % 3]], "main", "other", construction=names[g % 3], group=g)

    banned = {frozenset(p) for p in pairs["seen"]}
    groups = pick_pairs(seen, TRAIN_GROUPS + VAL_GROUPS, banned)
    cons = list(NEG_TRAIN)
    neg = [[(r["text"], r["department"]) for r in four(p, NEG_TRAIN[cons[i % 2]], "pos", "neg")]
           for i, p in enumerate(groups)]
    rng.shuffle(neg)
    blocks = {"negation": ([r for g in neg[:TRAIN_GROUPS] for r in g], [r for g in neg[TRAIN_GROUPS:] for r in g])}

    n_train, n_val = TRAIN_GROUPS * 4 // 10, VAL_GROUPS * 4 // 10
    spec = ordinary(seen, n_train + n_val)
    for name, f in (("ordinary", lambda s: s), ("codemix", lambda s: EN[s])):
        blocks[name] = tuple([(fill(r, f), DEPT[r[2]]) for rows in spec for r in rows[part]]
                             for part in (slice(0, n_train), slice(n_train, None)))
    for name, (tr, va) in blocks.items():
        write_csv(f"{name}_train.csv", tr)
        write_csv(f"{name}_val.csv", va)
    with open(os.path.join(HERE, "data", "new_tests.json"), "w", encoding="utf-8") as f:
        json.dump({"held_out_phrases": held, "NEG2": neg_test, "DISTRACTOR2": dis_test}, f, ensure_ascii=False, indent=1)

    check(blocks, held, neg_test, dis_test)


def check(blocks, held, neg_test, dis_test):
    read = lambda p: [r["text"] for r in csv.DictReader(open(os.path.join(ROOT, p), encoding="utf-8"))]
    base = set(read("data/train.csv"))
    evals = set(read("data/val.csv") + read("data/test.csv") + read("real_data/real_complaints_draft.csv"))
    seeds = json.load(open(os.path.join(ROOT, "data", "checklist_seeds.json"), encoding="utf-8"))
    evals |= {x[k] for v in seeds.values() for x in v for k in ("text", "base_text") if k in x}
    new = {x["text"] for x in neg_test + dis_test}
    for name, parts in blocks.items():
        texts = [t for part in parts for t, _ in part]
        assert len(set(texts)) == len(texts), name + ": duplicates"
        assert not set(texts) & (base | evals | new), name + ": overlap with training or test data"
        bad = [t for t in texts for h in held if (EN[h] if name == "codemix" else h) in t]
        assert not bad, (name, bad[:2])
        print(name, [len(p) for p in parts], "per department:", sorted(Counter(d for _, d in parts[0]).values()),
              "mean words %.1f" % (sum(len(t.split()) for t in texts) / len(texts)))
    assert len(new) == len(neg_test) + len(dis_test) and not new & base
    for name, rows in (("NEG2", neg_test), ("DISTRACTOR2", dis_test)):
        assert all(len(list(g)) == 4 for _, g in itertools.groupby(rows, key=lambda r: r["group"]))
        first = []
        for r in rows:
            a, b = r["text"].find(r["phrase"]), r["text"].find(r["other_phrase"])
            assert a >= 0 and b >= 0 and (a < b) == r["label_first"], r
            first.append(a < b)
        print(name, len(rows), "'take the first phrase' scores %.1f%%" % (100 * sum(first) / len(first)),
              "per department:", sorted(Counter(r["department"] for r in rows).values()))
    print("held out:", len(held), "phrases")


if __name__ == "__main__":
    main()
