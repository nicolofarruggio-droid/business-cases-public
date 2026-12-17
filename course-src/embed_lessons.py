"""Embed the full lessons inside the page, so opening a lesson needs no extra download.

usage: python embed_lessons.py PAGE_HTML LESSONS_DIR
Writes every lesson (course order from course/index.json order or ORDER below) into
<script id="lessons-data" type="application/json"> in the page.
"""
import json
import os
import re
import sys

ORDER = ["L0", "L1", "L2", "L3", "L4", "C1", "C2", "C3", "C4", "C5", "C6", "O1", "O2", "O3",
         "L5", "L6", "L7", "L8", "L9", "L10", "L11", "L12", "L13"]
page, src = sys.argv[1:3]
lessons = []
for lid in ORDER:
    path = os.path.join(src, lid + ".json")
    if os.path.exists(path):
        L = json.load(open(path, encoding="utf-8"))
        L["id"] = lid
        lessons.append(L)
data = json.dumps(lessons, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/").replace("<!--", "<\\!--")
s = open(page, encoding="utf-8").read()
tag = '<script id="lessons-data" type="application/json">'
if tag in s:
    s = re.sub(r'<script id="lessons-data" type="application/json">.*?</script>', lambda m: tag + data + "</script>", s, count=1, flags=re.S)
else:
    s = s.replace('<script id="audio-ready"', tag + data + "</script>\n" + '<script id="audio-ready"', 1)
open(page, "w", encoding="utf-8").write(s)
print(f"{len(lessons)} lessons embedded, page is now {len(s.encode()) // 1024} KB")
