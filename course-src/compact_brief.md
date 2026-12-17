# Brief: final version of the lessons, 30–45 minutes each

The student's latest feedback: they want every lesson to give "all the information I need, precise, with context and maybe examples, but without dragging on: no lessons with more than an hour of content; ideally 30–45 minutes per lesson."

You will produce the FINAL version of some lessons by condensing the current long beginner version into a precise, complete, 30–45-minute lesson.

## Inputs
- Current long beginner version (use it as the main source of content, corrections and examples): `<scratchpad>/lessons2/<ID>.json`
- The JSON schema, block types and trilingual rules: `<scratchpad>/lesson_brief.md` (all hard rules still apply: never invent a case or a case solution; full worked examples only on REAL cases from `lessons/cases.json`, consistent with their data; everyday illustrations with simple numbers are fine and clearly labelled).

## Target
- Study time 30–45 minutes, including the exercises. That means about 2,800–4,000 words per language in total (drills and recap included) and about 35–55 blocks. Set `"minutes"` to a value between 30 and 45.
- Precise and complete: keep every idea the student needs for the practice cases; cut repetition, long glossaries, duplicate examples and secondary detail. Prefer one clear example per idea over several.
- Beginner-friendly: every technical term is defined before use (short glossary table or inline definition), with short sentences.

## Structure (in this order)
1. `h` "En bref / In breve / In short" + one `p` (3–4 sentences): what the topic is, why interviewers care, where it shows up in a case.
2. `h` "Les mots à connaître / Le parole da conoscere / Words to know" + one `table` (term · meaning · tiny example) with ONLY the 8–15 essential terms.
3. The core sections (`h` + `p`/`list`/`steps`/`formula`/`tree`/`table`/`say`/`note`): for each key idea, what it is → why it matters → how to do it, with one short example. Keep the most useful templates (issue trees, formulas, phrases to say).
4. ONE step-by-step worked example on a real case (the most instructive one from the long version): `h` naming the case and source, then a concise narration (what the candidate thinks and says, the data, each calculation, the so what), then an `example` block with the case id. A second real case may appear only as a short `example` block (2–4 sentences).
5. `pitfalls` (5–7 items, "Mistake → what to do instead").
6. Drills: 5–6 in total (2 easy checks first, then 3–4 case-style ones), each with a concise but complete answer. Keep drills whose numbers were verified; re-check any number you change with python.
7. `recap`: 5–7 points.

## Output
Write `<scratchpad>/lessons3/<ID>.json` (create the folder) with the same `id`, `group` and `family` as the long version. Build it with a python script kept outside lessons3 and check: valid JSON; all three languages in every block; same list lengths, table shapes and tree indentation across languages; every case id exists in cases.json; total words per language between 2,800 and 4,000 (count drills and recap too) and 35–55 blocks. Natural, correct French, Italian and English (FR « » with non-breaking spaces before : ; ? ! % and inside « », decimal comma; IT «» and decimal comma; EN " " and decimal point; "tu" in FR/IT body text, formal vous/Lei in `say` blocks).

Final message: files written, words per language and blocks for each, minutes, the real case used in the walkthrough, and anything you cut that you think the student might miss.
