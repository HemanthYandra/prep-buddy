# Tasks: KaTeX Math Rendering & Vault Note Search

**Input**: Design documents from `/specs/008-vault-katex-search/`
**Prerequisites**: `spec.md`, `plan.md`

## Phase 1: Tests First (TDD)

- [ ] T001 Add offline Web UI tests in `tests/unit/test_web.py` asserting KaTeX assets + `renderMathSafe` offline fallback + code-span/code-block protection before math parsing, and Vault Browser search UI (`#vault-search`, `#vault-match-count`, `#vault-search-clear`, `vault-hl`, keyboard shortcuts).
- [ ] T002 Run `PREP_BUDDY_FAKE=1 uv run pytest tests/unit/test_web.py -q` to verify the new tests fail before implementation.

## Phase 2: KaTeX Math Rendering (`prep_buddy/web_ui.html`)

- [ ] T003 Add KaTeX CSS/JS (`katex.min.css`, `katex.min.js`) to `<head>` and add theme-compatible `.math-block` / `.math-fallback` CSS rules in `prep_buddy/web_ui.html`.
- [ ] T004 Implement `renderMathSafe(latex, displayMode)` with `window.katex` check and `try/catch` raw-text fallback, and update `renderMarkdown(text)` to mask inline code spans (`` `...` ``) and fenced code blocks (`` ```...``` ``) before parsing `$$...$$` and `$...$` math.

## Phase 3: Vault Browser Search & Filter (`prep_buddy/web_ui.html`)

- [ ] T005 Add `#vault-search`, `#vault-match-count`, and `#vault-search-clear` (`×`) UI + dark/light `.vault-hl` highlight styles in `prep_buddy/web_ui.html`.
- [ ] T006 Refactor `loadVaultTree()` into `loadVaultTree()` + `renderVaultTree()` with live case-insensitive filtering (`doc_file`, `rel_path`, `folder`, optional `topic`/`pattern`), `<mark class="vault-hl">` highlighting, clear button handling, and `/` + `Ctrl/Cmd+K` + `Escape` keyboard shortcuts.

## Phase 4: Verification

- [ ] T007 Run `PREP_BUDDY_FAKE=1 uv run pytest -q` and confirm 100% pass rate with zero skipped or failing tests.
