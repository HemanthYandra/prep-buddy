# Feature Specification: Local Web UI (`prep web`)

**Feature Branch**: `003-local-web-ui`

**Created**: 2026-12-08

**Status**: Draft

**Input**: User description: "A local web UI (`prep web`) for `prep-buddy`: Starts a local web server (`uv run prep web [--host 127.0.0.1] [--port 8000]`) serving a clean dark-mode UI (matte-black background with warm amber/orange accents) and JSON API endpoints. Reuses existing grounded Q&A, hybrid search, quiz, and offline fake mode. Provides three tabs/views in the browser: Ask (grounded Q&A with optional topic filter, answer display, source citations, and chunk preview), Quiz (topic-filtered active-recall practice showing verdict, covered points, missed points, reference answer, and citation), and Vault Browser (browse nested `docs/` folder structure and inspect note contents/chunks). Includes automated unit/API tests running cleanly offline."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Grounded Q&A Tab (`Ask`) (Priority: P1)

A software engineer opens the Prep Buddy web interface via `prep web` and uses the **Ask** tab to enter a DSA interview question (optionally scoped by a topic filter). The interface displays the grounded answer, exact source citations (`doc_file`, `heading`, `rel_path`), and expandable/visible retrieved chunk previews—or clearly states when the notes do not cover the topic (`status: "not_found"`) without guessing.

**Why this priority**: Grounded Q&A with verifiable citations and source chunk inspection is the primary daily study workflow.

**Independent Test**: Can be tested independently by querying the Ask API endpoint and loading the web UI in offline mode (`PREP_BUDDY_FAKE=1`), verifying that an in-docs question returns `status: "answered"` with citations and chunk previews, while an out-of-docs question returns `status: "not_found"`.

**Acceptance Scenarios**:

1. **Given** an indexed study corpus and the web UI running, **When** the engineer submits a DSA question in the **Ask** tab, **Then** the UI displays the grounded answer, source citations (`doc_file`, `heading`, `rel_path`), and the matching chunk preview(s).
2. **Given** an optional topic filter is entered in the **Ask** tab, **When** the engineer submits a question, **Then** retrieval is scoped to chunks matching that topic filter.
3. **Given** a question whose topic is absent from the indexed notes, **When** the engineer submits it, **Then** the UI clearly indicates `not_found` without fabricating an answer.

---

### User Story 2 - Active-Recall Practice Tab (`Quiz`) (Priority: P2)

The engineer switches to the **Quiz** tab, optionally selects or enters a topic filter, generates a grounded interview question from their notes, submits an answer, and receives immediate evaluation with verdict (`Correct`, `Partially Correct`, or `Incorrect`), covered key points, missed key points, model reference answer, and exact citation.

**Why this priority**: Interactive active recall in a distraction-free browser view complements Q&A lookup for interview readiness.

**Independent Test**: Can be tested independently by calling the Quiz question-generation and answer-evaluation endpoints with a topic filter and verifying deterministic offline results (`verdict`, `covered_points`, `missed_points`, `reference_answer`, and citation).

**Acceptance Scenarios**:

1. **Given** an indexed corpus, **When** the engineer clicks to generate a question in the **Quiz** tab (with optional topic filter), **Then** a focused question grounded in a matching note chunk is displayed along with its source metadata.
2. **Given** an active quiz question, **When** the engineer submits their answer, **Then** the UI displays the verdict (`Correct`, `Partially Correct`, or `Incorrect`), covered points, missed points, grounded reference answer, and exact citation (`doc_file` + `heading`).

---

### User Story 3 - Nested Note Inspection Tab (`Vault Browser`) (Priority: P3)

The engineer opens the **Vault Browser** tab to explore the nested folder hierarchy of `docs/` (`01. Intermediate Module`, `02. Advanced Module`, `Mistakes`, `Patterns`, `Revision`, etc.) and click any note to inspect its section chunks and content without leaving the app.

**Why this priority**: Visual browsing of the vault hierarchy helps the engineer discover gaps and verify cited notes directly.

**Independent Test**: Can be tested independently by requesting the Vault tree/note endpoints and verifying that nested folders, note filenames, and section chunks match the indexed corpus while excluding hidden files/directories and `DEPRECATED` notes.

