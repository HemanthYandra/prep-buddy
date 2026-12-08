---

description: "Task list for Quiz History Persistence & Weak-Topic Review"
---

# Tasks: Quiz History Persistence & Weak-Topic Review (`006-spaced-repetition-review`)

**Input**: Design documents from `/specs/006-spaced-repetition-review/`
**Prerequisites**: `plan.md`, `spec.md`, `research.md`, `data-model.md`, `contracts/review-api.md`

**Tests**: Included per Constitution Principle IV ("Test-First and Offline-Friendly") — write `pytest` tests FIRST and verify they fail before implementation.

## Phase 1: Config & `.gitignore`

- [X] T001 Add `study_history.json` to `.gitignore` and add `history_path` (`PREP_BUDDY_HISTORY_PATH`, default `study_history.json`) to `Settings` / `load_settings()` in `prep_buddy/config.py`

---

## Phase 2: Study History Store, Prioritization & Stats (`prep_buddy/history.py`) (Priority: P1/P2)

### Tests (Write FIRST, verify FAIL)

- [X] T002 [P] [US1] Write unit tests for `QuizAttempt`, `StudyHistoryStore` load/save/record, `prioritize_review_chunks()` (`Incorrect` -> `Partially Correct` -> unpracticed -> `Correct` with `--all`), and `compute_module_stats()` in `tests/unit/test_history.py`

### Implementation

- [X] T003 [US1] Implement `QuizAttempt`, `StudyHistoryStore`, `prioritize_review_chunks()`, and `compute_module_stats()` (`data-model.md`) in `prep_buddy/history.py`

---

## Phase 3: CLI Commands (`prep quiz` recording, `prep review`, `prep stats`) (Priority: P1/P2)

### Tests (Write FIRST, verify FAIL)

- [X] T004 [P] [US1] Add CLI contract tests for `prep review` (prioritizing weak chunks, `--all`, recording attempts) and `prep stats` (Rich table output) in `tests/contract/test_cli.py`

### Implementation

- [X] T005 [US1] Update `quiz_cmd` in `prep_buddy/cli.py` to record evaluated attempts into `StudyHistoryStore`
- [X] T006 [US1] Wire `review_cmd` (`--topic`, `--questions`, `--all`) and `stats_cmd` into `prep_buddy/cli.py`

---

## Phase 4: Web UI Integration (`GET /api/stats`, `mode: "review"`, Quiz Tab) (Priority: P3)

### Tests (Write FIRST, verify FAIL)

- [X] T007 [P] [US3] Add API and UI tests for `GET /api/stats`, `POST /api/quiz/question` with `mode: "review"`, automatic recording in `POST /api/quiz/evaluate`, and "Review Weak Spots" button in `tests/unit/test_web.py`

### Implementation

- [X] T008 [US3] Update `WebService` and `dispatch_request()` in `prep_buddy/web.py` to record attempts in `quiz_evaluate()`, support `mode="review"` in `quiz_question()`, and expose `GET /api/stats`
- [X] T009 [US3] Add **Review Weak Spots** button and live mastery summary bar to the Quiz tab in `prep_buddy/web_ui.html`

---

## Phase 5: Polish & Verification

- [X] T010 Run full offline test suite (`PREP_BUDDY_FAKE=1 uv run pytest -q`) and update `README.md` with `prep review` and `prep stats` usage
