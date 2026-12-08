# Research & Technical Decisions: Quiz History & Weak-Topic Review

**Feature**: `006-spaced-repetition-review`
**Date**: 2026-12-08

## 1. Study History Persistence (`prep_buddy/history.py`)

- **Decision**: Persist quiz attempts to a local JSON file (`study_history.json` by default, configured via `Settings.history_path` / `PREP_BUDDY_HISTORY_PATH`, and added to `.gitignore`). Store `{"attempts": [...]}` where each `QuizAttempt` has `doc_file`, `rel_path`, `heading`, `content_hash`, `verdict`, `missed_points`, and ISO-8601 UTC `timestamp`.
- **Rationale**: Simple, zero-dependency, human-readable JSON store consistent with `index.json` and `embed_cache.json`.

## 2. Review Prioritization (`prioritize_review_chunks`)

- **Decision**: Compute each chunk's latest verdict from `StudyHistoryStore` (keyed by `content_hash`, or `(doc_file, heading)` fallback). Rank chunks into priority buckets:
  - Priority 0: `Incorrect`
  - Priority 1: `Partially Correct`
  - Priority 2: Unpracticed (no recorded attempt)
  - Priority 3: `Correct` (excluded unless `include_all=True`, or appended only when needed if `include_all=True`)
- **Rationale**: Ensures weak and unpracticed notes are always drilled first while `--all` allows full-corpus refresher runs.

## 3. Per-Module / Folder Statistics (`compute_module_stats`)

- **Decision**: Group attempts and chunks by top-level vault folder (`Path(rel_path).parts[0]` when nested, or `"(root)"` for top-level files). Compute `total_attempts`, `correct_attempts`, `accuracy_pct`, and per-folder `attempts`, `correct`, `accuracy_pct`, `mastered` (chunks whose latest verdict is `Correct`), and `needs_review` (chunks whose latest verdict is `Incorrect` or `Partially Correct`).
- **Rationale**: Directly maps to the 5-folder Obsidian vault (`01. Intermediate Module`, `02. Advanced Module`, `Mistakes`, `Patterns`, `Revision`).

## 4. Shared Recording Across CLI & Web UI

- **Decision**: Record every evaluated quiz attempt in `prep quiz`, `prep review` (`cli.py`), and `POST /api/quiz/evaluate` (`web.py`) via `StudyHistoryStore.record(...)`. Add `GET /api/stats` and `mode: "review"` on `POST /api/quiz/question`, plus the **Review Weak Spots** button and mastery summary bar in `prep_buddy/web_ui.html`.
