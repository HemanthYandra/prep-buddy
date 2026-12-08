# CLI & HTTP Contracts: Spaced-Repetition Review

**Feature**: `006-spaced-repetition-review`
**Date**: 2026-12-08

## CLI Commands

### `prep review [--topic <str>] [--questions <int>] [--all]`
Runs an interactive active-recall quiz prioritized by weak/unpracticed chunks (`Incorrect` -> `Partially Correct` -> unpracticed, deprioritizing `Correct` unless `--all` is passed) and records each evaluated attempt to `study_history.json`.

### `prep stats`
Displays total attempts, overall accuracy rate, and a Rich summary table of `Module`, `Attempts`, `Accuracy`, `Mastered`, and `Needs Review` per vault folder.

## HTTP Endpoints

- `GET /api/stats` -> `200 OK`:
  `{"total_attempts": int, "correct_attempts": int, "accuracy_pct": float, "mastered_total": int, "needs_review_total": int, "modules": [...]}`
- `POST /api/quiz/question` -> accepts `{"topic": str | None, "seed": int | None, "mode": "random" | "review", "include_all": bool}`.
- `POST /api/quiz/evaluate` -> grades answer and persists `QuizAttempt` to `study_history.json`.
