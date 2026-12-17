"""Check the lesson files and combine them into lessons/lessons.json, in course order.

usage: python merge_lessons.py LESSON_DIR CASES_JSON OUT_JSON [FALLBACK_DIR]
A lesson missing from LESSON_DIR is taken from FALLBACK_DIR when given.
"""
import json
import os
import sys

ORDER = ["L0", "L1", "L2", "L3", "L4", "C1", "C2", "C3", "C4", "C5", "C6", "O1", "O2", "O3",
         "L5", "L6", "L7", "L8", "L9", "L10", "L11", "L12", "L13"]
LANGS = ("fr", "it", "en")
TYPES = {"h", "p", "list", "steps", "formula", "tree", "table", "say", "note", "pitfalls", "example", "drill"}

src, cases_path, out = sys.argv[1:4]
fallback = sys.argv[4] if len(sys.argv) > 4 else None
case_ids = {c["id"] for c in json.load(open(cases_path, encoding="utf-8"))}
lessons, problems = [], []


def check_text(obj, where):
    if not isinstance(obj, dict) or not all(isinstance(obj.get(l), str) and obj[l].strip() for l in LANGS):
        problems.append(f"{where}: missing language text")


def check_list(obj, where):
    if not isinstance(obj, dict) or not all(isinstance(obj.get(l), list) and obj[l] for l in LANGS):
        problems.append(f"{where}: missing language list")
    elif len({len(obj[l]) for l in LANGS}) != 1:
        problems.append(f"{where}: list lengths differ {[len(obj[l]) for l in LANGS]}")


for lid in ORDER:
    path = os.path.join(src, lid + ".json")
    if not os.path.exists(path) and fallback:
        path = os.path.join(fallback, lid + ".json")
    if not os.path.exists(path):
        problems.append(f"{lid}: file missing")
        continue
    L = json.load(open(path, encoding="utf-8"))
    L["id"] = lid
    check_text(L.get("title"), f"{lid} title")
    check_text(L.get("goal"), f"{lid} goal")
    check_list(L.get("recap"), f"{lid} recap")
    for i, b in enumerate(L.get("blocks", [])):
        where = f"{lid} block {i + 1} ({b.get('t')})"
        t = b.get("t")
        if t not in TYPES:
            problems.append(f"{where}: unknown type")
        elif t in ("list", "steps", "pitfalls"):
            check_list(b, where)
        elif t == "table":
            if not all(isinstance(b.get(l), dict) and b[l].get("rows") for l in LANGS):
                problems.append(f"{where}: table missing")
            elif len({len(b[l]["rows"]) for l in LANGS}) != 1:
                problems.append(f"{where}: table row counts differ")
        elif t == "drill":
            check_text(b.get("q"), where + " q")
            check_text(b.get("a"), where + " a")
        else:
            check_text(b, where)
        if b.get("case") and b["case"] not in case_ids:
            problems.append(f"{where}: unknown case id {b['case']}")
    lessons.append(L)

json.dump(lessons, open(out, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(f"{len(lessons)} lessons written to {out}")
for p in problems:
    print("PROBLEM", p)
