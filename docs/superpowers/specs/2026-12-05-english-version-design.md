# English version and language switcher

## Why

The quiz is public on GitHub Pages and should be useful to people who don't read Russian. English becomes a first-class language; Russian stays available.

## Goals

- Every question, its four options and its explanation exist in English and Russian.
- A RU | EN switcher in the header. The default comes from the browser language (Russian → RU, anything else → EN). The choice is remembered.
- Progress is shared between languages (it is keyed by question id).
- Topic tiles get a visible checkbox, so it is obvious that the highlight means "selected".
- README in English with a link to the site; the repository's Website field points to the site; the repository description is in English.

## Non-goals

- More languages, machine translation in the browser, new questions.

## Anti-goals

- A translation where the correct option changes, becomes ambiguous, or stands out by length.
- Losing anyone's saved progress.

## Approaches

1. **English fields in the same question object** (`q_en`, `opts_en`, `why_en`), options in the same order as `opts`. Chosen: one place per question, the build can check that nothing is missing, and the answer index `a` stays shared.
2. Separate files per language keyed by id. Rejected: easy to let the two languages drift apart.
3. Machine translation at runtime. Rejected: technical terms come out wrong, and it needs a network call.

## Design

- `build.py` requires `q_en`, `opts_en` (4 distinct non-empty strings) and `why_en` for every question.
- `src/template.html` gets a dictionary of interface strings and topic names for both languages. Russian plural forms are only used in RU.
- `<html lang>` follows the chosen language. The language is stored in the existing state object, so old saved progress keeps working.
- The existing `en` field (a short interview line, already in English) is shown in both languages.
- Topic tiles show a checkbox mark that is filled when the topic is selected.
- Translation is done in four parallel batches (one per question file) and proofread before merging.
- Git: feature branch → `dev` → `main`, pushed; GitHub Pages builds from `main`.

## Left to the builder

- Exact English wording of the interface strings.
- Checkbox styling within the existing visual style.
