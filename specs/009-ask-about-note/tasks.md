# Tasks: "Ask About This Note" Quick-Action

**Input**: Design documents from `/specs/009-ask-about-note/`
**Prerequisites**: `spec.md`, `plan.md`

- [X] T001 Add `test_web_ask_about_note_action`, `test_hybrid_search_source_file_restricts_to_exact_note`, and `test_web_vault_section_jump_pills` in `tests/unit/test_web.py` / `tests/unit/test_retriever.py`
- [X] T002 Implement `source_file` note-scoped retrieval in `prep_buddy/retriever.py`, `prep_buddy/chat.py`, and `prep_buddy/web.py` (`/api/ask` and `/api/chat`)
- [X] T003 Render `#ask-about-note-btn` in `.vault-reader-bar`, wire `askAboutVaultNote(note)` to open a scoped new chat with `#chat-scope-bar` (`Scoped to: <Title> ×`) and 3 quick-study chips (`Summarize intuition`, `Walk through dry run`, `Quiz me on edge cases` interactive mode)
- [X] T004 Implement `#vault-jump-pills` + `buildVaultJumpPills()` for milestone `<h2>` headings (`Pattern Recognition`, `Brute Force`, `Better`, `Optimal`, `Edge Cases`, capped at 5) with container-scoped `detail.scrollTo` and balanced full-width Vault reader proportions
- [X] T005 Run `PREP_BUDDY_FAKE=1 uv run pytest -q` and confirm 100% pass rate
