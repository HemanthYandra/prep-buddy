# Data Model: Quiz History & Weak-Topic Review

**Feature**: `006-spaced-repetition-review`
**Date**: 2026-12-08

## Entities

### 1. `QuizAttempt`
| Field | Type | Description |
|---|---|---|
| `doc_file` | `str` | Source filename in `docs/` |
| `rel_path` | `str` | Relative path inside `docs/` |
| `heading` | `str` | Section heading |
| `content_hash` | `str` | Chunk `content_hash` |
| `verdict` | `str` | `"Correct"`, `"Partially Correct"`, or `"Incorrect"` |
| `missed_points` | `list[str]` | Key points missed in this attempt |
| `timestamp` | `str` | ISO-8601 UTC timestamp |

### 2. `StudyHistoryStore` (`study_history.json`)
| Field | Type | Description |
|---|---|---|
| `attempts` | `list[QuizAttempt]` | Ordered list of recorded quiz attempts |

### 3. `ModuleStats`
| Field | Type | Description |
|---|---|---|
| `module` | `str` | Top-level vault folder name |
| `attempts` | `int` | Total attempts in this module |
| `correct` | `int` | Count of `Correct` attempts |
| `accuracy_pct` | `float` | `0.0`–`100.0` accuracy percentage |
| `mastered` | `int` | Distinct chunks whose latest verdict is `Correct` |
| `needs_review` | `int` | Distinct chunks whose latest verdict is `Incorrect` or `Partially Correct` |
