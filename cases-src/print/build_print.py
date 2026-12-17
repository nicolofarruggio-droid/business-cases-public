"""Build printable A4-landscape sheets: one MECE general tree per family.

Layout: header · "Before the tree" band · MECE tree (root, branches, leaves with questions) · "Cross-checks" band.
The tree content (data in mece/*.json) stays in French, the language of the interviews; the sheet chrome is in English.
usage: python build_print.py OUT_HTML [family ...]
"""
import html
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "mece")
NAMES = {"rentabilite": "Profitability", "estimation": "Market sizing", "entree": "Market entry",
         "croissance": "Growth", "prix": "Pricing", "lancement": "Product launch",
         "ma": "Mergers and acquisitions", "operations": "Operations and costs", "atypique": "Unusual cases"}
ORDER = list(NAMES)
e = html.escape

CSS = """
@page { size: A4 landscape; margin: 7mm 8mm; }
* { box-sizing: border-box; }
body { margin: 0; font-family: "IBM Plex Sans", "Segoe UI", Arial, sans-serif; color: #0e1a2b; background: #fff; }
.sheet { width: 281mm; height: 196mm; page-break-after: always; display: flex; flex-direction: column; gap: 2mm; overflow: hidden; font-size: var(--fs, 7.4pt); }
.sheet:last-child { page-break-after: auto; }
.head { display: flex; align-items: baseline; justify-content: space-between; border-bottom: 2px solid #0e1a2b; padding-bottom: 1.2mm; }
.head h1 { font-family: "Archivo", Arial, sans-serif; font-size: 15pt; margin: 0; letter-spacing: -.01em; }
.head h1 span { color: #0a6b55; font-weight: 600; margin-right: 3mm; }
.head .mece { font: 600 7pt "IBM Plex Sans", Arial, sans-serif; color: #0a6b55; border: 1px solid #0a6b55; border-radius: 99px; padding: .4mm 2mm; margin-left: 3mm; vertical-align: 2px; }
.legend { font-size: 6.8pt; color: #536173; display: flex; gap: 3.5mm; align-items: center; }
.legend i { display: inline-block; width: 8px; height: 8px; border-radius: 2px; margin-right: 1.2mm; vertical-align: -1px; }
.band { display: grid; grid-template-columns: 30mm 1fr; gap: 2mm; align-items: stretch; }
.band .lab { font: 700 7.4pt/1.2 "Archivo", Arial, sans-serif; text-transform: uppercase; letter-spacing: .05em; display: flex; align-items: center; padding: 1.5mm 2mm; border-radius: 1.6mm; }
.band.avant .lab { background: #e7f2ee; color: #0a6b55; }
.band.checks .lab { background: #fbe9e7; color: #9b2c1f; }
.band .cards { display: grid; gap: 1.6mm; }
.tree { flex: 1; display: grid; grid-template-columns: 36mm 1fr; min-height: 0; }
.root { align-self: center; background: #0e1a2b; color: #fff; border-radius: 3mm; padding: 3mm; font-family: "Archivo", Arial, sans-serif; font-weight: 700; font-size: 9.5pt; line-height: 1.25; position: relative; margin-right: 5mm; }
.root .f { display: block; margin-top: 2mm; font: 500 7pt/1.3 "IBM Plex Mono", monospace; color: #b9e3d5; }
.root::after { content: ""; position: absolute; right: -5mm; top: 50%; width: 5mm; border-top: 1.4px solid #0e1a2b; }
.branches { display: flex; flex-direction: column; gap: 1.8mm; border-left: 1.4px solid #0e1a2b; padding-left: 4mm; min-height: 0; }
.row { flex: 1 1 auto; display: grid; grid-template-columns: 36mm 1fr; align-items: stretch; position: relative; }
.row::before { content: ""; position: absolute; left: -4mm; top: 50%; width: 4mm; border-top: 1.4px solid #0e1a2b; }
.node { align-self: center; border: 1.6px solid #0e1a2b; border-radius: 2mm; padding: 1.6mm 2mm; font-family: "Archivo", Arial, sans-serif; font-weight: 700; font-size: 1.18em; line-height: 1.2; position: relative; margin-right: 3.5mm; background: #fff; }
.node::after { content: ""; position: absolute; right: -3.5mm; top: 50%; width: 3.5mm; border-top: 1px solid #9aa6b6; }
.node .n { display: block; font: 500 .8em "IBM Plex Mono", monospace; color: #0a6b55; margin-bottom: .5mm; }
.node .when { display: block; font: italic 400 .78em/1.25 "IBM Plex Sans", Arial, sans-serif; color: #536173; margin-top: .8mm; }
.leaves { display: grid; gap: 1.6mm; border-left: 1px solid #9aa6b6; padding-left: 2.2mm; }
.leaf { border: 1px solid #cfd6df; border-radius: 1.6mm; padding: 1.3mm 1.8mm; display: flex; flex-direction: column; gap: .6mm; background: #f6f8fa; min-width: 0; }
.band .leaf { background: #fff; }
.leaf b { font-size: 1.06em; line-height: 1.2; }
.leaf .lv { font-size: .9em; color: #536173; line-height: 1.25; }
.leaf ul { margin: auto 0 0; padding: .8mm 1.3mm .8mm 4mm; background: #fff4e3; border-left: 2px solid #b8650a; border-radius: 1mm; display: grid; gap: .4mm; }
.leaf li { line-height: 1.24; color: #3d2400; }
.leaf li::marker { content: "? "; color: #b8650a; font-weight: 700; }
.foot { font-size: 6.4pt; color: #7b8696; display: flex; justify-content: space-between; }
"""


