# Implementation Plan: Vault Note Section Jump Pills

**Branch**: `010-section-jump-pills` | **Date**: 2026-12-09 | **Spec**: [spec.md](file:///Users/hemanthyandra/Developer/Antigravity/prep-buddy/specs/010-section-jump-pills/spec.md)

## Summary

Add a compact, horizontal section jump-pill bar (`#vault-jump-pills`) directly beneath `.vault-reader-bar` in `#vault-detail` (`prep_buddy/web_ui.html`) that scans rendered `h2`/`h3` headings, hides automatically when fewer than 2 headings exist or no note is loaded, smoothly scrolls to the exact target heading on click while highlighting the active pill in both dark and light themes, and rebuilds cleanly whenever a new note is selected—verified with offline tests in `tests/unit/test_web.py`.

## Technical Context

- **Language/Framework**: Vanilla HTML/CSS/JS in `prep_buddy/web_ui.html`; Python pytest unit/web tests in `tests/unit/test_web.py`.
- **Existing Primitives**: `#vault-detail`, `.vault-reader-bar`, `.vault-note-body`, `renderMarkdown()`, and note click handler in `renderVaultTree()` inside `prep_buddy/web_ui.html`.
- **Constraints**: Never read/print/edit `.env`, never edit `evals/golden.jsonl`, keep `PREP_BUDDY_FAKE=1 uv run pytest -q` 100% passing.

## Architecture & Design

### 1. Jump-Pill Strip & CSS (`prep_buddy/web_ui.html`)

- Add CSS for `.vault-jump-pills` (`display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 12px; padding-bottom: 10px; border-bottom: 1px solid var(--border);`) and `.vault-jump-pills[hidden] { display: none; }`.
- Add CSS for `.jump-pill` (`padding: 3px 10px; font-size: 0.75rem; border-radius: 999px; border: 1px solid var(--border); background: var(--surface-2); color: var(--muted); cursor: pointer; white-space: nowrap;`) and `.jump-pill.is-h3` (subtle lighter weight or compact prefix) plus `.jump-pill.active` (`border-color: var(--accent); color: var(--accent); background: rgba(217, 119, 87, 0.14); font-weight: 600;`) compatible with both `dark` and `light` themes.
- Also give `.md-h2, .md-h3` `scroll-margin-top: 12px;` so smooth scrolling leaves clean breathing room above the heading.

### 2. Dynamic Heading Scan & Scroll Handler (`prep_buddy/web_ui.html`)

- Render `<div id="vault-jump-pills" class="vault-jump-pills" hidden></div>` right after `.vault-reader-bar` inside `#vault-detail` whenever a note loads.
- Add `buildVaultJumpPills()`:
  - Query `const headings = Array.from(detail.querySelectorAll("h2, h3"));` inside `#vault-detail`.
  - If `headings.length < 2`, set `pillsBar.innerHTML = ""; pillsBar.hidden = true; return;`.
  - Otherwise, unhide `pillsBar` (`pillsBar.hidden = false;`) and create one `<button type="button" class="jump-pill">` per heading (labeling with `heading.textContent.trim()` and storing its exact array index `idx`).
  - On pill click:
    - Remove `.active` from all `.jump-pill` buttons inside `#vault-jump-pills` and add `.active` to the clicked button.
    - Scroll `headings[idx].scrollIntoView({ behavior: "smooth", block: "start" })`.
- Call `buildVaultJumpPills()` immediately after `#vault-detail` finishes rendering a note in `renderVaultTree()`. When switching to another note, `#vault-detail.innerHTML` is replaced and `buildVaultJumpPills()` rebuilds/resets the strip cleanly.

### 3. Tests (`tests/unit/test_web.py`)

- Add `test_web_vault_section_jump_pills` verifying `GET /` HTML contains `#vault-jump-pills`, `buildVaultJumpPills`, `h2, h3` heading scan, `< 2` hide guard, `scrollIntoView`, `.active` class toggle, and `buildVaultJumpPills()` invocation after loading a note.

## Project Structure

- `prep_buddy/web_ui.html` — `.vault-jump-pills` / `.jump-pill` styles, `#vault-jump-pills` container in `#vault-detail`, `buildVaultJumpPills()` helper.
- `tests/unit/test_web.py` — Offline assertions for section jump pills.
