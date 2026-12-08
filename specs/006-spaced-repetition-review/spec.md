# Feature Specification: Quiz History Persistence & Weak-Topic Review (`prep review` & `prep stats`)

**Feature Branch**: `006-spaced-repetition-review`

**Created**: 2026-12-08

**Status**: Draft

**Input**: User description: "Quiz history persistence and weak-topic review (`prep review` + Web UI Review mode): Persist each evaluated quiz attempt (`doc_file`, `rel_path`, `heading`, `verdict`, `missed_points`, `timestamp`) to a local gitignored `study_history.json`. Prioritize review chunks by `Incorrect` verdicts first, then `Partially Correct`, then unpracticed chunks, deprioritizing recently `Correct` chunks unless `--all` is passed. Add CLI commands `prep review [--topic <str>] [--questions <int>]` (plus `--all`) and `prep stats` (summary table of total attempts, accuracy rate, and mastered vs. needs-review counts per vault folder). In Web UI, automatically record quiz submissions from `POST /api/quiz/evaluate`, add `GET /api/stats` and `mode: \"review\"` on `POST /api/quiz/question`, and add a 'Review Weak Spots' button + mastery summary badge in the Web UI Quiz tab."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Persist Quiz Attempts & Prioritize Weak Spots (`prep review`) (Priority: P1)

A software engineer completes quiz questions in `prep quiz` or `prep review`. Each evaluated attempt is saved locally with its source note metadata, verdict, missed points, and timestamp. When the engineer runs `prep review [--topic <str>] [--questions <int>]`, the system prioritizes chunks they previously got `Incorrect` first, then `Partially Correct`, then unpracticed chunks, while deprioritizing recently `Correct` chunks (unless `--all` is passed).

**Why this priority**: Focusing study time on weak and unpracticed notes rather than mastered ones is the core spaced-repetition loop.

**Independent Test**: Can be tested independently by seeding a history file with `Incorrect`, `Partially Correct`, `Correct`, and unpracticed chunks, running `prep review`, and verifying that selection order strictly follows `Incorrect` -> `Partially Correct` -> unpracticed (skipping or deprioritizing `Correct` unless `--all` is specified).

**Acceptance Scenarios**:

1. **Given** a study history containing an `Incorrect` chunk, a `Partially Correct` chunk, a `Correct` chunk, and an unpracticed chunk, **When** the engineer runs `prep review --questions 3`, **Then** the `Incorrect`, `Partially Correct`, and unpracticed chunks are selected ahead of the `Correct` chunk.
2. **Given** an engineer completes a question in `prep quiz` or `prep review`, **When** the answer is evaluated, **Then** the attempt (`doc_file`, `rel_path`, `heading`, `verdict`, `missed_points`, `timestamp`) is persisted to the local study history store.
3. **Given** all matching chunks were recently answered `Correct`, **When** the engineer runs `prep review --all`, **Then** all matching chunks remain eligible for review.

---

### User Story 2 - Vault Mastery Statistics (`prep stats`) (Priority: P2)

The engineer runs `prep stats` to inspect their overall interview readiness: total attempts, overall accuracy rate, and per-folder mastered vs. needs-review counts across the vault hierarchy (`01. Intermediate Module`, `02. Advanced Module`, `Mistakes`, `Patterns`, `Revision`, etc.).

**Why this priority**: Clear per-folder mastery visibility helps the engineer decide which module or pattern folder to drill next.

**Independent Test**: Can be tested independently by recording quiz attempts across multiple vault folders and running `prep stats`, verifying that total attempts, accuracy percentage, and per-folder mastered vs. needs-review counts match the recorded history.

**Acceptance Scenarios**:

1. **Given** recorded quiz attempts across multiple vault folders, **When** the engineer runs `prep stats`, **Then** a formatted summary table displays total attempts, accuracy rate, and mastered vs. needs-review counts per top-level vault folder.
2. **Given** an empty or missing study history, **When** the engineer runs `prep stats`, **Then** it gracefully displays `0` attempts and `0.0%` accuracy without crashing.

---

### User Story 3 - Web UI Review Weak Spots & Live Mastery Badge (Priority: P3)

