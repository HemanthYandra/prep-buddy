# Feature Specification: KaTeX Math Rendering & Vault Note Search

**Feature Branch**: `008-vault-katex-search`

**Created**: 2026-12-08

**Status**: Draft

**Input**: User description: "Add KaTeX math rendering (`$$...$$` display math and `$...$` inline math) with code-block/inline-code protection and graceful offline fallback in both Vault Browser note viewer and Chat assistant responses, plus instant Vault Browser note search/filtering (by filename, folder/module path, or frontmatter topic/pattern) with live match count, clear button (`×`), keyboard shortcuts (`/` or `Cmd/Ctrl+K` to focus, `Esc` to clear), and theme-aware highlighting in `prep_buddy/web_ui.html`, plus offline tests in `tests/unit/test_web.py`."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - KaTeX Math Rendering with Code Protection (Priority: P1)

A software engineer reading DSA notes (such as prefix sum recurrences `$$ps[i] = ps[i-1] + A[i]$$` or inline complexities `$O(N \log N)$`) in the **Vault Browser** or **Chat** assistant responses sees properly formatted mathematical expressions instead of raw `$...$` / `$$...$$` delimiters. Meanwhile, `$` characters inside fenced code blocks (`` ```...``` ``) or inline code spans (`` `...` ``) remain untouched so Java/Python/shell snippets are never corrupted. When running offline or when KaTeX CDN assets are unavailable, the UI falls back gracefully to readable raw LaTeX text without throwing errors.

**Why this priority**: Many DSA vault notes and explanations rely on summations, indices, and recurrences written in LaTeX; unreadable raw `$` formulas hurt study comprehension, while mangling `$` in code blocks breaks technical accuracy.

**Independent Test**: Can be tested independently by inspecting `prep_buddy/web_ui.html` for KaTeX asset loading with graceful fallback, code-span/code-block protection before math delimiter parsing, and rendering hooks wired into both Chat messages and Vault Browser note content.

**Acceptance Scenarios**:

1. **Given** a Vault Browser note or Chat assistant reply containing `$$...$$` display math and `$...$` inline math, **When** the Markdown renderer formats the content with KaTeX loaded, **Then** display and inline math expressions render cleanly via KaTeX in both dark and light themes.
2. **Given** a Markdown message or note containing fenced code blocks (`` ```...``` ``) or inline code (`` `...` ``) with `$` characters (e.g., `$HOME`, `$1`, string interpolation), **When** the renderer processes the text, **Then** code blocks and inline code spans are preserved verbatim and never parsed as LaTeX math.
3. **Given** an offline environment or failed KaTeX script load (`typeof katex === "undefined"`), **When** math-containing content is rendered, **Then** the UI falls back cleanly to raw LaTeX text without JavaScript exceptions or broken layout.

---

### User Story 2 - Instant Vault Browser Note Search & Filtering (Priority: P1)

A student browsing a large DSA vault (hundreds of Markdown notes across `01. Intermediate Module`, `02. Advanced Module`, `Patterns`, `Mistakes`, and `Revision`) types into a search input at the top of the Vault Browser file list to filter notes instantaneously by filename, folder/module path, or frontmatter topic/pattern. A live match count and a clear button (`×`) are shown, keyboard shortcuts (`/` or `Cmd/Ctrl+K` while in Vault Browser to focus search, `Esc` to clear) work smoothly, and matching text in note titles is highlighted cleanly in both dark and light themes.

**Why this priority**: Scrolling through hundreds of notes manually slows down review; instant filtering by name, path, or pattern makes the Vault Browser practical for daily DSA revision.

**Independent Test**: Can be tested independently by loading the Vault Browser in `web_ui.html` (and verifying the search input, clear button, match counter, keyboard shortcut listeners, and filter/highlight logic in `tests/unit/test_web.py`).

**Acceptance Scenarios**:

