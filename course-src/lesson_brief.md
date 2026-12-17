# Brief: writing lessons for the Business Case Bootcamp course

You are writing study lessons for a trilingual (French / Italian / English) course that prepares a student, starting from zero, for case interviews at McKinsey, BCG, Bain and similar firms. After the course the student practises on a library of 63 REAL cases (from firm websites and top business-school casebooks) stored in `lessons/cases.json` (fields: id, title, source.org, family, prompt, steps, recommendation). The lessons must teach EVERYTHING the student needs to know to tackle those cases: concepts, method, structures, formulas, business knowledge, phrases to use, common mistakes.

The course page already contains a short overview (the 5-step method, the 4 thinking logics, an overview of the 8 case families, a feedback grid). Your lessons go much deeper. The page lets the student read French on the left and Italian or English on the right, so every text must exist in all three languages with the same meaning and the same structure.

## Hard rules
1. Teaching content (concepts, methods, formulas, business knowledge) is yours to write, and must be accurate and standard practice in consulting interviews.
2. **Do not invent business cases or case solutions.** When a lesson needs a worked example of a full case, use a REAL case from `cases.json` (cite it by its exact title and source org, e.g. « Coffee Co » (Berkeley Haas Consulting Club)) and explain how the lesson's method applies to it, staying consistent with that case's steps and recommendation in the JSON. Short neutral illustrations of a formula with simple numbers (e.g. "fixed costs 1,000, unit margin 20 → break-even 50 units") are fine; invented stories with a client and a full solution are not.
3. Drills are allowed and encouraged: mental-math exercises, "what clarifying questions would you ask about <prompt of a real case from cases.json>", "draw the first level of the issue tree for <real case prompt>", "which framework fits", etc. Every drill has an answer. When the drill uses a real case, the answer must be consistent with that case's solution in cases.json.
4. Natural, correct French, Italian and English. Address the student as "tu" in French and Italian, "you" in English. French: « » quotes with non-breaking feel, decimal comma; Italian: «» quotes, decimal comma; English: " " quotes, decimal point. Consulting terms commonly used in English (MECE, issue tree, so what, break-even, top-down, framework) can stay in English in FR/IT, with the local term on first use.
5. Depth: each lesson should be complete enough to study from: typically 1,200–2,500 words per language, 15–35 blocks, plus 4–8 drills with answers, plus a recap of 5–8 key points. Prefer concrete, actionable content (checklists, question banks, issue-tree templates, phrases to say, pitfalls) over generic prose.

## Output format
Write ONE JSON file per lesson to `<scratchpad>/lessons/<ID>.json` (create the folder if needed), and validate each with `python3 -c "import json;json.load(open(PATH))"`. Structure:

```json
{
  "id": "L5",
  "group": "fondations" | "calcul" | "outils" | "familles",
  "title": {"fr": "...", "it": "...", "en": "..."},
  "goal": {"fr": "One sentence: what you will be able to do after this lesson", "it": "...", "en": "..."},
  "minutes": 60,
  "family": "rentabilite",            // ONLY for case-family lessons (L5–L13): one of rentabilite, estimation, entree, croissance, prix, lancement, ma, operations, atypique
  "blocks": [ ... ],
  "recap": {"fr": ["...", "..."], "it": ["...", "..."], "en": ["...", "..."]}
}
```

Block types (every text in fr/it/en; lists must have the same number of items in each language):
- `{"t": "h", "fr": "Section heading", "it": "...", "en": "..."}`
- `{"t": "p", "fr": "Paragraph (plain text, no HTML, no markdown)", "it": "...", "en": "..."}`
- `{"t": "list", "fr": ["item", "item"], "it": [...], "en": [...]}` — bullet list
- `{"t": "steps", "fr": [...], "it": [...], "en": [...]}` — numbered list (only for real sequences)
- `{"t": "formula", "fr": "one formula or calculation per line, lines separated by \n", "it": "...", "en": "..."}` — shown in monospace
- `{"t": "tree", "fr": "Root\n  Branch 1\n    Sub-branch\n  Branch 2", "it": "...", "en": "..."}` — issue tree, 2 spaces of indent per level
- `{"t": "table", "fr": {"head": ["Col1", "Col2"], "rows": [["a", "b"]]}, "it": {...}, "en": {...}}`
- `{"t": "say", "fr": "A sentence to say in the interview", "it": "...", "en": "..."}` — use the formal "vous"/"Lei"/"you" here, as with an interviewer
- `{"t": "note", "fr": "Coach's tip", "it": "...", "en": "..."}`
- `{"t": "pitfalls", "fr": ["Mistake → what to do instead", ...], "it": [...], "en": [...]}`
- `{"t": "example", "case": "<case id from cases.json>", "fr": "How this lesson applies to that real case", "it": "...", "en": "..."}`
- `{"t": "drill", "q": {"fr": "...", "it": "...", "en": "..."}, "a": {"fr": "...", "it": "...", "en": "..."}, "case": "<optional case id>"}`

For case-family lessons the page automatically lists the practice cases of that family at the end, so do not list them yourself; do use 1–2 `example` blocks on real cases of that family.

Final message: list of files written, word count per language for each, and any doubt about accuracy.
