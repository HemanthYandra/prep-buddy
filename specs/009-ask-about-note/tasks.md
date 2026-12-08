# Tasks: "Ask About This Note" Quick-Action

**Input**: Design documents from `/specs/009-ask-about-note/`
**Prerequisites**: `spec.md`, `plan.md`

## Phase 1: Tests First (TDD)

- [ ] T001 Add `test_web_ask_about_note_action` in `tests/unit/test_web.py` asserting `"Ask about this note"`, `ask-about-note-btn`, `askAboutVaultNote`, `switchTab("ask")`, and composer pre-fill + `.focus()` in `prep_buddy/web_ui.html`.
- [ ] T002 Run `PREP_BUDDY_FAKE=1 uv run pytest tests/unit/test_web.py -q` to verify the new test fails before implementation.

## Phase 2: Implementation (`prep_buddy/web_ui.html`)

- [ ] T003 Add `.vault-reader-bar` and `.ask-note-btn` CSS styles compatible with both dark and light themes in `prep_buddy/web_ui.html`.
- [ ] T004 Add `askAboutVaultNote(note)` helper in `prep_buddy/web_ui.html` that opens/reuses an empty chat thread, switches to the `ask` tab, pre-populates `#ask-input` with `"Explain the key intuition, optimal approach, and complexity for <Note Title>"`, and focuses `#ask-input` without auto-sending.
- [ ] T005 Render `#ask-about-note-btn` inside `.vault-reader-bar` in `#vault-detail` when a note loads (keeping it absent/hidden when no note is selected) and bind its click handler to `askAboutVaultNote(note)`.

## Phase 3: Verification

- [ ] T006 Run `PREP_BUDDY_FAKE=1 uv run pytest -q` and confirm 100% pass rate with zero skipped or failing tests.