**Acceptance Scenarios**:

1. **Given** an indexed corpus with nested directories in `docs/`, **When** the engineer opens the **Vault Browser** tab, **Then** notes are organized by their relative folder hierarchy, excluding hidden files/folders and `DEPRECATED` notes.
2. **Given** a note is selected in the **Vault Browser**, **When** the engineer clicks it, **Then** all indexed section headings and chunk contents for that note are displayed cleanly.

---

### Edge Cases

- What happens when `prep web` is started before `index.json` exists? The server starts cleanly (or reports a clear error on API requests instructing the user to run `prep index` first) without crashing.
- What happens when a `--topic` filter in Ask or Quiz matches zero chunks? The API returns a clear `404` / `not_found` or validation message without crashing.
- What happens when an upstream service or quota error occurs during Ask or Quiz? The API surfaces explicit `error` details (HTTP `502`/`503` or JSON `status: "error"`) rather than disguising the failure as `not_found`.
- What happens when a retrieved note contains HTML comments or adversarial prompt-injection text? Comments are already stripped at index time and untrusted content is isolated so it never alters UI behavior or grading rules.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST provide a `prep web [--host 127.0.0.1] [--port 8000]` CLI command that starts a local HTTP server serving the web UI and JSON API endpoints.
- **FR-002**: The web UI MUST present a dark-mode aesthetic (matte-black background with warm amber/orange accents) with three clear tabs/views: **Ask**, **Quiz**, and **Vault Browser**.
- **FR-003**: System MUST expose a JSON endpoint for grounded Q&A (`Ask`) supporting `question` and optional `topic`, returning `status`, `answer`, `citations` (`doc_file`, `heading`, `rel_path`), and retrieved chunk previews.
- **FR-004**: System MUST expose JSON endpoints for active-recall practice (`Quiz`): one to generate a question (with optional `topic` and `seed`) and one to evaluate a user's answer against the source chunk, returning `verdict`, `covered_points`, `missed_points`, `reference_answer`, `doc_file`, and `heading`.
- **FR-005**: System MUST expose JSON endpoints for browsing the indexed vault (`Vault Browser`), listing the nested folder/note hierarchy and returning the section chunks for any selected note.
- **FR-006**: System MUST support offline deterministic mode (`PREP_BUDDY_FAKE=1`) across all web API endpoints and automated tests without making live API calls.
- **FR-007**: System MUST surface missing-index, empty-input, and upstream service errors cleanly as structured JSON responses without disguising API errors as `not_found`.

### Key Entities

- **Ask API Response**: JSON payload containing `status` (`answered`, `not_found`, or `error`), `answer`, `citations` (`doc_file`, `heading`, `rel_path`), `chunks` (preview text + score), and optional `error`.
- **Quiz API Payloads**: Question generation payload (`question_id` / chunk identifier, `question`, `doc_file`, `heading`, `rel_path`) and evaluation payload (`verdict`, `covered_points`, `missed_points`, `reference_answer`, `doc_file`, `heading`).
- **Vault Entry**: Folder/note representation pairing `rel_path`, `doc_file`, and its list of heading-scoped `DocChunk`s.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: `prep web` starts and serves the HTML UI (`200 OK`) and all JSON API endpoints (`Ask`, `Quiz`, `Vault Browser`) locally on the configured host and port.
- **SC-002**: 100% of `"answered"` Ask responses and Quiz evaluations include exact `doc_file` and `heading` citations from the indexed notes.
- **SC-003**: 100% of Vault Browser listings reflect the nested `docs/` folder structure while excluding hidden files/folders and `DEPRECATED` notes.
- **SC-004**: 100% of unit and API contract tests for the web server and endpoints pass offline with `PREP_BUDDY_FAKE=1`.

## Assumptions

- `prep web` binds to `127.0.0.1:8000` by default for local single-user study sessions.
- The local index (`index.json`) is built via `prep index` prior to querying or browsing notes in the web UI.
- Static HTML/CSS/JS is served directly by the local server without requiring a separate frontend build toolchain (keeping the project simple per Constitution Principle V).
