---

description: "Task list for Active-Recall Quiz (prep quiz) implementation"
---

# Tasks: Active-Recall Quiz (`prep quiz`)

**Input**: Design documents from `/specs/002-active-recall-quiz/`
**Prerequisites**: `plan.md`, `spec.md`, `research.md`, `data-model.md`, `contracts/cli-schema.md`

**Tests**: Included per Constitution Principle IV ("Test-First and Offline-Friendly") — write `pytest` tests FIRST and verify they fail before implementation.

## Phase 1: Setup & Reuse Check

- [X] T001 Verify `IndexStore.load()` in `prep_buddy/search.py` and `AnswerGenerator` helpers in `prep_buddy/generator.py` are importable for `prep_buddy/quiz.py`

---

## Phase 2: User Story 1 & 2 - Quiz Core (`prep_buddy/quiz.py`) (Priority: P1/P2)

**Goal**: Implement topic filtering, seeded chunk selection, grounded question generation, and strict answer evaluation with `PREP_BUDDY_FAKE=1` and live Gemini (`3.5-flash-lite` -> `2.5-flash` fallback) support.

### Tests (Write FIRST, verify FAIL)

- [X] T002 [P] [US1] Write unit tests for `QuizQuestion` and `QuizEvaluation` (`verdict`, `covered_points`, `missed_points`, `reference_answer`, `doc_file`, `heading` per `data-model.md`) in `PREP_BUDDY_FAKE=1` mode in `tests/unit/test_quiz.py`
- [X] T003 [P] [US2] Write unit tests for `--topic` filtering across `doc_file`, `rel_path`, and `heading` and deterministic `--seed` sampling in `tests/unit/test_quiz.py`
- [X] T004 [P] [US3] Write unit tests for live Gemini question generation/grading, 503/429/404 fallback to `gemini-3.5-flash`, `<doc_chunk>` escaping, and upstream error surfacing in `tests/unit/test_quiz.py`

### Implementation

- [X] T005 [US2] Implement `filter_chunks_by_topic()` and `select_quiz_chunks()` in `prep_buddy/quiz.py`
- [X] T006 [US1] Implement `QuizQuestion`, `QuizEvaluation` (`data-model.md`), and `QuizEngine` (`generate_question()`, `evaluate_answer()`) reusing `AnswerGenerator` retry/fallback/escaping/JSON-repair helpers in `prep_buddy/quiz.py`

---

## Phase 3: User Story 1, 2 & 3 - CLI Command (`prep quiz`) (Priority: P1/P2/P3)

**Goal**: Wire `prep quiz [--topic <str>] [--questions <int>] [--seed <int>]` into `prep_buddy/cli.py` with `typer.prompt`, `quit`/`exit` handling, Rich output, and graceful non-zero exit codes.

### Tests (Write FIRST, verify FAIL)

- [X] T007 [P] [US1] Add CLI contract tests for `prep quiz` (interactive answer + verdict/citation output, `quit`/`exit` early stop, `--topic`, `--questions`, `--seed`, missing `index.json`, `--questions < 1`, and zero-match `--topic`) in `tests/contract/test_cli.py`

### Implementation

- [X] T008 [US1] Wire `quiz_cmd` (`--topic`, `--questions`, `--seed`) in `prep_buddy/cli.py` using `IndexStore.load()`, `QuizEngine`, `typer.prompt`, and Rich output matching `contracts/cli-schema.md`

---

## Phase 4: Polish & Verification

- [X] T009 Run full offline test suite (`PREP_BUDDY_FAKE=1 uv run pytest -q`) and confirm 100% pass
- [X] T010 Run `specs/002-active-recall-quiz/quickstart.md` validation smoke check in `PREP_BUDDY_FAKE=1` mode
