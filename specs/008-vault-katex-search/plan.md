# Implementation Plan: KaTeX Math Rendering & Vault Note Search

**Branch**: `008-vault-katex-search` | **Date**: 2026-12-08 | **Spec**: [spec.md](file:///Users/hemanthyandra/Developer/Antigravity/prep-buddy/specs/008-vault-katex-search/spec.md)

## Summary

Add KaTeX math rendering (`$$...$$` display math and `$...$` inline math) with code-block/inline-code protection and offline fallback to `renderMarkdown()` in `prep_buddy/web_ui.html`, and add an instant, keyboard-accessible note search & filter bar at the top of the Vault Browser (`#vault-tree` / `#vault-search` / `#vault-match-count` / `#vault-search-clear`), verified with offline unit/web tests in `tests/unit/test_web.py`.

## Technical Context

- **Language/Framework**: Python 3.12+ (FastAPI backend in `prep_buddy/web.py`), vanilla HTML/CSS/JS single-file UI (`prep_buddy/web_ui.html`).
- **Existing Endpoints**: `GET /api/vault/tree` returns `notes` (`doc_file`, `rel_path`, `folder`, `chunk_count`); `GET /api/vault/file?rel_path=...` returns `doc_file`, `rel_path`, `chunks`.
- **Testing**: `PREP_BUDDY_FAKE=1 uv run pytest -q` (offline, no network).
- **Constraints**: Never read/print/edit `.env`, never edit `evals/golden.jsonl`.

## Architecture & Design

### 1. KaTeX Integration & Code-Safe Math Rendering (`prep_buddy/web_ui.html`)

- Include KaTeX v0.16.x stylesheet and script (`katex.min.css` and `katex.min.js`) in `<head>` with `defer` (no runtime crash if blocked or offline).
- Add a helper `renderMathSafe(latex, displayMode)`:
  - If `window.katex && typeof window.katex.renderToString === "function"`, call `katex.renderToString(latex, { displayMode, throwOnError: false })` inside `try/catch`.
  - On failure or when offline (`window.katex` missing), return escaped raw LaTeX (`<span class="math-fallback">...</span>` or `<div class="math-fallback">...</div>`) so math remains readable and never throws.
- Update `renderMarkdown(text)` so non-fenced text blocks:
  1. First extract and mask inline code spans (`` `...` ``) with unique placeholders (`\u0000CODE_i\u0000`), while fenced code blocks (`` ```...``` ``) are already split out before prose processing.
  2. Temporarily mask escaped `\$` so literal currency/shell `$` stays literal.
  3. Extract display math `$$([\s\S]+?)$$` and inline math `(?<!\\)\$([^\n$]+?)\$(?!\d)` (avoiding stray `$100` currency or multi-line unclosed `$`) into math placeholders (`\u0000MATH_i\u0000`).
  4. Escape remaining HTML (`esc(...)`), apply bold/list/line-break formatting, and restore math placeholders using `renderMathSafe(...)` and inline code placeholders using `<code>${esc(...)}</code>`.
- Both Chat assistant messages (`renderMessage()`) and Vault Browser note sections (`loadVaultTree()`) already call `renderMarkdown()`, so both gain KaTeX rendering automatically.

### 2. Vault Browser Search & Filter (`prep_buddy/web_ui.html`)

- In `#tab-vault`, add a sticky search bar header above `#vault-tree` inside `.vault-list`:
  - `<input id="vault-search" type="search" placeholder="Filter notes by title, folder, or topic... (/)" aria-label="Search vault notes" />`
  - `<span id="vault-match-count" class="pill">0 notes</span>`
  - `<button id="vault-search-clear" class="icon-btn" title="Clear search (Esc)" aria-label="Clear vault search" hidden>×</button>`
- Store loaded notes in `let vaultNotes = []` and `let vaultSearchQuery = ""` and factor `renderVaultTree()` out of `loadVaultTree()`:
  - Filter `vaultNotes` case-insensitively across `doc_file`, `rel_path`, `folder`, and optional `topic`/`pattern` fields.
  - Update `#vault-match-count` (`"${filtered.length} / ${vaultNotes.length}"` when filtering, or `"${vaultNotes.length} notes"` when empty).
  - Toggle `#vault-search-clear` visibility (`hidden` when query is empty).
  - Highlight matching substring in `doc_file` using `highlightMatch(text, query)` (HTML-escaping both segments and wrapping matches in `<mark class="vault-hl">...</mark>` styled cleanly for both `dark` and `light` themes).
  - Re-bind note click handlers cleanly (or use event delegation on `#vault-tree`) and preserve selected note highlight across filter updates.
- Keyboard shortcuts:
  - In `document.addEventListener("keydown", ...)`: when `#tab-vault.active` is visible:
    - `/` (when focus is not in `INPUT`/`TEXTAREA`/`SELECT`) or `(e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k"` focuses `#vault-search` and selects its text.
    - `Escape` when `#vault-search` is focused (or has a non-empty query) clears `#vault-search`, resets `vaultSearchQuery`, and re-renders `renderVaultTree()`.

### 3. Tests (`tests/unit/test_web.py`)

- Add tests verifying `GET /` HTML contains:
  - KaTeX stylesheet/script tags, `renderMathSafe` offline fallback (`window.katex`), and inline/fenced code masking before math delimiter parsing.
  - Vault search controls (`id="vault-search"`, `id="vault-match-count"`, `id="vault-search-clear"`), `renderVaultTree` filtering, `<mark class="vault-hl">`, and `/` / `Ctrl/Cmd+K` / `Escape` keyboard shortcut handling.

## Project Structure

- `prep_buddy/web_ui.html` — KaTeX assets, CSS for math/search/highlights in dark & light themes, `renderMarkdown()` math + code protection, Vault Browser search bar + `renderVaultTree()` + keyboard shortcuts.
- `tests/unit/test_web.py` — Offline assertions for KaTeX fallback/code-protection and Vault Browser search UI.
