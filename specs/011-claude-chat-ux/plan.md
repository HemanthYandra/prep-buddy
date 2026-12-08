# Implementation Plan: Claude-Style Chat Workspace UX

**Branch**: `011-claude-chat-ux` | **Date**: 2026-12-09 | **Spec**: [spec.md](file:///Users/hemanthyandra/Developer/Antigravity/prep-buddy/specs/011-claude-chat-ux/spec.md)

## Summary

Upgrade the Chat workspace (`#tab-ask`) and sidebar chat list in `prep_buddy/web_ui.html` to deliver a Claude-inspired experience: a centered time-aware greeting + rounded two-row auto-expanding `<textarea>` composer card on empty chats that docks smoothly to the bottom once messages are sent; inline `/` slash commands (`/quiz`, `/dryrun`, `/intuition`, `/scope`) and a searchable `+` note-scope picker popover; sidebar chat search, `Pinned` section, and `•••` action menu (Pin/Unpin, Rename, Delete); and a subtle message hover toolbar (Copy, Regenerate, Edit) — verified with offline tests in `tests/unit/test_web.py`.

## Technical Context

- **Language/Framework**: Vanilla HTML/CSS/JS in `prep_buddy/web_ui.html`; Python pytest unit/web tests in `tests/unit/test_web.py`.
- **Existing Primitives**: `threads`, `activeThreadId`, `newThreadObj()`, `loadThreads()`, `saveThreads()`, `renderChatsList()`, `renderActiveThread()`, `renderScopeBar()`, `sendChatMessage()`, and `/api/vault/tree`.
- **Constraints**: Never read/print/edit `.env`, never edit `evals/golden.jsonl`, keep `PREP_BUDDY_FAKE=1 uv run pytest -q` 100% passing.

## Architecture & Design

### 1. Centered Empty-State Greeting & Two-Row Composer Card (`prep_buddy/web_ui.html`)

- Toggle `#tab-ask.is-empty` inside `renderActiveThread()` based on `t.history.length === 0`.
- When `#tab-ask.is-empty` is active, use flex centering (`justify-content: center`) so `#chat-hero` (displaying `getTimeGreeting()` — `"Good morning, Hemanth"`, `"Good afternoon, Hemanth"`, `"Good evening, Hemanth"`, or `"Up late, Hemanth?"`) and `.composer-wrap` sit centered in the chat canvas; when `t.history.length > 0`, `#tab-ask` switches to normal top-to-bottom flex flow with `.composer-wrap` docked cleanly at the bottom.
- Replace `<input id="ask-question">` with `<textarea id="ask-question" rows="1">` inside `.composer-card`:
  - Top row: auto-expanding `<textarea id="ask-question">` (`autoResizeComposer()`) where `Enter` (without `Shift`, when `#slash-menu` is closed) calls `sendChatMessage()` and `Shift+Enter` inserts a newline.
  - Bottom toolbar row (`.composer-toolbar`): left side holds `+` (`#scope-picker-btn`), `#chat-scope-bar` (active `Scoped to: <Note> ×` pill + quick-study chips when scoped); right side holds `#ask-btn` (Send).
- Keep `#slash-menu` and `#scope-picker` anchored cleanly above `.composer-card` (`position: relative` on `.composer-wrap`).

### 2. Inline `/` Slash Commands & `+` Note-Scope Picker (`prep_buddy/web_ui.html`)

- Define `SLASH_COMMANDS`:
  - `/quiz`: `"Quiz me on the edge cases and constraints of this problem. Ask me 2-3 short, specific questions based strictly on the notes WITHOUT revealing the answers yet, and wait for my response to grade me."`
  - `/dryrun`: `"Walk through a concrete example and dry run step by step."`
  - `/intuition`: `"Summarize the core intuition and mental model."`
  - `/scope`: opens `#scope-picker` (and clears `/scope` from `#ask-question`).
- Listen on `#ask-question` `input` and `keydown`:
  - When value starts with `/` (and no space/newline yet, or matching prefix), show `#slash-menu` filtered by prefix, highlight active row (`slashActiveIdx`), handle `ArrowUp`/`ArrowDown`/`Enter`/`Tab`/`Escape`.
- Clicking `#scope-picker-btn` (`+`) or choosing `/scope` opens `#scope-picker`:
  - Fetches `/api/vault/tree` lazily if `vaultNotes` is empty, renders a compact search box (`#scope-picker-search`) + scrollable list of notes (plus an `"All Vault Notes (Clear scope)"` option when scoped).
  - Selecting a note sets `t.source_file`, `t.source_title`, saves threads, calls `renderScopeBar()`, closes `#scope-picker`, and focuses `#ask-question`.

### 3. Sidebar Chat Search, Pinning & `•••` Menu (`prep_buddy/web_ui.html`)

- Add `pinned: false` to `newThreadObj(...)`.
- Add `<input id="chat-search" type="search" placeholder="Search chats..." />` above `#chats-list`.
- Update `renderChatsList()`:
  - Filter `threads` by `#chat-search` query matching `t.title` or any `t.history[].content`.
  - Split filtered threads into `Pinned` (`t.pinned === true`) and `Recent` (`!t.pinned`), rendering a subtle `Pinned` label when pinned threads exist.
  - Replace bare `✎` / `✕` buttons on `.chat-item` with a clean `•••` button (`.chat-menu-btn`) that opens a lightweight `.chat-menu-pop` popover with **Pin / Unpin**, **Rename**, and **Delete** actions (closed on outside click / `Escape`).

### 4. Message Hover Toolbar (`prep_buddy/web_ui.html`)

- On each rendered message card (`.msg-card`), add `.msg-actions` (revealed on hover/focus-within):
  - **Copy**: copies `turn.content` via `navigator.clipboard.writeText(...)` and briefly shows `"Copied"`.
  - **Regenerate** (assistant messages): pops the assistant reply (and preceding user turn if needed) and re-runs `sendChatMessage(prevUserText)` with the trimmed history.
  - **Edit** (user messages): loads `turn.content` into `#ask-question`, truncates `t.history` from that user turn onward, saves, re-renders, and focuses `#ask-question`.

### 5. Tests (`tests/unit/test_web.py`)

- Add `test_web_claude_chat_ux` verifying `GET /` HTML contains:
  - Time-aware greeting (`getTimeGreeting`), `is-empty`, `<textarea id="ask-question"`, `autoResizeComposer`, `Shift`, `.composer-card` / `.composer-toolbar`.
  - `#slash-menu`, `/quiz`, `/dryrun`, `/intuition`, `/scope`, `#scope-picker-btn`, `#scope-picker`.
  - `#chat-search`, `Pinned`, `chat-menu-btn`, `Pin`, `Rename`, `Delete`.
  - `.msg-actions`, `Copy`, `Regenerate`, `Edit`.

## Project Structure

- `prep_buddy/web_ui.html` — CSS + HTML + JS for Claude-style Chat UX.
- `tests/unit/test_web.py` — Offline assertions for `test_web_claude_chat_ux`.
