---

description: "Task list for Prep Buddy DSA Q&A CLI implementation"
---

# Tasks: Prep Buddy DSA Q&A CLI

**Input**: Design documents from `/specs/001-dsa-qa-cli/`
**Prerequisites**: `plan.md`, `spec.md`, `research.md`, `data-model.md`, `contracts/cli-schema.md`, `quickstart.md`

**Tests**: Included per Constitution Principle IV ("Test-First and Offline-Friendly") — write `pytest` tests FIRST and verify they fail before implementing each module, running offline via `PREP_BUDDY_FAKE=1`.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., `US1`, `US2`, `US3`)
- Exact file paths are included in every task description.

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Configure CLI entry point, package structure, and ignore rules for generated index/cache artifacts.

- [X] T001 Update `pyproject.toml` to register the `prep = "prep_buddy.cli:app"` script entry point and confirm `uv sync` installs `prep`
- [X] T002 [P] Ensure `.gitignore` ignores generated `index.json` and `embed_cache.json` artifacts
- [X] T003 [P] Create package entry and Typer app skeleton in `prep_buddy/__init__.py` and `prep_buddy/cli.py`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Configuration loading and embedding adapter shared by indexing, querying, and evaluation.

**⚠️ CRITICAL**: No user story work can begin until this phase is complete.

- [X] T004 [P] Write unit tests for `.env` settings loading, defaults, and `PREP_BUDDY_FAKE` handling in `tests/unit/test_config.py`
- [X] T005 [P] Write unit tests for `gemini-embedding-1.0` adapter, `PREP_BUDDY_FAKE=1` deterministic normalized vectors, and `embed_cache.json` hash caching in `tests/unit/test_embeddings.py`
- [X] T006 Implement `Settings` loader using `python-dotenv` in `prep_buddy/config.py`
- [X] T007 Implement embedding adapter (`google-genai` `gemini-embedding-1.0`, `PREP_BUDDY_FAKE=1` deterministic vectors, and `EmbedCache` persistence in `embed_cache.json` per `data-model.md`) in `prep_buddy/embeddings.py` (depends on T006)

**Checkpoint**: Foundation ready — `config.py` and `embeddings.py` pass offline unit tests.

---

## Phase 3: User Story 1 - Index Study Notes (`prep index`) (Priority: P1) 🎯 MVP

**Goal**: Parse `docs/` Markdown files, skip `DEPRECATED` files, strip HTML comments, split by headings, cache embeddings, and persist `index.json`.

**Independent Test**: Run `PREP_BUDDY_FAKE=1 uv run prep index` on a corpus with active and `DEPRECATED` docs and verify `index.json` and `embed_cache.json` contents and CLI summary output.

### Tests for User Story 1

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T008 [P] [US1] Write unit tests for heading splitting (`#`, `##`, `###`), HTML comment stripping, `DEPRECATED` file skipping, and `DocChunk` hashing in `tests/unit/test_chunker.py`
- [X] T009 [P] [US1] Write unit tests for `IndexStore` save/load (`index.json`) in `tests/unit/test_search.py`
- [X] T010 [P] [US1] Write contract test for `prep index` CLI command in `tests/contract/test_cli.py`

### Implementation for User Story 1

- [X] T011 [P] [US1] Implement Markdown chunker (`DocChunk.doc_file`, `DocChunk.heading`, `DocChunk.text`, `DocChunk.content_hash` per `data-model.md`) with `DEPRECATED` filtering and HTML comment stripping in `prep_buddy/chunker.py`
- [X] T012 [US1] Implement `IndexStore` persistence (`IndexStore.embed_model`, `IndexStore.chunks`, `IndexStore.vectors` per `data-model.md`) in `prep_buddy/search.py`
- [X] T013 [US1] Wire `prep index` subcommand in `prep_buddy/cli.py` to chunk `docs/`, embed with cache, write `index.json`, and print Rich summary (depends on T007, T011, T012)

**Checkpoint**: User Story 1 (`prep index`) is functional and independently testable.

---

## Phase 4: User Story 2 - Ask Grounded Questions (`prep ask "<question>"`) (Priority: P1)

**Goal**: Embed the question, retrieve top-k chunks via `numpy` cosine similarity, gate below-threshold queries to `not_found`, generate grounded JSON answers with `gemini-3.5-flash-lite` (or `PREP_BUDDY_FAKE=1`), and surface API/config errors explicitly.

**Independent Test**: Run `PREP_BUDDY_FAKE=1 uv run prep ask` for an in-docs question (`status: "answered"` with citations), an out-of-docs question (`status: "not_found"`), a doc with prompt-injection comments, and a simulated API error (`status: "error"` with `error` details).

