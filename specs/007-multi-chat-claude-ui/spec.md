# Feature Specification: Multi-Session Isolated Chats & Editorial Dark UI

**Feature Branch**: `007-multi-chat-claude-ui`

**Created**: 2026-12-08

**Status**: Implemented (consolidated with `011-claude-chat-ux` UX upgrades)

**Input**: User description: "Multi-session isolated chats, topic-anchored follow-up retrieval, and a Claude-inspired dark UI in `prep-buddy`: Multiple independent chat threads (each with unique `id`, auto-generated `title` from first user prompt with rename/delete support, optional `topic` filter, isolated `history` array, **New chat** button, scrollable **Chats** list, and `localStorage` persistence). Follow-up retrieval anchoring so follow-up questions without explicit problem names (e.g., 'can you please give me the java code?' or 'Could you please give me the optimal algorithm?') anchor to the active thread's topic/earlier turns instead of returning `not_found`. Editorial Claude-inspired dark palette (#141413 charcoal, #1c1c1a/#242421 surfaces, hairline borders, #d97757/#f59e0b terracotta/amber accents, 780px centered reading column, collapsed Sources(N), pinned bottom pill composer)."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Multiple Isolated Chat Threads (`New chat` & `Chats` Sidebar) (Priority: P1)

A software engineer studying multiple DSA problems in one browser session clicks **New chat** to start separate, isolated chat threads (e.g., one for "AG Pairs" and one for "Kadane's Algorithm"). Each thread has an auto-generated title from its first prompt, can be renamed or deleted, optionally carries its own topic filter, and maintains its own isolated message history across page reloads.

**Why this priority**: Switching between separate DSA problems without cross-thread context bleed is essential for focused interview prep.

**Independent Test**: Can be tested independently by creating two chat threads in the UI, switching between them, and verifying that each thread sends only its own `history` to the chat endpoint and persists across `localStorage` reloads.

**Acceptance Scenarios**:

1. **Given** an active chat thread about one DSA topic, **When** the engineer clicks **New chat**, **Then** a fresh empty thread is created with its own `id` and empty `history`, without affecting the previous thread.
2. **Given** two or more saved chat threads in the **Chats** sidebar list, **When** the engineer clicks a thread, **Then** the main canvas swaps cleanly to that thread's messages, citations, and topic filter, and subsequent messages use only that thread's `history`.
3. **Given** an existing thread in the **Chats** list, **When** the engineer renames or deletes it, **Then** the updated title or removal is immediately reflected in the sidebar and persisted locally.

---

### User Story 2 - Topic-Anchored Follow-Up Retrieval (Priority: P1)

Within an active chat thread about a DSA problem (e.g., "AG Pairs" or "Max Sum Contiguous Subarray"), the engineer asks a natural follow-up that does not repeat the problem name or use a short pronoun (e.g., "can you please give me the java code?" or "Could you please give me the optimal algorithm?"). The retrieval engine anchors the query to the active thread's earlier user turns and/or cited note title so the relevant code or optimal section is retrieved rather than returning `not_found`.

**Why this priority**: Follow-up requests for "the Java code" or "the optimal algorithm" are the most common second turn in DSA study sessions.

**Independent Test**: Can be tested independently in offline mode by running a two-turn conversation where Turn 1 names a DSA problem and Turn 2 asks `"can you please give me the java code?"` or `"Could you please give me the optimal algorithm?"`, verifying Turn 2 retrieves the anchored note and returns `status: "answered"`.

**Acceptance Scenarios**:

1. **Given** a prior turn discussing a DSA problem (e.g., `"How does Kadane algorithm work?"`), **When** the engineer asks `"can you please give me the java code?"` or `"Could you please give me the optimal algorithm?"`, **Then** retrieval anchors to the prior turn/cited note and returns `status: "answered"` with valid citations.
2. **Given** a clearly distinct, out-of-docs topic asked in Turn 2 (e.g., `"Explain Dijkstra priority queue relaxation."`), **When** the conversation engine processes it, **Then** it still returns `status: "not_found"` without falsely anchoring to the prior topic.

---

### User Story 3 - Editorial Dark Reading Layout (Priority: P2)

The web interface presents a calm, editorial dark-mode reading experience with a deep charcoal background, subtle hairline borders, warm terracotta/amber accents, a centered `780px` reading column, clean Markdown and syntax-highlighted code blocks, collapsed `Sources (N)` drawers, and a pinned bottom pill composer.

**Why this priority**: High-contrast, distraction-free typography makes reading code and complexity explanations comfortable during long study sessions.

