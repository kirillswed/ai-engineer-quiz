# English Version Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** The quiz works in English and Russian with a RU | EN switcher, topic tiles show a checkbox, and the repo is presented in English with a link to the site.

**Architecture:** English text lives next to the Russian text in each question object. `build.py` refuses to build if any translation is missing. `src/template.html` gets one dictionary of interface strings per language and re-renders the current view when the language changes.

**Tech Stack:** static HTML/CSS/JS in one file, Python 3 build script, GitHub Pages from `main`.

**Spec:** `docs/superpowers/specs/2026-12-05-english-version-design.md`

## Global Constraints

- Question fields added: `q_en` (string), `opts_en` (4 distinct non-empty strings, same order as `opts`), `why_en` (string). `a`, `id`, `topic`, `level`, `en` stay unchanged.
- Default language: Russian if `navigator.language` starts with `ru`, otherwise English. The choice is stored in the existing state object as `S.lang` (`"ru"` or `"en"`) under the existing key `ai-engineer-quiz-v1`.
- `<html lang>` equals the current language.
- Git: work on `feature/english-version`, merge into `dev`, fast-forward `main`, push both. Author from the global git config, no AI attribution lines.

## Review Focus

- State saved before this change (no `lang`) loads with progress intact and picks the default language.
- Switching language in the middle of a question keeps the same question, the same option order and, if already answered, the marked answer.
- "Copy results" text and the wrong-answer review are in the current language.
- English counts read naturally ("1 question", "192 questions"); Russian keeps its plural forms.
- Phone width (375 px): the switcher and the topic checkboxes fit without overlapping the topic count.

---

### Task 1: Require translations in the build

**Files:**
- Modify: `build.py` (`FIELDS`, `check()`)

- [ ] **Step 1:** add `q_en`, `opts_en`, `why_en` to `FIELDS`; validate `opts_en` like `opts` (4 distinct non-empty strings) and `q_en`/`why_en` as non-empty.
- [ ] **Step 2:** run `python build.py`. Expected now: exit code 1 with a "missing q_en" problem for every question (192).

### Task 2: Translate the questions

**Files:**
- Modify: `src/questions/part1.json` … `part4.json`

- [ ] **Step 1:** translate in four parallel batches, one file each. Rules: same meaning and same correct option; options of similar length, correct one not the longest; plain interview English; technical terms and product names unchanged; Russian-specific quotes rendered in English.
- [ ] **Step 2:** proofread every translated question.
- [ ] **Step 3:** run `python build.py`. Expected: `problems: none`, 192 questions.

### Task 3: Language switcher and topic checkboxes

**Files:**
- Modify: `src/template.html`

**Interfaces:**
- Produces: `L` (current language), `t(key)` for interface strings, `qf(d, field)` returning the question field for the current language (`q`, `opts`, `why`), `setLang(lang)` that saves `S.lang`, sets `<html lang>`, and re-renders the visible view.

- [ ] **Step 1:** move every interface string and topic name into a `ru`/`en` dictionary; add the RU | EN switcher to the header (two buttons with `aria-pressed`).
- [ ] **Step 2:** re-render on switch: setup → `setup()`; quiz → re-render the current question with its stored option order and, if answered, its marks and explanation; results → `results()`.
- [ ] **Step 3:** add a checkbox mark to each topic tile, filled when selected.
- [ ] **Step 4:** `python build.py --write`, then check in the browser: both languages on all three views, switch mid-question, copy-results text, old saved state, reload keeps the language, 375 px width.

### Task 4: README, merge, publish

**Files:**
- Modify: `README.md`

- [ ] **Step 1:** rewrite README in English with the site link, how progress is stored, the question format including the new fields, and how to rebuild.
- [ ] **Step 2:** commit on the feature branch, merge into `dev` (`--no-ff`), fast-forward `main`, push both.
- [ ] **Step 3:** `gh repo edit --homepage https://kirillswed.github.io/ai-engineer-quiz/` and an English description.
- [ ] **Step 4:** wait for the Pages build, open the live site, check both languages and that progress survives a reload.
