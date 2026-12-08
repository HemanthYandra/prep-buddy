---

description: "Task list for Multi-Turn Conversational Q&A implementation"
---

# Tasks: Multi-Turn Conversational Q&A (`005-multi-turn-chat`)

**Input**: Design documents from `/specs/005-multi-turn-chat/`
**Prerequisites**: `plan.md`, `spec.md`, `research.md`, `data-model.md`, `contracts/chat-api.md`

**Tests**: Included per Constitution Principle IV ("Test-First and Offline-Friendly") — write `pytest` tests FIRST and verify they fail before implementation.

## Phase 1: Generator History Support & Shared Chat Engine (Priority: P1)

### Tests (Write FIRST, verify FAIL)

- [X] T001 [P] [US1] Write unit tests for `build_retrieval_query()`, `ChatEngine.reply()` (multi-turn follow-up resolution, topic filtering, `not_found`, error preservation), and `ChatSession` (`/clear`, `/topic`) in `tests/unit/test_chat.py`

### Implementation

- [X] T002 [US1] Add optional `history` parameter to `AnswerGenerator.generate()` in `prep_buddy/generator.py`
- [X] T003 [US1] Implement `ChatTurn`, `ChatResponse`, `build_retrieval_query()`, `ChatEngine`, and `ChatSession` (`data-model.md`) in `prep_buddy/chat.py`

---

## Phase 2: CLI Chat REPL (`prep chat`) (Priority: P2)

### Tests (Write FIRST, verify FAIL)

- [X] T004 [P] [US2] Add CLI contract tests for `prep chat` (initial turn, `/topic`, `/clear`, `quit`/`exit`, missing index) in `tests/contract/test_cli.py`

### Implementation

- [X] T005 [US2] Wire `chat_cmd` (`--topic`) into `prep_buddy/cli.py` using `ChatSession`, Rich output, and `/clear`, `/topic`, `quit`/`exit` handling

---

## Phase 3: Web API (`POST /api/chat`) & Multi-Turn Ask UI (Priority: P3)

### Tests (Write FIRST, verify FAIL)

- [X] T006 [P] [US3] Add API and UI tests for `POST /api/chat` (multi-turn history, topic filter, `POST /api/ask` backward compatibility, and "Clear Thread" UI button) in `tests/unit/test_web.py`

### Implementation

- [X] T007 [US3] Add `WebService.chat()` and `POST /api/chat` route in `prep_buddy/web.py` (keeping `POST /api/ask` intact)
- [X] T008 [US3] Upgrade the **Ask** tab in `prep_buddy/web_ui.html` to a multi-turn thread with a **Clear Thread** button

---

## Phase 4: Polish & Verification

- [X] T009 Run full offline test suite (`PREP_BUDDY_FAKE=1 uv run pytest -q`) and confirm 100% pass
- [X] T010 Update `README.md` with `prep chat` usage
