# Feature Specification: Multi-Turn Conversational Q&A (`prep chat` & Web Thread)

**Feature Branch**: `005-multi-turn-chat`

**Created**: 2026-12-08

**Status**: Draft

**Input**: User description: "Multi-turn conversational Q&A across both CLI (`prep chat`) and the Web UI (`prep web`): Shared conversation engine maintaining ordered turn history (`user` / `assistant` messages + cited chunks), combining recent conversation context with the latest follow-up query for hybrid retrieval, and generating grounded follow-up answers with source citations. CLI command `prep chat [--topic <str>]` with `/clear`, `/topic <str>`, and `quit` / `exit`. Web API `POST /api/chat` (`message`, `history`, optional `topic`) and multi-turn Ask tab with 'Clear Thread' button while keeping single-turn `POST /api/ask` intact."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Multi-Turn Follow-Up Retrieval & Grounded Answers (Priority: P1)

A software engineer asks an initial DSA question (e.g., "How does Kadane's algorithm work?") and then asks a natural follow-up without repeating the full topic (e.g., "What is its time and space complexity?"). The conversation engine combines recent turn context with the follow-up query for retrieval, answers strictly from `docs/`, and cites the exact document filename and section heading.

**Why this priority**: Follow-up questions ("its complexity?", "why `long`?", "how about edge cases?") are how engineers naturally drill down during interview prep.

**Independent Test**: Can be tested independently by running two consecutive turns in the conversation engine (in `PREP_BUDDY_FAKE=1` mode), verifying that the follow-up query incorporates prior context for retrieval, returns `status: "answered"` with valid citations when covered, and returns `status: "not_found"` when the follow-up topic is absent from `docs/`.

**Acceptance Scenarios**:

1. **Given** a conversation with a prior turn about a specific DSA topic, **When** the engineer asks a context-dependent follow-up question, **Then** retrieval incorporates recent conversation context and returns a grounded answer with exact `doc_file` and `heading` citations.
2. **Given** a follow-up question whose topic is completely absent from `docs/`, **When** the conversation engine processes it, **Then** it returns `status: "not_found"` with empty citations without guessing.

---

### User Story 2 - Interactive CLI Chat REPL (`prep chat`) (Priority: P2)

An engineer runs `prep chat [--topic <str>]` to start an interactive terminal study session. They can ask multiple follow-up questions in sequence, switch or clear the active topic filter with `/topic <str>` (or `/topic` to clear), reset conversation history with `/clear`, and exit cleanly with `quit` or `exit`.

**Why this priority**: An interactive terminal REPL provides a fast, keyboard-driven study loop without leaving the shell.

**Independent Test**: Can be tested independently by invoking `prep chat` with scripted stdin containing a question, `/topic Strings`, `/clear`, and `quit`, verifying session output, history reset, topic switching, and clean exit (`0`).

**Acceptance Scenarios**:

1. **Given** an indexed corpus, **When** the engineer runs `prep chat` and submits a question followed by `/clear` and `quit`, **Then** the first question is answered with citations, `/clear` resets turn history, and `quit` exits cleanly with status `0`.
2. **Given** an active `prep chat` session, **When** the engineer enters `/topic Patterns`, **Then** subsequent turns filter retrieval to chunks matching `Patterns` until `/topic` (with no argument) clears the filter.

---

### User Story 3 - Multi-Turn Web UI Ask Thread & `POST /api/chat` (Priority: P3)

In the local Web UI (`prep web`), the **Ask** tab renders a multi-turn conversation thread where each user message and grounded assistant reply (with citations and chunk previews) stays visible in sequence, alongside a **Clear Thread** button to reset the conversation. Single-turn `POST /api/ask` remains intact for backward compatibility.

**Why this priority**: Bringing multi-turn threads to the browser UI unifies the CLI and Web study experiences without breaking existing integrations.

**Independent Test**: Can be tested independently by sending sequential `POST /api/chat` requests with `message`, `history`, and optional `topic`, verifying grounded responses, and verifying `POST /api/ask` continues to pass unchanged.

**Acceptance Scenarios**:

1. **Given** the Web UI **Ask** tab, **When** the engineer sends a question and a follow-up, **Then** `POST /api/chat` is called with the prior `history` and both turns appear in the thread with citations and chunk previews.
2. **Given** an active thread in the **Ask** tab, **When** the engineer clicks **Clear Thread**, **Then** the visible thread and stored history are cleared.
3. **Given** an existing client calling `POST /api/ask`, **When** a single-turn request is sent, **Then** it continues to work identically to before.

---

### Edge Cases

- What happens when `prep chat` is started before `index.json` exists? It prints a clear error instructing the user to run `prep index` first and exits with non-zero status.
- What happens when `/topic <str>` matches zero chunks? The session warns the user clearly without crashing and allows them to change or clear the topic.
- What happens when the user submits an empty line in `prep chat`? It is ignored or re-prompted cleanly without crashing or adding an empty turn.
- What happens when an upstream service/quota error occurs on a turn? The error is surfaced clearly without corrupting prior conversation history or disguising the error as `not_found`.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST provide a shared conversation engine maintaining ordered turn history (`user` and `assistant` messages plus cited chunks) and combining recent conversation context with the latest follow-up query for retrieval.
- **FR-002**: System MUST answer every turn strictly from `docs/` with exact `doc_file` and `heading` citations, returning `status: "not_found"` when the topic is absent and surfacing API/quota errors explicitly.
- **FR-003**: System MUST provide a `prep chat [--topic <str>]` CLI command supporting multi-turn Q&A, `/clear`, `/topic [str]`, and `quit` / `exit`.
- **FR-004**: System MUST expose `POST /api/chat` accepting `message`, `history`, and optional `topic`, returning `status`, `answer`, `citations`, `chunks`, and updated `history` (or structured `error`).
- **FR-005**: System MUST keep `POST /api/ask` working unchanged for single-turn requests.
- **FR-006**: The Web UI **Ask** tab MUST display a multi-turn conversation thread and include a **Clear Thread** button.
- **FR-007**: All multi-turn chat features MUST work offline in `PREP_BUDDY_FAKE=1` mode and be covered by automated tests.

### Key Entities

- **ChatTurn**: A single turn in conversation history with `role` (`"user"` or `"assistant"`), `content` (text), and optional `citations` (`doc_file`, `heading`, `rel_path`).
- **ChatResponse**: Structured reply containing `status`, `answer`, `citations`, `chunks`, `history`, and optional `error`.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Follow-up queries in `prep chat` and `POST /api/chat` incorporate prior turn context during retrieval and cite valid `doc_file` and `heading` sources 100% of the time when `"answered"`.
- **SC-002**: `/clear`, `/topic`, and `quit`/`exit` commands in `prep chat` behave deterministically 100% of the time.
- **SC-003**: `POST /api/ask` passes 100% of existing single-turn tests with zero regressions.
- **SC-004**: 100% of unit, CLI, and web API tests for multi-turn chat pass offline with `PREP_BUDDY_FAKE=1`.

## Assumptions

- Conversation context window for query reformulation uses the most recent turns (e.g., last 2–3 user/assistant turns) to keep retrieval focused and prevent topic drift.
- Web chat history is maintained client-side in the browser session and passed in `POST /api/chat` so the server remains stateless.
