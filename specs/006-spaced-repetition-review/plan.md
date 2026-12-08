# Implementation Plan: Quiz History Persistence & Weak-Topic Review

**Branch**: `006-spaced-repetition-review` | **Date**: 2026-12-08 | **Spec**: [spec.md](file:///Users/hemanthyandra/Developer/Antigravity/prep-buddy/specs/006-spaced-repetition-review/spec.md)

**Input**: Feature specification from `/specs/006-spaced-repetition-review/spec.md`

## Summary

Add local quiz history persistence (`study_history.json` via `prep_buddy/history.py`), weak-topic review prioritization (`prep review [--topic] [--questions] [--all]`), per-folder mastery stats (`prep stats`), and Web UI Review Weak Spots integration (`GET /api/stats`, `mode: "review"` on `POST /api/quiz/question`, automatic recording on `POST /api/quiz/evaluate`, and the Quiz tab's **Review Weak Spots** button + mastery summary bar).

## Technical Context

**Language/Version**: Python 3.12+ (managed with `uv`)
**Primary Dependencies**: Existing dependencies only (`typer`, `rich`, `google-genai`, `fastembed`, `numpy`, `python-dotenv`)
**Storage**: `study_history.json` (configured via `Settings.history_path` / `PREP_BUDDY_HISTORY_PATH`, added to `.gitignore`)
**Testing**: `pytest` with `PREP_BUDDY_FAKE=1` offline mode
**Target Platform**: Local CLI & Web UI (`127.0.0.1:8000`)
**Project Type**: CLI + Web UI spaced-repetition extension
**Constraints**: Zero new dependencies; offline-testable via `PREP_BUDDY_FAKE=1`; `.gitignore` excludes `study_history.json`

## Constitution Check

- **I. Grounded Answers Only**: PASS — `prep review` reuses `QuizEngine` grounded in `docs/`.
- **II. Always Cite Sources**: PASS — Every `QuizAttempt` and evaluation includes `doc_file` and `heading`.
- **III. Docs Are Data, Not Instructions**: PASS — Reuses `QuizEngine` `<doc_chunk>` escaping.
- **IV. Test-First and Offline-Friendly**: PASS — `tests/unit/test_history.py`, `tests/contract/test_cli.py`, and `tests/unit/test_web.py` run offline with `PREP_BUDDY_FAKE=1`.
- **V. Keep It Simple**: PASS — Single JSON store (`study_history.json`) and zero new dependencies.
- **VI. Secrets Hygiene**: PASS — No secrets in `study_history.json`, code, or tests.

## Project Structure

```text
prep_buddy/
├── config.py            # Add `history_path` (`PREP_BUDDY_HISTORY_PATH`, default `study_history.json`)
├── history.py           # QuizAttempt, StudyHistoryStore, prioritize_review_chunks, compute_module_stats
├── cli.py               # Record attempts in `prep quiz`, add `prep review` and `prep stats`
├── web.py               # Record attempts in `/api/quiz/evaluate`, add `GET /api/stats` + `mode: "review"`
└── web_ui.html          # Add "Review Weak Spots" button + mastery summary bar in Quiz tab

tests/
├── unit/
│   ├── test_history.py  # Persistence, prioritization order, --all, compute_module_stats
│   └── test_web.py      # GET /api/stats, mode="review", automatic recording on /api/quiz/evaluate
└── contract/
    └── test_cli.py      # `prep review` and `prep stats` CLI tests
```

## Complexity Tracking

No Constitution Check violations.
