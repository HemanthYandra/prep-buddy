# Feature Specification: Vault Note Section Jump Pills

**Feature Branch**: `010-section-jump-pills`

**Created**: 2026-12-09

**Status**: Draft

**Input**: User description: "Add compact section jump pills in the Vault Browser note reader (`prep_buddy/web_ui.html`) that dynamically inspect rendered `h2`/`h3` headings, render a horizontal jump-pill strip below the note header bar (hidden when fewer than 2 headings or when no note is selected), smoothly scroll to the target heading on click with active pill highlighting in both dark and light themes, and rebuild cleanly when switching notes, plus offline tests in `tests/unit/test_web.py`."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Dynamic Section Jump-Pill Strip (Priority: P1)

A software engineer reading a long DSA note in the **Vault Browser** (e.g., `Length of the Longest Palindromic Substring` with `## Problem Statement`, `## Brute Force`, `## Better`, `## Optimal`, `### Java Code`, `### Complexity`) sees a compact, horizontal strip of section jump pills directly beneath the note header bar. Instead of manually scrolling past brute-force implementations to reach `Optimal` or `Complexity`, they see clickable pills for the note's sections. When a short note has fewer than 2 headings or no note is selected, the jump-pill strip stays hidden.

**Why this priority**: DSA problem notes frequently span 150–250 lines with multiple approaches; instant section navigation dramatically speeds up revision.

**Independent Test**: Can be tested independently by inspecting `prep_buddy/web_ui.html` for the `#vault-jump-pills` strip, dynamic heading extraction (`h2`, `h3`, etc.) from `#vault-detail`, and hiding behavior when `< 2` headings exist.

**Acceptance Scenarios**:

1. **Given** a note with 2 or more `h2`/`h3` headings is loaded in `#vault-detail`, **When** the reader finishes rendering, **Then** a compact horizontal strip (`#vault-jump-pills`) renders below `.vault-reader-bar` with one pill per section heading.
2. **Given** a note with 0 or 1 heading (or no note selected yet), **When** `#vault-detail` renders, **Then** the jump-pill strip is hidden so it adds zero visual clutter.

---

### User Story 2 - Smooth Scroll & Active Pill Highlighting (Priority: P1)

Clicking any section jump pill smoothly scrolls the Vault Browser note reader to that exact heading (`scrollIntoView({ behavior: "smooth", block: "start" })`) and marks the clicked pill as active (`.active`) in both `dark` and `light` themes. Opening a different note in the Vault Browser replaces/rebuilds the jump-pill strip for the newly selected note.

**Why this priority**: Clear visual feedback and smooth scrolling keep the reader oriented in long multi-approach notes.

**Independent Test**: Can be tested independently by verifying click handlers on `.jump-pill` buttons call `scrollIntoView`, toggle `.active`, and that `renderVaultTree` / note selection rebuilds `#vault-jump-pills` for each newly clicked note.

**Acceptance Scenarios**:

1. **Given** `#vault-jump-pills` is visible for a loaded note, **When** the user clicks a section pill (e.g., `Optimal`), **Then** the reader smoothly scrolls to that heading and highlights that pill as `.active` while clearing `.active` from sibling pills.
2. **Given** the user switches to a different note in the Vault Browser folder tree, **When** the new note renders, **Then** `#vault-jump-pills` is rebuilt for the new note's headings (or hidden if `< 2` headings).

---

### Edge Cases

- Duplicate heading names inside the same note (e.g. `### Intuition`, `### Complexity` appearing under both `## Brute Force` and `## Optimal`) must each get a unique anchor/target index so clicking the second `Complexity` pill scrolls to the second `Complexity` heading rather than always jumping to the first.
- Long heading labels in jump pills should remain compact (`white-space: nowrap`, readable max-width/truncation if needed) and wrap cleanly or scroll horizontally inside the strip.
- Theme switching (`dark` <-> `light`) must keep `.jump-pill` and `.jump-pill.active` high-contrast.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: `prep_buddy/web_ui.html` MUST render a compact section jump-pill container (`#vault-jump-pills`, `.vault-jump-pills`) right below `.vault-reader-bar` in `#vault-detail` by scanning only `<h2>` headings and filtering to high-signal study milestones (`Pattern Recognition`, `Brute Force`, `Better`, `Optimal`, `Edge Cases`, capped at 5 pills), ignoring `<h3>` subheadings.
- **FR-002**: `#vault-jump-pills` MUST be hidden (`hidden` or omitted) when no note is selected or when the loaded note has fewer than 2 matching milestone `<h2>` headings (e.g. concept notes).
- **FR-003**: Each `.jump-pill` MUST target its exact heading element by index/reference (so duplicate subheadings if any jump to their respective heading), smoothly scroll ONLY the `#vault-detail` reader container via `detail.scrollTo({ top: targetTop, behavior: "smooth" })` (never `scrollIntoView()`), and toggle `.active`.
- **FR-004**: Switching to another note in the Vault Browser MUST rebuild `#vault-jump-pills` from the newly rendered note's headings.
- **FR-005**: `tests/unit/test_web.py` MUST include offline tests under `PREP_BUDDY_FAKE=1` verifying `#vault-jump-pills`, dynamic heading inspection, container-scoped `detail.scrollTo`, `.active` pill toggling, and `< 2` headings hiding logic.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: `PREP_BUDDY_FAKE=1 uv run pytest -q` passes 100% with new assertions in `tests/unit/test_web.py` covering `#vault-jump-pills`.
- **SC-002**: Multi-section notes show clickable jump pills below `.vault-reader-bar`, smoothly scroll to the selected heading on click, highlight `.active` in both themes, and rebuild cleanly when switching notes.
