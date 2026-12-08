# Implementation Plan: "Ask About This Note" Quick-Action

**Branch**: `009-ask-about-note` | **Date**: 2026-12-09 | **Spec**: [spec.md](file:///Users/hemanthyandra/Developer/Antigravity/prep-buddy/specs/009-ask-about-note/spec.md)

## Summary

Add an **"Ask about this note"** quick-action button (`#ask-about-note-btn`) in the Vault Browser note reader header bar (`prep_buddy/web_ui.html`) that appears only when a note is loaded, switches to the **Chat** tab on click, creates or reuses an empty chat thread, pre-fills `#ask-input` with `"Explain the key intuition, optimal approach, and complexity for <Note Title>"` without auto-sending, and focuses `#ask-input`, verified with offline tests in `tests/unit/test_web.py`.

## Technical Context

- **Language/Framework**: Vanilla HTML/CSS/JS in `prep_buddy/web_ui.html`; Python pytest unit/web tests in `tests/unit/test_web.py`.
- **Existing Primitives**: `getActiveThread()`, `newThreadObj()`, `saveThreads()`, `renderChatsList()`, `renderActiveThread()`, `syncTopicPills()`, `switchTab("ask")`, and `#ask-input` in `prep_buddy/web_ui.html`.
- **Constraints**: Never read/print/edit `.env`, never edit `evals/golden.jsonl`, keep `PREP_BUDDY_FAKE=1 uv run pytest -q` 100% passing.

## Architecture & Design

### 1. Vault Reader Header & Button (`prep_buddy/web_ui.html`)

- Track `let selectedVaultNote = null;` (`{ doc_file, rel_path, title }`) when a note is loaded in `renderVaultTree()`.
- Render a compact header bar `.vault-reader-bar` at the top of `#vault-detail` containing:
  - `<div class="cite">${esc(note.rel_path)}</div>`
  - `<button id="ask-about-note-btn" class="ask-note-btn" type="button">Ask about this note</button>`
- Before any note is selected (`#vault-detail` initial empty state), keep `#ask-about-note-btn` absent (or `hidden` / `disabled`) so it only becomes active when a note is loaded.
- Style `.vault-reader-bar` (`display: flex; align-items: center; justify-content: space-between; gap: 10px; margin-bottom: 10px; flex-wrap: wrap;`) and `.ask-note-btn` using existing theme tokens (`--accent`, `--surface-2`, `--border`, `--text`) so it looks crisp in both `dark` and `light` themes.

### 2. Chat Handoff Flow (`prep_buddy/web_ui.html`)

- Add helper `askAboutVaultNote(note)`:
  - Determine clean title: `const noteTitle = String(note.doc_file || "").replace(/\.md$/i, "").trim();`.
  - Check `getActiveThread()`: if the active thread already has messages (`messages.length > 0`), create a fresh thread via `newThreadObj()`, unshift it to `threads`, and set `activeThreadId = t.id`; otherwise reuse the empty active thread.
  - Set `t.title = noteTitle` (optional friendly thread title while keeping `saveThreads()`).
  - Update sidebar & chat UI: `saveThreads()`, `renderChatsList()`, `renderActiveThread()`, `syncTopicPills()`, `switchTab("ask")`.
  - Pre-fill `#ask-input` with `Explain the key intuition, optimal approach, and complexity for ${noteTitle}` and call `input.focus()` (and place cursor at end / auto-resize if textarea) without submitting `POST /api/chat`.
- Bind `#ask-about-note-btn` click handler directly when rendering `#vault-detail`.

### 3. Tests (`tests/unit/test_web.py`)

- Add `test_web_ask_about_note_action` verifying `GET /` HTML contains:
  - `"Ask about this note"`, `id="ask-about-note-btn"` (or `.ask-note-btn`), `askAboutVaultNote`, `switchTab("ask")`, and pre-fill text referencing the note title + `.focus()` without calling `sendMessage()`/`fetch("/api/chat")`.

## Project Structure

- `prep_buddy/web_ui.html` — `.vault-reader-bar` + `.ask-note-btn` styles, `#ask-about-note-btn` in `#vault-detail` header, `askAboutVaultNote()` handoff helper, `#chat-scope-bar` + quick-study chips, `#vault-jump-pills` + `buildVaultJumpPills()` milestone `<h2>` jump navigation (`detail.scrollTo`), and balanced full-width Vault reader layout.
- `prep_buddy/retriever.py`, `prep_buddy/chat.py`, `prep_buddy/web.py` — `source_file` note-scoped retrieval on `/api/ask` and `/api/chat`.
- `tests/unit/test_web.py`, `tests/unit/test_retriever.py` — Offline assertions for `#ask-about-note-btn`, `source_file` scoping, and `#vault-jump-pills`.