**Independent Test**: Can be tested independently by loading the web UI HTML and verifying the presence of the **New chat** button, **Chats** list, `localStorage` persistence hooks, `780px` centered reading layout, `Sources (` drawers, and all existing **Quiz & Weak Spots** and **Vault Browser** views.

**Acceptance Scenarios**:

1. **Given** the Web UI is loaded, **When** the engineer inspects the **Chat** view, **Then** the sidebar displays **New chat** and **Chats**, and the main canvas renders a `780px` centered reading column with the pinned bottom pill composer.
2. **Given** the engineer switches to **Quiz & Weak Spots** or **Vault Browser**, **When** interacting with those views, **Then** all existing quiz, review, stats, upload, and re-index features continue to work seamlessly.

---

### Edge Cases

- What happens when the user deletes the currently active chat thread? The UI switches to the next available thread or creates a fresh empty thread automatically.
- What happens when `localStorage` contains corrupted or empty chat data? The UI safely falls back to a fresh default thread without crashing.
- What happens when a user asks a new self-contained DSA question in the same thread (e.g., switching from AG Pairs to Dijkstra)? Clearly distinct out-of-docs topics still return `not_found` rather than leaking the old topic.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The Web UI MUST support multiple independent chat threads, each with a unique `id`, auto-generated `title` (from the first user prompt, with rename and delete actions), optional `topic`, and isolated `history` (`role`, `content`, `citations`, `chunks`, `status`).
- **FR-002**: The left sidebar MUST include a **New chat** button and a scrollable **Chats** list, persisting all threads in `localStorage`.
- **FR-003**: Switching active chats MUST swap the displayed messages and send only the active thread's `history` in `POST /api/chat`.
- **FR-004**: Follow-up retrieval query construction MUST anchor conversational follow-ups—including requests for code, optimal approach, complexity, dry run, or edge cases that omit the problem name—to the active thread's earlier user turns and/or recently cited document titles, while still allowing genuinely unrelated out-of-docs questions to return `not_found`.
- **FR-005**: The Web UI MUST adopt an editorial dark/light palette (`#141413` background, `#1c1c1a` / `#242421` surfaces, hairline borders, `#d97757` / `#f59e0b` accents) with a `980px` reading column, collapsed `Sources (N)` drawers, a sticky active chat title header (`#chat-header`) when messages exist, and a centered time-aware greeting (`getTimeGreeting()`) + two-row auto-expanding `<textarea>` composer card (`.composer-card`) that docks to the bottom once messages are sent.
- **FR-006**: Typing `/` in the composer MUST open `#slash-menu` (`/quiz`, `/dryrun`, `/intuition`, `/scope`), clicking `+` (`#scope-picker-btn`) MUST open a searchable `#scope-picker` popover, the sidebar MUST order sections as Brand Header → Knowledge Base → Workspace (`Quiz & Weak Spots`, `Vault Browser`) → `+ New chat` → `#chat-search` + Pinned/Recent non-empty `#chats-list` → Module Filter with a floating `position: fixed` `•••` menu (`Pin`/`Unpin`, `Rename`, `Delete`), and messages MUST expose a hover toolbar (`.msg-actions`: `Copy`, `Regenerate`, `Edit`).
- **FR-007**: All multi-chat, follow-up anchoring, and Claude Chat UX behaviors MUST be covered by automated offline tests passing under `PREP_BUDDY_FAKE=1`.

### Key Entities

- **ChatThread (Frontend)**: `{id, title, topic, history, updatedAt}` persisted in `localStorage`.
- **Retrieval Anchor**: Prior user turn context and/or recently cited document filename/title combined with follow-up requests in `build_retrieval_query()`.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can create, switch, rename, and delete independent chat threads with 100% isolated `history` payloads per thread.
- **SC-002**: Follow-up questions such as `"can you please give me the java code?"` or `"Could you please give me the optimal algorithm?"` anchor to the active thread's topic and retrieve the right note (`status: "answered"`), while unrelated out-of-docs questions still return `status: "not_found"`.
- **SC-003**: 100% of offline unit and web tests pass under `PREP_BUDDY_FAKE=1 uv run pytest -q`.

## Assumptions

- Thread titles are auto-generated from the first user message (truncated cleanly, e.g., ~42 chars) and can be renamed or deleted by the user.
- Existing `POST /api/chat`, `POST /api/ask`, `POST /api/quiz/*`, `GET /api/stats`, `GET /api/vault/*`, `POST /api/vault/upload`, and `POST /api/index/reindex` contracts remain backward compatible.
