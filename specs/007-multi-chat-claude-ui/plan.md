# Implementation Plan: Multi-Session Isolated Chats & Editorial Dark UI

**Branch**: `007-multi-chat-claude-ui` | **Date**: 2026-12-08 | **Spec**: [spec.md](file:///Users/hemanthyandra/Developer/Antigravity/prep-buddy/specs/007-multi-chat-claude-ui/spec.md)

## Summary

Upgrade `prep_buddy/chat.py` (`build_retrieval_query()`) so conversational follow-ups without explicit problem names (e.g., `"can you please give me the java code?"`, `"Could you please give me the optimal algorithm?"`) anchor to the active thread's earlier user turns and recently cited document title, while keeping self-contained out-of-docs queries unanchored (`not_found`). Upgrade `prep_buddy/web_ui.html` to a Claude-inspired editorial dark palette (`#141413`, `#1c1c1a`, `#242421`, `#d97757` / `#f59e0b`, `780px` centered reading column) with multiple isolated chat threads (`id`, auto-generated `title`, rename/delete, `topic`, `history`) persisted in `localStorage`, a **New chat** button, and a scrollable **Chats** list in the left sidebar.

## Technical Context

**Language/Version**: Python 3.12+ + vanilla HTML/CSS/JS (zero external CDN or new PyPI dependencies)
**Testing**: `pytest` with `PREP_BUDDY_FAKE=1` in `tests/unit/test_chat.py` and `tests/unit/test_web.py`
**Target Files**: `prep_buddy/chat.py`, `prep_buddy/web_ui.html`, `tests/unit/test_chat.py`, `tests/unit/test_web.py`

## Constitution Check

- **I–III (Grounding, Citations, Injection Safety):** PASS — Anchoring only augments retrieval for follow-ups while `AnswerGenerator` remains strictly grounded in `<doc_chunk>`.
- **IV (Test-First & Offline):** PASS — All new behaviors tested offline under `PREP_BUDDY_FAKE=1`.
- **V–VI (Simplicity & Secrets):** PASS — Zero new dependencies; `localStorage` stores only non-secret chat threads.

## Claude Chat UX Consolidation (formerly `011-claude-chat-ux`)

- **Centered Empty State & Two-Row Composer (`prep_buddy/web_ui.html`):** `#tab-ask.is-empty` centers `#chat-greeting` (`getTimeGreeting()`) above `.composer-card` (`<textarea id="ask-question">` with `autoResizeComposer()`, `Enter` sends, `Shift+Enter` newline, and `.composer-toolbar` with `+` `#scope-picker-btn`, `#chat-scope-bar`, `#ask-btn`), docking cleanly to the bottom once `history.length > 0` with a sticky `#chat-header` title bar and `980px` reading column.
- **Slash Commands & `+` Note Picker:** `#slash-menu` (`/quiz`, `/dryrun`, `/intuition`, `/scope`) with keyboard navigation, and `#scope-picker` backed by `/api/vault/tree`.
- **Sidebar Organization & Floating `•••` Menu:** Ordered as Brand Header → Knowledge Base → Workspace (`Quiz & Weak Spots`, `Vault Browser`) → `+ New chat` → `#chat-search` + expanded Pinned/Recent non-empty `#chats-list` → Module Filter, with `#chat-menu-portal` (`position: fixed; z-index: 999`) for `Pin`/`Unpin`, `Rename`, `Delete`, plus `.msg-actions` (`Copy`, `Regenerate`, `Edit`).