1. **Given** the Vault Browser view is open with indexed notes, **When** the user types a query into the Vault search input, **Then** the file list filters live against note filename, relative folder/module path, and frontmatter topic/pattern metadata, updating a live match count (e.g. `12 / 140 notes`).
2. **Given** a non-empty Vault search query, **When** the user clicks the `×` clear button or presses `Esc` while the search input is focused, **Then** the search input clears, all notes reappear, and the match count resets.
3. **Given** the Vault Browser view is active, **When** the user presses `/` (outside text inputs) or `Cmd/Ctrl+K`, **Then** focus moves to the Vault search input; matching substrings in note titles are highlighted legibly in both dark and light themes.

---

### Edge Cases

- Currency or stray single `$` (e.g. `$100` without a closing `$` on the same line, or `\$`) must not swallow the rest of a paragraph as math.
- Escaped `\$` in prose should render as literal `$` rather than opening math mode.
- Empty or whitespace-only Vault search queries must display the full note list without highlighting artifacts.
- Switching themes (`dark` <-> `light`) must keep both KaTeX math text and search highlight marks high-contrast.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: `prep_buddy/web_ui.html` MUST include KaTeX (`katex.min.css` and `katex.min.js`) with graceful fallback when `window.katex` is unavailable (offline or blocked CDN).
- **FR-002**: The Markdown rendering pipeline in `prep_buddy/web_ui.html` MUST protect fenced code blocks (`` ```...``` ``) and inline code spans (`` `...` ``) with placeholders before extracting/rendering `$$...$$` display math and `$...$` inline math, and restore protected code spans after escaping HTML.
- **FR-003**: Both **Chat** assistant responses and the **Vault Browser** note viewer MUST use the math-aware Markdown renderer.
- **FR-004**: The **Vault Browser** file list panel MUST include a search input (`#vault-search`), a live match count indicator (`#vault-match-count`), and a clear button (`#vault-search-clear` with `×`).
- **FR-005**: Vault note filtering MUST match case-insensitively against note filename (`doc_file`), folder/module path (`rel_path`), and frontmatter/topic metadata when available from `GET /api/vault/files` (with optional `topic` / `pattern` fields if present).
- **FR-006**: Keyboard shortcuts MUST focus `#vault-search` on `/` (when not typing in an input/textarea) or `Cmd/Ctrl+K` while the Vault Browser tab is active, and clear `#vault-search` on `Esc`.
- **FR-007**: Matching substrings in Vault Browser note titles MUST be highlighted using safe HTML-escaped `<mark>` tags styled cleanly in both `dark` and `light` themes.
- **FR-008**: `tests/unit/test_web.py` MUST include offline tests under `PREP_BUDDY_FAKE=1` verifying the presence of KaTeX integration with code-block protection and offline fallback, plus the Vault Browser search input, clear button, match counter, and shortcut hooks.

### Key Entities

- **Vault Search State**: `vaultSearchQuery` (string), `vaultFiles` (list of note metadata objects from `GET /api/vault/files`), filtered result count vs. total note count.
- **Math Render Pipeline**: Ordered stages: (1) extract & protect fenced/inline code, (2) extract `$$...$$` display math and `$...$` inline math, (3) Markdown/HTML rendering, (4) render math via `katex.renderToString(...)` with `try/catch` fallback to escaped raw LaTeX, (5) restore protected code blocks/spans.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: `PREP_BUDDY_FAKE=1 uv run pytest -q` passes 100% with new tests in `tests/unit/test_web.py` covering KaTeX hooks, code-block protection, offline fallback, and Vault Browser search UI elements.
- **SC-002**: Display math (`$$...$$`) and inline math (`$...$`) render cleanly in both Vault Browser and Chat assistant views while `$` inside code blocks remains untouched.
- **SC-003**: Typing in `#vault-search` filters notes immediately with accurate match counts, `×` / `Esc` clearing, and `/` or `Cmd/Ctrl+K` focus shortcuts in both dark and light themes.