def leaf(x):
    items = "".join(f"<li>« {e(q['fr'])} »</li>" for q in x["q"])
    return f'<div class="leaf"><b>{e(x["t"]["fr"])}</b><span class="lv">{e(x["l"]["fr"])}</span><ul>{items}</ul></div>'


def band(cls, label, leaves):
    return (f'<div class="band {cls}"><div class="lab">{label}</div>'
            f'<div class="cards" style="grid-template-columns:repeat({len(leaves)},1fr)">{"".join(leaf(x) for x in leaves)}</div></div>')


def sheet(G, n):
    rows = []
    for i, b in enumerate(G["branches"]):
        cards = "".join(leaf(x) for x in b["leaves"])
        rows.append(f'<div class="row"><div class="node"><span class="n">{i + 1}</span>{e(b["t"]["fr"])}'
                    f'<span class="when">{e(b["when"]["fr"])}</span></div>'
                    f'<div class="leaves" style="grid-template-columns:repeat({len(b["leaves"])},1fr)">{cards}</div></div>')
    f = G.get("formula", {}).get("fr", "")
    return (f'<section class="sheet"><div class="head"><h1><span>{n:02d}</span>{e(NAMES[G["family"]])} – general tree<span class="mece">MECE</span></h1>'
            f'<div class="legend"><span><i style="background:#e7f2ee"></i>Before the tree</span>'
            f'<span><i style="border:1.6px solid #0e1a2b"></i>Branch</span>'
            f'<span><i style="background:#f6f8fa;border:1px solid #cfd6df"></i>Leaf</span>'
            f'<span><i style="background:#fff4e3;border-left:2px solid #b8650a"></i>Question to ask</span>'
            f'<span><i style="background:#fbe9e7"></i>Cross-checks</span></div></div>'
            + band("avant", "Before the tree", G["avant"]) +
            f'<div class="tree"><div class="root">{e(G["root"]["fr"])}{f"<span class=f>{e(f)}</span>" if f else ""}</div>'
            f'<div class="branches">{"".join(rows)}</div></div>'
            + band("checks", "Cross-checks", G["checks"]) +
            f'<div class="foot"><span>Branches and leaves: mutually exclusive, collectively exhaustive · adapt the words to the industry · box in red what is specific to the case</span><span>{n}/9</span></div></section>')


out = sys.argv[1]
fams = sys.argv[2:] or ORDER
data = [json.load(open(os.path.join(DATA, k + ".json"), encoding="utf-8")) for k in fams]
body = "".join(sheet(G, ORDER.index(G["family"]) + 1) for G in data)
page = ('<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>General MECE trees by case family</title>'
        '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@600;700&family=IBM+Plex+Sans:ital,wght@0,400;0,600;1,400&family=IBM+Plex+Mono:wght@500&display=swap">'
        f'<style>{CSS}</style></head><body>{body}</body></html>')
open(out, "w", encoding="utf-8").write(page)
print("wrote", out, fams)
