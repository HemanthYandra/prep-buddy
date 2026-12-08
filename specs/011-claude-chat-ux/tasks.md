# Tasks: Claude-Style Chat Workspace UX

**Input**: Design documents from `/specs/011-claude-chat-ux/`
**Prerequisites**: `spec.md`, `plan.md`

## Phase 1: Tests First (TDD)

- [ ] T001 Add `test_web_claude_chat_ux` in `tests/unit/test_web.py` asserting time-aware greeting (`getTimeGreeting`), `is-empty`, `<textarea id="ask-question"`, `autoResizeComposer`, `#slash-menu` (`/quiz`, `/dryrun`, `/intuition`, `/scope`), `#scope-picker-btn` / `#scope-picker`, `#chat-search`, `Pinned` + `•••` menu, and message hover actions (`Copy`, `Regenerate`, `Edit`).
- [ ] T002 Run `PREP_BUDDY_FAKE=1 uv run pytest tests/unit/test_web.py -q` to verify the new test fails before implementation.

## Phase 2: Empty-State Greeting & Two-Row Composer (`prep_buddy/web_ui.html`)

- [ ] T003 Add CSS for `#tab-ask.is-empty` centered layout, `.composer-card`, `.composer-toolbar`, `.slash-menu`, `.scope-picker`, `#chat-search`, `.chat-menu-pop`, and `.msg-actions` compatible with both dark and light themes.
- [ ] T004 Update `#tab-ask` HTML with dynamic greeting (`#chat-greeting`), two-row `.composer-card` (`<textarea id="ask-question">` + `.composer-toolbar` with `+` `#scope-picker-btn`, `#chat-scope-bar`, `#ask-btn`), `#slash-menu`, and `#scope-picker`.
- [ ] T005 Implement `getTimeGreeting()`, `autoResizeComposer()`, `Enter` vs `Shift+Enter` handling, and `#tab-ask.is-empty` toggling in `renderActiveThread()`.

## Phase 3: Slash Commands, `+` Note Picker, Sidebar Search/Pinning & Hover Actions

- [ ] T006 Implement `#slash-menu` (`/quiz`, `/dryrun`, `/intuition`, `/scope`) with keyboard navigation (`ArrowUp`/`ArrowDown`/`Enter`/`Escape`) and `#scope-picker` searchable note-scoping popover.
- [ ] T007 Add `#chat-search` filtering, `pinned` sorting (`Pinned` group), and `•••` context menu (Pin/Unpin, Rename, Delete) in `renderChatsList()`.
- [ ] T008 Add `.msg-actions` hover toolbar (`Copy`, `Regenerate`, `Edit`) on chat message cards.

## Phase 4: Verification

- [ ] T009 Run `PREP_BUDDY_FAKE=1 uv run pytest -q` and confirm 100% pass rate with zero skipped or failing tests.
