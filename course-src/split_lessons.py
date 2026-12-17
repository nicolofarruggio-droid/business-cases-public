"""Split lessons.json into a light index plus one file per lesson, so the page loads fast.

usage: python split_lessons.py LESSONS_JSON OUT_DIR
"""
import json
import os
import sys

src, out = sys.argv[1:3]
os.makedirs(out, exist_ok=True)
lessons = json.load(open(src, encoding="utf-8"))
index = []
for L in lessons:
    index.append({k: L[k] for k in ("id", "group", "title", "goal", "minutes", "family") if k in L})
    json.dump(L, open(os.path.join(out, L["id"] + ".json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
json.dump(index, open(os.path.join(out, "index.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(f"{len(index)} lessons split into {out}")
