# Business Case Bootcamp

[![build](https://github.com/nicolofarruggio-droid/business-cases-public/actions/workflows/build.yml/badge.svg)](https://github.com/nicolofarruggio-droid/business-cases-public/actions/workflows/build.yml)

**A bilingual (French / Italian) self-study course for consulting case interviews, built as validated data and compiled into an offline page.**

A self-study course that takes a complete beginner to the level expected in consulting case interviews (McKinsey, BCG, Bain and similar firms). It was written for an Italian speaker preparing interviews held **in French**.

**The course content is bilingual French / Italian by design.** Every lesson shows French on the left and Italian on the right, idea by idea on the same row, so the learner studies the method in the interview language while checking the meaning in their own. An English column exists for reference: the language buttons at the top switch the right-hand column to English (FR | EN) or show a single language. The lessons are kept exactly as written in French and Italian; everything around them in this repository (this README, script comments and messages, the page's navigation) is in English.

This repository is a public showcase copy of a private project. It contains the author's own lessons and the scripts that build them. See [What is not included](#what-is-not-included).

## What is in the course

The course plan (`lessons/00-roadmap.html`, "Document 00 · Plan du parcours / Piano del percorso") covers 12 weeks in 4 phases:

| Phase | Français | Italiano | English | Weeks |
|-------|----------|----------|---------|-------|
| 1 | Fondations | Fondamenta | Foundations | 1–2 |
| 2 | Les familles de cas | Le famiglie di casi | Case families | 3–5 |
| 3 | Pratique guidée | Pratica guidata | Guided practice | 6–9 |
| 4 | Simulation et excellence | Simulazione ed eccellenza | Simulation | 10–12 |
| — | Fil rouge : calcul | Filo conduttore: calcolo | Common thread: math | 1–8 |

**Phase 1 · Foundations (weeks 1–2).** Understand what a case interview is and how it is scored, then learn the 5-step method (listen, restate and clarify, structure, analyse, synthesise) and the 4 thinking logics: MECE issue trees, hypothesis-driven work, the pyramid principle and the "so what". The phase is passed when the learner can build a three-level MECE tree on any problem in under three minutes and present it top-down.

**Phase 2 · Case families (weeks 3–5).** One lesson per family of cases: profitability, market sizing, market entry, growth, pricing, product launch, mergers and acquisitions, operations and costs, and unusual cases (public sector, non-profit). Each lesson gives the logic of the family, its issue tree, the questions to ask and the classic mistakes. The phase is passed when the learner recognises the family of a prompt within 30 seconds and adapts the structure to the client.

**Phase 3 · Guided practice (weeks 6–9).** Full cases in both interview formats (candidate-led and interviewer-led), two to three a week, each scored with the five-criterion feedback grid; the weakest part is redone until it is clean. The phase is passed at 4/5 or more on every criterion, three cases in a row.

**Phase 4 · Simulation and excellence (weeks 10–12).** Real interview conditions, slightly harder than reality: timed cases, difficult and unusual prompts, a demanding interviewer who interrupts, written cases with slides, and the fit interview. The goal is to hold a 35-minute case under pressure and finish with a sharp synthesis.

**Common thread · Math and charts (weeks 1–8).** Fifteen minutes a day without a calculator, alongside phases 1 and 2: orders of magnitude, percentages, margins and break-even, growth and CAGR, investment and payback, reading charts. The target is a three-step calculation done right in under two minutes while talking out loud.

The plan page explains what interviewers assess, the 5-step method, the 4 thinking logics, the case families, a math toolkit, a short invented "case in miniature", a feedback grid, classic pitfalls and a FR · IT · EN glossary.

It then opens **23 lessons** of 25–35 minutes each:

| Group | Lessons |
|-------|---------|
| Foundations (`fondations`) | L0 The consultant's job · L1 What a case interview is · L2 The 5-step method · L3 MECE and issue trees · L4 Hypotheses, pyramid and synthesis |
| Math (`calcul`) | C1 Orders of magnitude · C2 Percentages · C3 Margins and break-even · C4 Growth and CAGR · C5 Investment and valuation basics · C6 Reading charts |
| Tools (`outils`) | O1 Structured brainstorming · O2 Business and finance basics · O3 Classic frameworks and industry knowledge |
| Case families (`familles`) | L5 Profitability · L6 Market sizing · L7 Market entry · L8 Growth · L9 Pricing · L10 Product launch · L11 M&A · L12 Operations and costs · L13 Unusual cases |

Every lesson follows the same shape: *En bref / In breve*, a glossary table (*Les mots à connaître / Le parole da conoscere*), explained sections with formulas, issue trees and phrases to say in the interview, common mistakes, drills with answers and a recap.

## Repository structure

```
lessons/
  00-roadmap.html        the course page (plan + all 23 lessons embedded, works offline)
  course/                one JSON file per lesson + index.json (generated by step 2 below, not committed)
  cases/index.json       empty placeholder for the practice-case library (not included)
course-src/
  lessons/               lesson sources (JSON, FR/IT/EN blocks)
  lesson_brief.md        brief: lesson schema, block types, trilingual rules
  expand_brief.md        brief: rewrite for a complete beginner
  compact_brief.md       brief: final, shorter version
  merge_lessons.py       validates lessons and merges them in course order
  split_lessons.py       splits the merged file into index + one file per lesson
  embed_lessons.py       embeds the lessons inside the HTML page
cases-src/
  print/build_print.py   printable A4 sheets, one MECE tree per family
  print/mece/*.json      data for those sheets (questions to ask per branch, in French)
```

## How the lessons are built

Lessons are data, not hand-written HTML. Each lesson is a JSON file made of typed blocks (`h`, `p`, `list`, `steps`, `formula`, `tree`, `table`, `say`, `note`, `pitfalls`, `drill`), each with `fr`, `it` and `en` text that must have the same structure in all three languages. The briefs in `course-src/` are the instructions given to the AI agents that drafted and revised the lessons, in three passes (first draft → beginner rewrite → final condensed version). They still mention the practice-case library and the time targets of the private version.

> **Note.** The lessons themselves also refer to a library of 63 published practice cases ("in the library", "a real case from the library"). That library was built from third-party casebooks and is **not** part of this public version, so those references point to cases you will not find here; the lessons stand on their own without them.

```sh
# 1. validate and merge the lesson sources in course order
python3 course-src/merge_lessons.py course-src/lessons lessons/cases/index.json lessons.json
# 2. split into a light index + one file per lesson
python3 course-src/split_lessons.py lessons.json lessons/course
# 3. embed the lessons in the page so it works without a server
python3 course-src/embed_lessons.py lessons/00-roadmap.html lessons/course

# printable MECE sheets, one per case family
python3 cases-src/print/build_print.py mece-sheets.html
```

`merge_lessons.py` checks that every block exists in all three languages, that lists and tables have the same length in each language, and that any referenced case id exists.

The build is reproducible: on every push, GitHub Actions runs these steps in a temporary folder and checks that the rebuilt page is byte-identical to the committed `lessons/00-roadmap.html` ([`.github/workflows/build.yml`](.github/workflows/build.yml)).

## How to open it

Open `lessons/00-roadmap.html` in a browser. The lessons are embedded, so no server is needed. The "Course" tab shows the plan and the lesson list; "Chapters" jumps to any section or lesson. Use the buttons at the top to choose the columns: FR | IT (default), FR | EN, or a single language. Progress ("mark as studied") is saved in your browser.

The page was originally published as a Claude artifact. It still contains the optional code that syncs practice progress there; outside that environment it does nothing.

## How it was built

Built by directing AI coding agents (Claude Code): the author designed the course, wrote the briefs and quality rules, reviewed the output and iterated; the agents drafted the trilingual lessons, the build scripts and the page.

## What is not included

Third-party material is **not included** in this repository:

- The practice-case library of the private version (cases from firm websites and business-school consulting-club casebooks, with their official solutions in translation), together with the coach's commentaries and model walkthroughs built on those cases, and the page that presented one case per family.
- The step-by-step worked examples on those real cases have been removed from the lessons, and the lesson durations were lowered to match. The lessons keep only short, attributed references to some published cases (a title and one fact or number).
- The scripts and briefs of the practice-case pipeline, audio recordings and their generation scripts, and personal study notes.

The "Practice cases" tab of the page only shows a note saying the library is not included.

## License

MIT, see [LICENSE](LICENSE). The license covers the author's own content and code in this repository; names of firms, schools and published cases mentioned in the lessons belong to their owners.
