---

description: "Task list for Local Web UI (prep web) implementation"
---

# Tasks: Local Web UI (`prep web`)

**Input**: Design documents from `/specs/003-local-web-ui/`
**Prerequisites**: `plan.md`, `spec.md`, `research.md`, `data-model.md`, `contracts/http-api.md`

**Tests**: Included per Constitution Principle IV ("Test-First and Offline-Friendly") — write `pytest` tests FIRST and verify they fail before implementation.

## Phase 1: Setup

- [X] T001 Verify `IndexStore`, `hybrid_search`, `AnswerGenerator`, and `QuizEngine` interfaces for reuse in `prep_buddy/web.py`

---

## Phase 2: Backend API & HTTP Server (`prep_buddy/web.py`) (Priority: P1/P2/P3)

**Goal**: Implement `WebService` and `ThreadingHTTPServer` serving `GET /`, `GET /api/health`, `POST /api/ask`, `POST /api/quiz/question`, `POST /api/quiz/evaluate`, `GET /api/vault`, and `GET /api/vault/note` with `PREP_BUDDY_FAKE=1` offline support.

### Tests (Write FIRST, verify FAIL)

- [X] T002 [P] [US1] Write unit/HTTP tests for `GET /`, `GET /api/health`, `POST /api/ask` (grounded answer + citations + chunk previews, topic filter, `not_found`, empty question, missing index, and API error surfacing) in `tests/unit/test_web.py`
- [X] T003 [P] [US2] Write unit/HTTP tests for `POST /api/quiz/question` and `POST /api/quiz/evaluate` (topic filter, seed, verdict, covered/missed points, reference answer, citation, 404 on unknown hash/empty topic) in `tests/unit/test_web.py`
- [X] T004 [P] [US3] Write unit/HTTP tests for `GET /api/vault` and `GET /api/vault/note` (nested folders, chunk inspection, 404 on unknown `rel_path`) in `tests/unit/test_web.py`

### Implementation

- [X] T005 [US1] Implement `WebService` (`ask`, `quiz_question`, `quiz_evaluate`, `vault_tree`, `vault_note` matching `data-model.md` and `contracts/http-api.md`) in `prep_buddy/web.py`
- [X] T006 [US1] Implement `ThreadingHTTPServer` request handler (`create_server`, `serve_forever` routing for `/`, `/api/health`, `/api/ask`, `/api/quiz/*`, `/api/vault*`) in `prep_buddy/web.py`

---

## Phase 3: Dark-Mode Frontend (`prep_buddy/web_ui.html`) & CLI (`prep web`) (Priority: P1/P2/P3)

**Goal**: Build the self-contained matte-black / warm-amber HTML/CSS/JS UI with Ask, Quiz, and Vault Browser tabs + syntax-highlighted code blocks, and wire `prep web [--host] [--port]` into `prep_buddy/cli.py`.

### Tests (Write FIRST, verify FAIL)

- [X] T007 [P] [US1] Add CLI contract test for `prep web` (`--help` and server invocation) in `tests/contract/test_cli.py`

### Implementation

- [X] T008 [P] [US1] Create self-contained matte-black & amber/orange UI (`Ask`, `Quiz`, `Vault Browser` tabs + safe Markdown/code syntax highlighting) in `prep_buddy/web_ui.html`
- [X] T009 [US1] Wire `web_cmd` (`--host 127.0.0.1`, `--port 8000`) into `prep_buddy/cli.py`

---

## Phase 4: Polish & Verification

- [X] T010 Run full offline test suite (`PREP_BUDDY_FAKE=1 uv run pytest -q`) and confirm 100% pass
- [X] T011 Update `README.md` with `prep web` usage instructions
