# Bismillah 2027 — AI/ML Learning OS

Personal **Math for Machine Learning** learning system: Claude Code acts as tutor, examiner and progress recorder; Git-backed Markdown files are the learning record; an optional Streamlit dashboard shows a read-only view.

**Profile:** basic/rusty math · 5–7 hours/week · balanced style (intuition → derivation → practice → code) · practical ML goal · Python/NumPy.

---

## What's inside

An 8–10 week curriculum that rebuilds the math behind ML from algebra up to a linear regression model written from scratch in NumPy. Every topic follows the same loop: intuition → notation → formal math → worked example → ML use case → learner attempt → NumPy implementation. Progress is only recorded from real evidence (answers, explanations, code), never from reading alone.

## Goals

1. **Read ML equations comfortably**: notation, functions, Σ, logs, vectors, matrices, gradients.
2. **Compute by hand and in NumPy**: dot products, `X @ w + b`, derivatives, MSE, probabilities.
3. **Understand optimization**: derive gradients and implement gradient descent.
4. **Reason about uncertainty**: probability, Bayes, distributions, expectation/variance.
5. **Capstone (weeks 9–10)**: build linear regression from scratch (MSE, gradients, learning-rate experiments, evaluation).
6. Reach **Proficient** (rubric 3–4 across four dimensions, at least two task types) on the core modules, not just exposure.

## How the structure works

```
CLAUDE.md                  Tutor contract: teaching order, prompt modes, assessment rules
README.md                  This file: overview, goals, progress tracker
curriculum/
  roadmap.md               10-week plan: modules, topics, practical outcomes
  latex/preamble.tex       Shared LaTeX style for all lessons
  week-NN/                 Per week: lesson-NN-*.tex (+ compiled .pdf, .md mirror), assessment.md
learner/                   The learner record (source of truth)
  profile.md               Background, time budget, learning style
  knowledge-map.md         Status per concept (Not started → Proficient)
  learning-journal.md      Append-only session log
  misconceptions.md        Errors actually made, with diagnosis and fix
  dashboard-data.json      Projection of the Markdown record for the dashboard
assessments/
  assessment-protocol.md   4-dimension rubric (0–4) + error-handling procedure
  templates/               Assessment record template
projects/
  numpy-exercises/         Per-lesson NumPy code (e.g. lesson-01-prediction.py)
  README.md                Lesson tasks + capstone description
templates/                 Lesson (.md + .tex), recap and checkpoint templates
resources/                 Glossary + reference links (3B1B, MML book, Khan, StatQuest)
dashboard/                 Optional read-only Streamlit app
```

**Reading order for a new session:** `CLAUDE.md` → `learner/profile.md` → `curriculum/roadmap.md` → `learner/knowledge-map.md` → latest entry in `learner/learning-journal.md`.

**Data flow:** learner attempts → tutor assesses (`assessments/`) → record updated (`learner/*.md`) → JSON projection (`dashboard-data.json`) → this README's tracker.

**Prompt modes** (conventions, not commands): `/start`, `/teach <topic>`, `/recall`, `/quiz`, `/exam <scope>`, `/reflect`, `/implement`, `/review`, `/progress`, `/next`.

**Assessment dimensions:** conceptual · mathematical · problem solving/transfer · implementation, each scored 0–4 separately.

---

## Progress tracker

> Updated at every checkpoint that is passed. Status follows `learner/knowledge-map.md`; scores are only filled after a real assessment.
> Legend: ⬜ Not started · 🟦 Introduced · 🟨 Developing/Practicing · ✅ Passed · 🔁 Needs review

**Overall progress:** 0% · **Current:** Week 1, Lesson 01 (Introduced, not assessed) · **Last updated:** 2026-12-06

| Week | Module | Checkpoint | Status | Scores (C/M/P/I) | Date passed |
|---|---|---|---|---|---|
| 1 | Foundations | Lesson 01 practice + reflection | 🟦 Introduced | — | — |
| 1 | Foundations | Week 01 assessment | ⬜ | — | — |
| 2 | Linear algebra I | Vectors, norms, dot product | ⬜ | — | — |
| 3 | Linear algebra II | Matrices, `X @ w + b` | ⬜ | — | — |
| 4 | Calculus I | Derivatives of simple losses | ⬜ | — | — |
| 5 | Calculus II / optimization | Gradient descent implemented | ⬜ | — | — |
| 6 | Probability I | Conditional probability, Bayes | ⬜ | — | — |
| 7 | Probability II | Distributions, expectation, variance | ⬜ | — | — |
| 8 | Discrete math / review | Sets, logic, counting, convexity | ⬜ | — | — |
| 9–10 | Capstone | Linear regression from scratch | ⬜ | — | — |

### Checkpoint log

Append one line per passed checkpoint (newest last). Never invent dates or scores.

- 2026-12-06 — Setup: Learning OS initialized, Lesson 01 prepared. No learner evidence yet.

---

## Getting started

1. Open this folder and launch Claude Code from its root.
2. Ask: `Read CLAUDE.md and resume my learning session.` (or `/start`)
3. Read lessons in VS Code: open `curriculum/week-NN/lesson-NN-*.pdf`, or open the `.tex` and press save. LaTeX Workshop builds with `tectonic` (configured in `.vscode/settings.json`) and previews in a tab. Manual build: `cd curriculum/week-01 && tectonic lesson-01-foundations.tex`
4. Run the Lesson 01 exercise: `python projects/numpy-exercises/lesson-01-prediction.py`
5. Optional dashboard:
   `python -m venv .venv && source .venv/bin/activate && pip install -r dashboard/requirements.txt && streamlit run dashboard/app.py`

Markdown is the source of truth; dashboard JSON is a projection. Hosted app, auth, database and LLM API integration are out of scope for V1. Keep the GitHub repository private.
