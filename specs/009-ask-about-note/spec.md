# Feature Specification: "Ask About This Note" Quick-Action in Vault Browser

**Feature Branch**: `009-ask-about-note`

**Created**: 2026-12-09

**Status**: Implemented (consolidated with `010-section-jump-pills`)

**Input**: User description: "Add an 'Ask about this note' quick-action button in the Vault Browser note reader (`prep_buddy/web_ui.html`) that appears when a note is selected (hidden/disabled when no note is selected), switches to the Chat tab on click, opens/focuses a new isolated chat thread, pre-populates the composer with a context-ready prompt referencing the selected note's title/topic without auto-sending, and focuses the input box, plus offline tests in `tests/unit/test_web.py`."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - "Ask About This Note" Button in Vault Browser Header (Priority: P1)

A software engineer reading a DSA note in the **Vault Browser** (e.g., `Length of the Longest Palindromic Substring`) wants to ask follow-up questions or get a guided walkthrough of that specific note. A clean, compact **"Ask about this note"** button appears in the note reader's top header bar whenever a note is open, and is hidden or disabled when no note is selected.

**Why this priority**: Bridges passive note reading in the Vault Browser with active Q&A in Chat without forcing the user to manually switch tabs, create a chat, and type the note title.

**Independent Test**: Can be tested independently by inspecting `prep_buddy/web_ui.html` for the `#ask-about-note-btn` control in the Vault Browser reader header (hidden/disabled before note selection, rendered/enabled when a note loads) and verifying its styling in both dark and light themes.

**Acceptance Scenarios**:

1. **Given** the Vault Browser is open with no note selected, **When** the user views the right-hand note reader pane, **Then** the **"Ask about this note"** button is hidden or disabled.
2. **Given** the user clicks a note in the Vault Browser folder tree and its content loads in `#vault-detail`, **When** the header bar renders, **Then** a compact **"Ask about this note"** button appears in the note reader's top header bar, styled cleanly in both `dark` and `light` themes.

---

### User Story 2 - Seamless Transition to New Anchored Chat (Priority: P1)

Clicking **"Ask about this note"** switches the active workspace tab from **Vault Browser** to **Chat**, opens a new chat thread (or reuses an empty active new chat), pre-populates the chat composer with a context-ready prompt referencing the selected note's title (e.g., `"Explain the key intuition, optimal approach, and complexity for <Note Title>"`), sets the thread's topic/title context if applicable, and focuses the input box so the user can immediately press Enter or customize their question—without firing an automatic `POST /api/chat` request prematurely.

**Why this priority**: Giving the user control to edit or immediately send the pre-filled prompt avoids unwanted API calls while eliminating friction.

**Independent Test**: Can be tested independently by checking the click handler in `prep_buddy/web_ui.html` and verifying it creates/focuses a fresh chat thread, switches to the Chat tab, populates the composer input with the selected note's title, focuses the composer, and does not auto-submit.

**Acceptance Scenarios**:

1. **Given** a note is open in the Vault Browser, **When** the user clicks **"Ask about this note"**, **Then** the UI switches to the **Chat** tab, creates/selects a fresh chat thread, pre-fills the chat composer with a prompt referencing the note title, and focuses the composer input.
2. **Given** the composer is pre-filled after clicking **"Ask about this note"**, **When** no further action is taken, **Then** no `POST /api/chat` request is sent until the user presses Enter or clicks Send.

---

### Edge Cases

- Clicking **"Ask about this note"** when an existing non-empty chat thread is active must not overwrite that thread's history; it opens a new thread instead.
- Note titles with `.md` extensions should be cleaned (`.md` stripped) in the pre-populated prompt.
- Switching between dark and light themes keeps the **"Ask about this note"** button crisp and legible.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: `prep_buddy/web_ui.html` MUST render an **"Ask about this note"** button (`#ask-about-note-btn`) in the Vault Browser note reader's top header bar when a note is selected, and hide or disable it when no note is selected.
- **FR-002**: Clicking **"Ask about this note"** MUST create and activate a brand-new chat thread with `source_file` attached to that thread's state, switch to the `ask` (**Chat**) tab, display a dismissible **`Scoped to: <Clean Note Title> ×`** pill plus 3 quick-prompt chips (`Summarize intuition`, `Walk through dry run`, `Quiz me on edge cases`) above the composer, and focus the empty `#ask-question` composer without auto-sending.
- **FR-003**: `POST /api/ask` and `POST /api/chat` (and `hybrid_search` / `filter_store_by_source_file` in `prep_buddy/retriever.py`) MUST accept an optional `source_file` (relative note path) parameter to restrict retrieval to that exact Markdown file when provided, while keeping default behavior (`source_file` omitted/null) completely unchanged.
- **FR-004**: Clicking `×` on the **`Scoped to:`** pill MUST clear `source_file` on that chat thread so subsequent questions search the full vault.
- **FR-005**: `tests/unit/test_web.py` and `tests/unit/test_retriever.py` MUST include offline tests under `PREP_BUDDY_FAKE=1` verifying `source_file` filtering on `/api/ask`, `/api/chat`, and `hybrid_search`, as well as `#ask-about-note-btn`, `#chat-scope-bar`, quick-prompt chips, and milestone section jump pills in `prep_buddy/web_ui.html`.
- **FR-006 (Section Jump Pills & Reader Layout)**: `#vault-detail` MUST render a compact `#vault-jump-pills` bar beneath `.vault-reader-bar` scanning `<h2>` milestone headings (`Pattern Recognition`, `Brute Force`, `Better`, `Optimal`, `Edge Cases`, capped at 5 pills; hidden when `< 2` exist). Clicking a pill MUST scroll only `#vault-detail` via `detail.scrollTo({ top: targetTop, behavior: "smooth" })` (never `scrollIntoView()`), toggle `.active`, and preserve balanced full-width Vault reader proportions.

### Key Entities

- **Active Vault Note Context**: `selectedVaultNote` (`{ doc_file, rel_path, title }`) tracking the currently loaded note in `#vault-detail` so `#ask-about-note-btn` knows which note title/topic to pre-populate.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: `PREP_BUDDY_FAKE=1 uv run pytest -q` passes 100% with new assertions in `tests/unit/test_web.py` covering `#ask-about-note-btn` and its Chat transition.
- **SC-002**: In the Vault Browser, `#ask-about-note-btn` is hidden/disabled when no note is selected, appears in the note reader header once a note loads, and opens a focused, pre-populated new chat thread on click without auto-sending.