In the local Web UI (`prep web`), quiz evaluations submitted via `POST /api/quiz/evaluate` are automatically persisted to the study history. The **Quiz** tab includes a **Review Weak Spots** button (calling `POST /api/quiz/question` with `mode: "review"`) and a mastery summary badge backed by `GET /api/stats` that updates after each graded answer.

**Why this priority**: Keeping CLI and Web UI study history unified lets the engineer switch seamlessly between terminal and browser practice.

**Independent Test**: Can be tested independently by calling `POST /api/quiz/evaluate`, verifying `GET /api/stats` reflects the new attempt, and calling `POST /api/quiz/question` with `mode: "review"` to confirm weak chunks are prioritized.

**Acceptance Scenarios**:

1. **Given** the Web UI **Quiz** tab, **When** the engineer submits an answer via `POST /api/quiz/evaluate`, **Then** the attempt is saved to `study_history.json` and `GET /api/stats` reflects the updated totals.
2. **Given** recorded weak spots in `study_history.json`, **When** the engineer clicks **Review Weak Spots** (or calls `POST /api/quiz/question` with `{"mode": "review"}`), **Then** a weak or unpracticed chunk is selected for the next question.

---

### Edge Cases

- What happens when `study_history.json` does not exist yet or is empty? History reads return empty records cleanly, `prep stats` reports `0` attempts, and `prep review` treats all indexed chunks as unpracticed.
- What happens when a chunk was previously `Incorrect` and is later answered `Correct`? Its latest verdict (`Correct`) governs its review priority, moving it out of the needs-review bucket into mastered.
- What happens when `prep review` is run with `--topic` matching zero chunks, or before `index.json` exists? It exits with a non-zero status and a clear error message.
- What happens when `study_history.json` is stored in the project root? It MUST be git-ignored so personal study logs are never committed.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST persist each evaluated quiz attempt (`doc_file`, `rel_path`, `heading`, `verdict`, `missed_points`, `timestamp`) to a configurable, git-ignored local study history file (`study_history.json`).
- **FR-002**: System MUST prioritize review chunks using each chunk's latest verdict in strict order: `Incorrect` first, then `Partially Correct`, then unpracticed chunks, deprioritizing `Correct` chunks unless `--all` is passed.
- **FR-003**: System MUST provide `prep review [--topic <str>] [--questions <int>] [--all]` running an interactive active-recall session over prioritized chunks (and recording new attempts).
- **FR-004**: System MUST also record attempts from `prep quiz` and `POST /api/quiz/evaluate` into the study history store.
- **FR-005**: System MUST provide `prep stats` displaying total attempts, overall accuracy rate, and mastered vs. needs-review counts per vault folder.
- **FR-006**: System MUST expose `GET /api/stats` and support `mode: "review"` on `POST /api/quiz/question`, and the Web UI **Quiz** tab MUST include a **Review Weak Spots** button and a live mastery summary badge.
- **FR-007**: All persistence, prioritization, CLI, and Web UI features MUST work offline in `PREP_BUDDY_FAKE=1` mode and be covered by automated tests.

### Key Entities

- **StudyAttempt**: A persisted quiz evaluation record (`doc_file`, `rel_path`, `heading`, `content_hash`, `verdict`, `missed_points`, `timestamp`).
- **FolderStats**: Per-folder summary (`folder`, `attempts`, `correct`, `accuracy`, `mastered`, `needs_review`).

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% of quiz evaluations from `prep quiz`, `prep review`, and `POST /api/quiz/evaluate` are persisted to `study_history.json` with valid timestamps and citations.
- **SC-002**: Review prioritization selects `Incorrect` -> `Partially Correct` -> unpracticed chunks ahead of `Correct` chunks 100% of the time (unless `--all` is passed).
- **SC-003**: `prep stats` and `GET /api/stats` accurately compute total attempts, accuracy percentage, and per-folder mastered vs. needs-review counts.
- **SC-004**: 100% of unit, CLI, and web API tests pass offline with `PREP_BUDDY_FAKE=1`.

## Assumptions

- Top-level vault folder for `prep stats` is derived from the first path segment of `rel_path` (e.g., `01. Intermediate Module`, `02. Advanced Module`, `Mistakes`, `Patterns`, `Revision`, or `(root)` for top-level files).
- A chunk's mastery status is determined by its most recent recorded `verdict` (`Correct` = mastered; `Incorrect` or `Partially Correct` = needs review).
