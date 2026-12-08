# Research & Technical Decisions: Multi-Session Isolated Chats & Editorial Dark UI

**Feature**: `007-multi-chat-claude-ui`
**Date**: 2026-12-08

## 1. Follow-Up Retrieval Anchoring (`prep_buddy/chat.py`)

- **Decision**: In `build_retrieval_query()`, detect both pronoun cues (`it`, `its`, `that`, `this`, `they`, `them`, etc.) and DSA follow-up intent phrases (`java code`, `the code`, `optimal algorithm`, `optimal approach`, `brute force`, `dry run`, `edge cases`, `time complexity`, `space complexity`, `intuition`, `pseudocode`, `give me the`, `show me the`) or short follow-ups (`<= 3` words). Anchor the retrieval query by prepending the most recently cited `doc_file` stem (from assistant turns in `history`) and recent user turns (`user_turns[-max_user_turns:]`).
- **Rationale**: Ensures follow-ups that omit the problem name (e.g., `"can you please give me the java code?"` or `"Could you please give me the optimal algorithm?"`) retrieve the active thread's DSA note and code sections, while genuinely distinct out-of-docs queries (e.g., `"Explain Dijkstra priority queue relaxation."`) remain unanchored and return `not_found`.

## 2. Multi-Thread Client State & `localStorage` Isolation (`prep_buddy/web_ui.html`)

- **Decision**: Store `{threads: [{id, title, topic, messages/history, updated_at}], activeThreadId}` in `localStorage` under `prep_buddy_chats_v1`. Provide a **New chat** button, a scrollable **Chats** list with inline rename (`✎`) and delete (`✕`) controls, and full thread isolation when switching chats or calling `POST /api/chat`.
- **Rationale**: Keeps the backend stateless while giving each DSA problem its own independent conversation thread across page reloads.

## 3. Claude-Inspired Editorial Dark Palette

- **Decision**: Use `#141413` canvas background, `#1c1c1a` / `#242421` elevated surfaces, `rgba(255, 255, 255, 0.08)` hairline borders, `#d97757` / `#f59e0b` warm terracotta/amber accents, a centered `780px` reading column, collapsed `Sources (N)` `<details>` drawers, and a pinned bottom pill composer.
- **Rationale**: Reduces visual clutter and maximizes code/text readability during long study sessions.
