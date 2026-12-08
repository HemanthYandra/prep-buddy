---

description: "Task list for Multi-Session Isolated Chats & Editorial Dark UI"
---

# Tasks: Multi-Session Isolated Chats & Editorial Dark UI (`007-multi-chat-claude-ui`)

- [X] T001 [P] Add failing unit tests in `tests/unit/test_chat.py` for topic-anchored follow-up retrieval (`"can you please give me the java code?"`, `"Could you please give me the optimal algorithm?"`, and cited-doc anchoring) while keeping out-of-docs Turn 2 returning `not_found`
- [X] T002 [P] Add failing UI tests in `tests/unit/test_web.py` for **New chat**, **Chats** list, `localStorage` thread persistence, rename/delete controls, `#141413` / `#d97757` editorial palette, and `780px` reading column
- [X] T003 Update `build_retrieval_query()` in `prep_buddy/chat.py` to anchor generic follow-up requests (code, optimal, complexity, dry run, approach, edge cases, etc.) to recent user turns and cited document titles
- [X] T004 Redesign `prep_buddy/web_ui.html` with Claude-inspired editorial dark palette, `780px` centered reading column, **New chat** button, scrollable **Chats** list with rename/delete, and `localStorage`-persisted isolated chat threads
- [X] T005 Run `PREP_BUDDY_FAKE=1 uv run pytest -q` and confirm 100% pass
- [X] T006 [Claude Chat UX] Implement centered time-aware greeting (`getTimeGreeting()`), `#tab-ask.is-empty` docking, two-row `<textarea id="ask-question">` composer card (`Enter`/`Shift+Enter`), sticky `#chat-header`, and `980px` reading column
- [X] T007 [Claude Chat UX] Implement `#slash-menu` (`/quiz`, `/dryrun`, `/intuition`, `/scope`) and searchable `+` `#scope-picker` popover
- [X] T008 [Claude Chat UX] Reorganize sidebar (Knowledge Base → Workspace → `+ New chat` → `#chat-search` + Pinned/Recent non-empty `#chats-list` → Module Filter), floating `position: fixed` `#chat-menu-portal` (`•••`), and `.msg-actions` hover toolbar (`Copy`, `Regenerate`, `Edit`), verified in `tests/unit/test_web.py` (`test_web_claude_chat_ux`)
