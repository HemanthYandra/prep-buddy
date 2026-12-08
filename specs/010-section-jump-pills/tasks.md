# Tasks: Vault Note Section Jump Pills

**Input**: Design documents from `/specs/010-section-jump-pills/`
**Prerequisites**: `spec.md`, `plan.md`

## Phase 1: Tests First (TDD)

- [ ] T001 Add `test_web_vault_section_jump_pills` in `tests/unit/test_web.py` asserting `#vault-jump-pills`, `buildVaultJumpPills`, `h2, h3` heading scan, `< 2` heading hide guard, `scrollIntoView`, and `.active` pill toggling in `prep_buddy/web_ui.html`.
- [ ] T002 Run `PREP_BUDDY_FAKE=1 uv run pytest tests/unit/test_web.py -q` to verify the new test fails before implementation.

## Phase 2: Implementation (`prep_buddy/web_ui.html`)

- [ ] T003 Add `.vault-jump-pills`, `.jump-pill`, `.jump-pill.active`, and `scroll-margin-top` CSS rules compatible with both dark and light themes in `prep_buddy/web_ui.html`.
- [ ] T004 Render `#vault-jump-pills` right below `.vault-reader-bar` in `#vault-detail` and implement `buildVaultJumpPills()` to scan `h2, h3` headings, hide when `< 2`, smoothly scroll to exact heading on click, toggle `.active`, and rebuild on note switch.

## Phase 3: Verification

- [ ] T005 Run `PREP_BUDDY_FAKE=1 uv run pytest -q` and confirm 100% pass rate with zero skipped or failing tests.
