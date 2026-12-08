# Feature Specification: Claude-Style Chat Workspace UX

**Feature Branch**: `011-claude-chat-ux`

**Created**: 2026-12-09

**Status**: Draft

**Input**: User description: "Upgrade the Chat workspace in `prep_buddy/web_ui.html` to match Claude's clean, modern chat UX: centered empty-state time-aware greeting above a rounded two-row composer card (auto-expanding multi-line textarea with Enter=send / Shift+Enter=newline, compact toolbar row with `+` note-scope picker, `Scoped to: <Note> ×` pill, quick-study chips when scoped, and Send button) that docks to the bottom once a message is sent; inline `/` slash command popover (`/quiz`, `/dryrun`, `/intuition`, `/scope`); searchable `+` note-scope picker; sidebar chat search, pinned chats, and `•••` action menu (Pin/Unpin, Rename, Delete) persisted in `localStorage`; message hover toolbar (Copy, Regenerate, Edit prompt); plus offline tests in `tests/unit/test_web.py`."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Centered Empty-State Greeting & Two-Row Composer Card (Priority: P1)

When opening a fresh empty chat thread, the user sees a calm, centered greeting tailored to the local time of day (e.g., `"Good morning, Hemanth"`, `"Good afternoon, Hemanth"`, `"Good evening, Hemanth"`, `"Up late, Hemanth?"`) positioned above a rounded two-row composer card. The top row is an auto-expanding multi-line `<textarea>` (`Enter` sends, `Shift+Enter` inserts a newline); the bottom toolbar row holds a `+` note-scope picker button, the active `Scoped to: <Note Title> ×` pill (and quick-study chips when scoped), and the Send button. As soon as the first message is sent, the composer docks cleanly to the bottom of the chat pane.

**Why this priority**: Matches Claude's uncluttered entry experience while making multi-line DSA questions and note scoping natural.

**Independent Test**: Can be tested independently by inspecting `#tab-ask` in `prep_buddy/web_ui.html` for empty-state centering (`is-empty` class), time-aware greeting helper `getTimeGreeting()`, `<textarea id="ask-question">`, two-row `.composer-card` / `.composer-toolbar`, and bottom docking once `t.history.length > 0`.

**Acceptance Scenarios**:

1. **Given** an active chat thread with `history.length === 0`, **When** `#tab-ask` renders, **Then** the time-aware greeting and two-row composer card appear centered in the viewport.
2. **Given** the user types in the composer `<textarea>` and presses `Shift+Enter`, **When** the key event fires, **Then** a newline is inserted and the textarea auto-expands without submitting; pressing `Enter` without `Shift` sends the message.
3. **Given** the first user message is sent, **When** `history.length > 0`, **Then** the empty-state hero hides and the composer docks smoothly to the bottom of `#tab-ask`.

---

### User Story 2 - Inline `/` Slash Commands & `+` Note-Scope Picker (Priority: P1)

Typing `/` at the start of the composer opens a keyboard-navigable popover menu (`#slash-menu`) offering `/quiz` (interactive edge-case quiz), `/dryrun` (step-by-step dry run), `/intuition` (core intuition & pattern), and `/scope` (open the searchable note-scope picker). Clicking `+` inside the composer toolbar opens a searchable note-scope popover (`#scope-picker`) listing indexed vault notes so the user can scope or unscope the active chat without leaving the Chat tab.

**Why this priority**: Gives keyboard-first speed for the most common study actions without leaving the composer.

**Independent Test**: Can be tested independently by verifying `#slash-menu` and `#scope-picker` markup, arrow-key/Enter/Escape navigation handlers, and note-scoping wiring in `prep_buddy/web_ui.html`.

**Acceptance Scenarios**:

1. **Given** the composer starts with `/`, **When** the user navigates with `ArrowUp`/`ArrowDown` and presses `Enter` (or clicks an item), **Then** `/quiz`, `/dryrun`, or `/intuition` populates/triggers the corresponding study prompt, and `/scope` opens `#scope-picker`.
2. **Given** `#scope-picker` is open, **When** the user filters notes and selects one, **Then** `t.source_file` and `t.source_title` are attached to the active thread, the `Scoped to: <Note Title> ×` pill appears, and the picker closes cleanly.

---

