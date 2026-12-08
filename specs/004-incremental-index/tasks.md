---

description: "Task list for Incremental Vault Indexing implementation"
---

# Tasks: Incremental Vault Indexing (`004-incremental-index`)

**Input**: Design documents from `/specs/004-incremental-index/`
**Prerequisites**: `plan.md`, `spec.md`, `research.md`, `data-model.md`, `contracts/reindex-api.md`

**Tests**: Included per Constitution Principle IV ("Test-First and Offline-Friendly") — write `pytest` tests FIRST and verify they fail before implementation.

## Phase 1: Setup & IndexStore Metadata

- [X] T001 Extend `IndexStore` in `prep_buddy/search.py` with optional `file_meta: dict[str, dict[str, object]]` (`data-model.md`) with backward-compatible `load()`/`save()`

---

## Phase 2: User Story 1 - Incremental Indexing Core & CLI (`prep index --changed`) (Priority: P1)

**Goal**: Detect `added`, `modified`, `removed`, and `unchanged` Markdown files using `mtime` + SHA-256 `file_hash`, re-embed only changed/added files, prune removed/deprecated files, and expose `prep index --changed`.

### Tests (Write FIRST, verify FAIL)

- [X] T002 [P] [US1] Write unit tests for `index_vault()` (full index, `--changed` with added/modified/removed/unchanged files, zero-change no-op, newly `DEPRECATED` file pruning, missing/legacy `index.json` fallback, and preserving unchanged vectors without re-embedding) in `tests/unit/test_indexer.py`
- [X] T003 [P] [US1] Add CLI contract tests for `prep index --changed` diff summary output (`added`, `modified`, `removed`, `unchanged`, total chunks) in `tests/contract/test_cli.py`

### Implementation

- [X] T004 [US1] Implement `IndexDiffSummary` and `index_vault(settings, changed_only=False)` (`data-model.md`) in `prep_buddy/indexer.py`
- [X] T005 [US1] Update `index_cmd` in `prep_buddy/cli.py` to accept `--changed` and delegate to `index_vault(settings, changed_only=changed)`

---

## Phase 3: User Story 2 - Web UI Re-index (`POST /api/index/reindex` & Header Button) (Priority: P2)

**Goal**: Add `POST /api/index/reindex` (`changed_only: true` default) and a compact **Re-index** button next to `#health-pill` that updates the live chunk count and reloads the Vault Browser tree without restarting the server.

### Tests (Write FIRST, verify FAIL)

- [X] T006 [P] [US2] Add API tests for `POST /api/index/reindex` (`changed_only: true` default, `changed_only: false`, diff counts, live `/api/health` and `/api/vault/tree` updates, and UI Re-index button presence) in `tests/unit/test_web.py`

### Implementation

- [X] T007 [US2] Add `WebService.reindex()` and `POST /api/index/reindex` route in `prep_buddy/web.py`
- [X] T008 [US2] Add compact **Re-index** button next to `#health-pill` in `prep_buddy/web_ui.html` with loading state, live chunk count update, and Vault Browser tree reload

---

## Phase 4: Polish & Verification

- [X] T009 Run full offline test suite (`PREP_BUDDY_FAKE=1 uv run pytest -q`) and confirm 100% pass
- [X] T010 Update `README.md` with `prep index --changed` usage