### Tests for User Story 2

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T014 [P] [US2] Add unit tests for `numpy` cosine similarity top-k search and threshold filtering in `tests/unit/test_search.py`
- [X] T015 [P] [US2] Write unit tests for `gemini-3.5-flash-lite` structured JSON generation, `PREP_BUDDY_FAKE=1` mode, prompt-injection resilience, `not_found` gating, and API/quota `error` surfacing in `tests/unit/test_generator.py`
- [X] T016 [P] [US2] Add contract tests for `prep ask` JSON schema (`answered`, `not_found`, `error`, missing index, empty question) in `tests/contract/test_cli.py`

### Implementation for User Story 2

- [X] T017 [US2] Implement `numpy` cosine similarity search, top-k selection, and threshold filtering in `prep_buddy/search.py`
- [X] T018 [US2] Implement `AskResponse` (`AskResponse.status`, `AskResponse.answer`, `AskResponse.citations`, `AskResponse.error` and `Citation.doc_file`, `Citation.heading` per `data-model.md`) using `google-genai` `gemini-3.5-flash-lite` + `PREP_BUDDY_FAKE=1` in `prep_buddy/generator.py`
- [X] T019 [US2] Wire `prep ask "<question>"` subcommand in `prep_buddy/cli.py` matching `contracts/cli-schema.md` (depends on T017, T018)

**Checkpoint**: User Stories 1 AND 2 (`prep index` and `prep ask`) work end-to-end.

---

## Phase 5: User Story 3 - Run Golden Evaluation (`prep eval [--debug]`) (Priority: P2)

**Goal**: Evaluate all cases in `evals/golden.jsonl` against the QA pipeline, print pass rate summary, and show exact failure reasons when `--debug` is passed.

**Independent Test**: Run `PREP_BUDDY_FAKE=1 uv run prep eval --debug` against `evals/golden.jsonl` and verify pass rate output and per-case failure diagnostics.

### Tests for User Story 3

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T020 [P] [US3] Write unit tests for `GoldenCase` loading, `expect`/`cite`/`include_all`/`include_any`/`exclude` assertions, and failure reason formatting in `tests/unit/test_evaluator.py`
- [X] T021 [P] [US3] Add contract tests for `prep eval` and `prep eval --debug` CLI output in `tests/contract/test_cli.py`

### Implementation for User Story 3

- [X] T022 [US3] Implement golden evaluation runner (`GoldenCase.id`, `GoldenCase.kind`, `GoldenCase.question`, `GoldenCase.expect`, `GoldenCase.cite`, `GoldenCase.include_all`, `GoldenCase.include_any`, `GoldenCase.exclude` per `data-model.md`) in `prep_buddy/evaluator.py`
- [X] T023 [US3] Wire `prep eval [--debug]` subcommand with Rich pass-rate summary and `--debug` diagnostics in `prep_buddy/cli.py` (depends on T019, T022)

**Checkpoint**: All three user stories (`prep index`, `prep ask`, `prep eval`) are independently functional.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Full test suite verification, quickstart validation, and constitution compliance check.

- [X] T024 Run full offline test suite (`PREP_BUDDY_FAKE=1 uv run pytest`) and fix any regressions
- [X] T025 Execute `specs/001-dsa-qa-cli/quickstart.md` validation commands end-to-end (`prep index`, `prep ask`, `prep eval --debug`)
- [X] T026 Verify no secrets or `.env` values appear in source code, tests, logs, or git status

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: Starts immediately — blocks Foundational.
- **Foundational (Phase 2)**: Depends on Setup — BLOCKS all user stories.
- **User Story 1 (Phase 3 - P1)**: Depends on Foundational.
- **User Story 2 (Phase 4 - P1)**: Depends on Foundational and `search.py` index loading from US1.
- **User Story 3 (Phase 5 - P2)**: Depends on US1 (`prep index`) and US2 (`prep ask` pipeline).
- **Polish (Phase 6)**: Depends on all user stories being complete.

### Parallel Opportunities

- `T002` and `T003` can run in parallel after `T001`.
- `T004` and `T005` (foundational unit tests) can run in parallel.
- Within each user story, all test tasks (`T008`–`T010`, `T014`–`T016`, `T020`–`T021`) can run in parallel before implementation.
- `T011` (`chunker.py`) and `T012` (`search.py` persistence) can run in parallel.

---

## Implementation Strategy

### MVP First (User Stories 1 & 2)

1. Complete Phase 1 (Setup) + Phase 2 (Foundational).
2. Complete Phase 3 (US1: `prep index`) and validate `index.json` creation.
3. Complete Phase 4 (US2: `prep ask`) and validate grounded JSON answers, citations, `not_found`, and error handling.
4. Complete Phase 5 (US3: `prep eval [--debug]`) and Phase 6 (Polish & validation).