### User Story 3 - Sidebar Chat Search, Pinning & `•••` Context Menu (Priority: P2)

The left sidebar includes a compact filter input (`#chat-search`) to search saved chat threads by title or message content. Saved threads can be pinned to the top under a **Pinned** section, and each thread row replaces the bare `×` button with a `•••` context menu offering **Pin / Unpin**, **Rename**, and **Delete**, all persisted in `localStorage`.

**Why this priority**: Keeps long-running DSA study sessions organized across dozens of saved chats.

**Independent Test**: Can be tested independently by checking `#chat-search`, `pinned` thread sorting/rendering, and `.chat-menu-btn` (`•••`) actions in `prep_buddy/web_ui.html`.

**Acceptance Scenarios**:

1. **Given** saved threads in `localStorage`, **When** the user types into `#chat-search`, **Then** only threads whose title or message content matches are shown.
2. **Given** the `•••` menu on a chat item, **When** the user clicks **Pin** (or **Unpin**), **Then** the thread moves to the **Pinned** group at the top and persists in `localStorage`.

---

### User Story 4 - Message Hover Toolbar (Priority: P2)

Hovering over chat messages reveals a subtle action toolbar: **Copy** on assistant (and user) messages, **Regenerate** on assistant messages (re-runs the preceding user prompt), and **Edit** on user messages (loads the prompt back into the composer and trims/branches from that turn).

**Why this priority**: Enables effortless iteration on prompts and copying code/explanations without retyping.

**Independent Test**: Can be tested independently by inspecting `.msg-actions` (`Copy`, `Regenerate`, `Edit`) and their handlers in `prep_buddy/web_ui.html`.

**Acceptance Scenarios**:

1. **Given** a rendered user or assistant message card, **When** the user clicks **Copy**, **Then** the message content is copied to clipboard with brief visual confirmation.
2. **Given** an assistant message, **When** the user clicks **Regenerate**, **Then** the preceding user prompt is re-sent cleanly; **When** the user clicks **Edit** on a user message, **Then** its text loads into `#ask-question` for editing.

---

### Edge Cases

- Slash menu must close on `Escape`, blur, or when the composer text no longer begins with `/`.
- Clicking outside `#scope-picker` or `.chat-menu-pop` must dismiss open popovers cleanly.
- All new UI elements and popovers must remain crisp and legible in both `dark` and `light` themes.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: `prep_buddy/web_ui.html` MUST display a centered time-aware greeting (`getTimeGreeting()`) and two-row composer card when `t.history.length === 0`, docking the composer to the bottom once `t.history.length > 0`.
- **FR-002**: `#ask-question` MUST be an auto-expanding `<textarea>` where `Enter` sends and `Shift+Enter` inserts a newline, paired with a composer toolbar row containing `+` (`#scope-picker-btn`), `#chat-scope-bar`, and `#ask-btn`.
- **FR-003**: Typing `/` at the start of `#ask-question` MUST open `#slash-menu` with `/quiz`, `/dryrun`, `/intuition`, and `/scope`, supporting `ArrowUp`/`ArrowDown`/`Enter`/`Escape`.
- **FR-004**: Clicking `#scope-picker-btn` (`+`) or choosing `/scope` MUST open `#scope-picker` with live note search (loading `/api/vault/tree` if not yet loaded) to scope/unscope the active thread.
- **FR-005**: The sidebar MUST include `#chat-search` filtering threads by title or message content, **Pinned** section sorting (`t.pinned`), and a `•••` context menu with Pin/Unpin, Rename, and Delete persisted in `localStorage`.
- **FR-006**: Message cards MUST include a subtle hover toolbar (`.msg-actions`) with **Copy**, **Regenerate** (assistant), and **Edit** (user).
- **FR-007**: `tests/unit/test_web.py` MUST include offline tests under `PREP_BUDDY_FAKE=1` verifying these Claude Chat UX elements and behaviors.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: `PREP_BUDDY_FAKE=1 uv run pytest -q` passes 100% with new assertions in `tests/unit/test_web.py`.
- **SC-002**: Empty chats center the greeting and two-row composer, active chats dock the composer to the bottom, `/` slash commands and `+` note scoping work inline, and sidebar search/pin/`•••` menu + message hover actions work cleanly in both dark and light themes.
