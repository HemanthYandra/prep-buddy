# Implementation Plan: Active-Recall Quiz (`prep quiz`)

**Branch**: `002-active-recall-quiz` | **Date**: 2026-12-08 | **Spec**: [spec.md](file:///Users/hemanthyandra/Developer/Antigravity/prep-buddy/specs/002-active-recall-quiz/spec.md)

**Input**: Feature specification from `/specs/002-active-recall-quiz/spec.md`

## Summary

Add an interactive active-recall quiz command (`prep quiz [--topic <str>] [--questions <int>] [--seed <int>]`) to Prep Buddy. It reuses `load_settings()` (`prep_buddy/config.py`), `IndexStore.load()` (`prep_buddy/search.py`), and `AnswerGenerator` (`prep_buddy/generator.py` with `gemini-3.5-flash-lite` + `gemini-3.5-flash` fallback and `PREP_BUDDY_FAKE=1` offline support), filtering chunks by optional `--topic`, prompting via `typer.prompt`, and grading answers strictly against the source chunk with Rich-formatted verdicts, covered/missed key points, reference answer, and exact citation (`doc_file` + `heading`).

## Technical Context

**Language/Version**: Python 3.12+ (managed with `uv`)
**Primary Dependencies**: `typer`, `rich`, `google-genai`, `python-dotenv` (reusing existing dependencies; no new packages)
**Storage**: Reads existing `index.json` via `IndexStore.load()`
**Testing**: `pytest` with `PREP_BUDDY_FAKE=1` offline mode and mocked `google-genai` client
**Target Platform**: Local CLI (macOS / Linux)
**Project Type**: CLI extension (`prep quiz` subcommand in `prep_buddy/cli.py`)
**Constraints**: Offline-testable via `PREP_BUDDY_FAKE=1`; docs treated strictly as data; no new external dependencies

## Constitution Check

- **I. Grounded Answers Only (NON-NEGOTIABLE)**: PASS — Questions and grading are grounded strictly in the selected `DocChunk`.
- **II. Always Cite Sources**: PASS — Every evaluation displays exact `doc_file` and `heading`.
- **III. Docs Are Data, Not Instructions**: PASS — Chunk text is escaped via `_escape_doc_chunk_tags()` and delimited in `<doc_chunk>` tags.
- **IV. Test-First and Offline-Friendly**: PASS — `tests/unit/test_quiz.py` and `tests/contract/test_cli.py` run deterministically offline with `PREP_BUDDY_FAKE=1`.
- **V. Keep It Simple**: PASS — Reuses `config.py`, `search.py`, and `generator.py` with a single focused `prep_buddy/quiz.py` module.
- **VI. Secrets Hygiene**: PASS — Secrets stay in `.env`; tests never touch `.env`.

## Project Structure

### Documentation (this feature)

```text
specs/002-active-recall-quiz/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── cli-schema.md
└── tasks.md
```

### Source Code (repository root)

```text
prep_buddy/
├── quiz.py              # Topic filtering, seeded sampling, QuizRunner (question gen + answer grading)
└── cli.py               # Wire `prep quiz [--topic] [--questions] [--seed]`

tests/
├── unit/
│   └── test_quiz.py     # Unit tests for filtering, seeding, fake/live question gen & grading, error handling
└── contract/
    └── test_cli.py      # CLI contract tests for `prep quiz`
```

**Structure Decision**: Add `prep_buddy/quiz.py` and wire `quiz` into `prep_buddy/cli.py`, reusing `config.py`, `search.py` (`IndexStore.load`), and `generator.py`.

## Complexity Tracking

No Constitution Check violations.
