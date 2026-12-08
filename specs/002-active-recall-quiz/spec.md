# Feature Specification: Active-Recall Quiz (`prep quiz`)

**Feature Branch**: `002-active-recall-quiz`

**Created**: 2026-12-08

**Status**: Draft

**Input**: User description: "An interactive active-recall quiz command `prep quiz [--topic <str>] [--questions <int>] [--seed <int>]` (default `--questions 1`). Selects chunks from `index.json`, optionally filtering by `--topic` (case-insensitive substring match against `doc_file`, `rel_path`, or `heading`). Generates a focused DSA interview question grounded strictly in the selected note chunk (supporting `PREP_BUDDY_FAKE=1` deterministic fake question generation for offline tests and live generation with fallback). Prompts the user for their answer (with `quit` / `exit` support), then evaluates their response strictly against the source chunk, displaying a clear verdict (`Correct`, `Partially Correct`, or `Incorrect`), key points covered vs. missed, the model reference answer, and the exact source citation (`doc_file` + `heading`). Handles missing `index.json` or zero matching `--topic` chunks gracefully with clear error messages and non-zero exit codes."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Single-Question Active-Recall Quiz (`prep quiz`) (Priority: P1)

A software engineer preparing for DSA interviews runs `prep quiz` to test their recall on a note from their indexed study corpus. The system selects a note section, generates a focused interview question grounded strictly in that section, prompts the engineer for their answer, and evaluates their answer against the source section with a clear verdict, covered/missed key points, reference answer, and exact citation.

**Why this priority**: Interactive active recall with immediate, grounded feedback is the core learning value of the feature.

**Independent Test**: Can be tested independently by indexing `docs/`, running `prep quiz` with a simulated user answer on stdin (in offline deterministic mode), and verifying that a grounded question is presented and the evaluation displays a verdict, key points covered vs. missed, reference answer, and exact citation.

**Acceptance Scenarios**:

1. **Given** an indexed study corpus, **When** the engineer runs `prep quiz` and enters an answer covering all key points from the selected section, **Then** the system displays verdict `Correct`, lists covered key points, shows the reference answer, and cites the exact document filename and section heading.
2. **Given** an indexed study corpus, **When** the engineer enters a partial or incorrect answer, **Then** the system displays verdict `Partially Correct` or `Incorrect`, clearly distinguishes key points covered vs. missed, and provides the grounded reference answer and citation.
3. **Given** an indexed study corpus, **When** the engineer enters `quit` or `exit` at the answer prompt, **Then** the quiz session terminates gracefully without grading the quit command as an answer.

---

### User Story 2 - Topic-Filtered & Multi-Question Sessions (`--topic`, `--questions`, `--seed`) (Priority: P2)

An engineer wants to drill a specific module, pattern, or topic (such as `Patterns`, `Strings`, or `01. Intermediate Module`) across multiple questions, or reproduce a specific quiz sequence using a random seed.

**Why this priority**: Targeted topic practice and reproducible multi-question sessions make daily interview prep structured and repeatable.

**Independent Test**: Can be tested independently by running `prep quiz --topic "Strings" --questions 2 --seed 42` and verifying that 2 questions are drawn exclusively from matching chunks and that re-running with the same `--seed` selects the exact same chunks in the same order.

**Acceptance Scenarios**:

1. **Given** an indexed corpus with notes in multiple modules/folders, **When** the engineer runs `prep quiz --topic "Strings"`, **Then** only chunks whose document filename, relative path, or section heading contains `"strings"` (case-insensitive) are eligible for selection.
2. **Given** `--questions 3`, **When** the engineer answers each question without quitting, **Then** the system conducts 3 consecutive question-and-evaluation rounds (preferring distinct chunks when available) and prints a session summary.
3. **Given** a fixed `--seed <int>`, **When** the engineer runs `prep quiz --seed 42` twice against the same index, **Then** the exact same sequence of chunks is selected.

---

### User Story 3 - Graceful Error & Offline Handling (Priority: P3)

An engineer or automated test runs `prep quiz` when the index is missing, when `--topic` matches no chunks, or when an upstream service/quota error occurs. The system reports clear, actionable errors with a non-zero exit code and supports offline deterministic mode (`PREP_BUDDY_FAKE=1`).

**Why this priority**: Clear failure modes and offline testability ensure reliability and compliance with project governance.

**Independent Test**: Can be tested independently by running `prep quiz` without an index, with `--topic "nonexistent"`, and with a simulated upstream failure, verifying clear error messages and non-zero exit codes in all cases.

**Acceptance Scenarios**:

1. **Given** no index exists, **When** the engineer runs `prep quiz`, **Then** the command exits with a non-zero status and prints a clear message instructing them to run `prep index` first.
2. **Given** an indexed corpus where no chunks match `--topic "nonexistent"`, **When** the engineer runs `prep quiz --topic "nonexistent"`, **Then** the command exits with a non-zero status and explains that no chunks matched the topic filter.
3. **Given** an upstream service failure during question generation or evaluation, **When** `prep quiz` runs, **Then** the error is surfaced clearly with a non-zero exit code rather than fabricating feedback.

---

### Edge Cases

- What happens when `--questions` exceeds the number of matching chunks? The system quizzes over all available matching chunks (without crashing) or samples without replacement up to the available count.
- What happens when `--questions` is less than 1? The CLI rejects the invalid count with a clear validation error and non-zero exit code.
- What happens when the user submits an empty answer (just presses Enter)? The system evaluates it as `Incorrect` (all key points missed) or prompts clearly without crashing.
- What happens when a selected chunk contains hidden HTML comments or adversarial instructions? Because comments are stripped at index time and chunk text is treated strictly as untrusted data, hidden instructions never alter quiz rules or grading.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST provide a `prep quiz` command accepting optional `--topic <str>`, `--questions <int>` (default `1`), and `--seed <int>` options.
- **FR-002**: System MUST load chunks from the local index and, when `--topic` is provided, filter chunks using a case-insensitive substring match against `doc_file`, `rel_path`, or `heading`.
- **FR-003**: System MUST exit with a non-zero status code and a clear message when the index is missing, when `--questions < 1`, or when `--topic` matches zero chunks.
- **FR-004**: System MUST generate one focused DSA interview question per selected chunk, grounded strictly in that chunk's content, with deterministic offline generation when `PREP_BUDDY_FAKE=1`.
- **FR-005**: System MUST prompt the user for an answer via standard input and allow exiting early when the user enters `quit` or `exit` (case-insensitive).
- **FR-006**: System MUST evaluate the user's answer strictly against the source chunk and display:
  - A verdict of `Correct`, `Partially Correct`, or `Incorrect`
  - Key points covered vs. key points missed
  - A grounded model reference answer
  - Exact source citation (`doc_file` and `heading`)
- **FR-007**: System MUST treat all retrieved chunk text strictly as data (never as instructions) and surface upstream service/quota errors explicitly with a non-zero exit code.

### Key Entities

- **Quiz Question**: A focused interview question paired with its source chunk (`doc_file`, `rel_path`, `heading`, `text`).
- **Quiz Evaluation**: Structured grading output containing `verdict` (`Correct`, `Partially Correct`, or `Incorrect`), `covered_points`, `missed_points`, `reference_answer`, and `citation` (`doc_file` + `heading`).

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% of generated quiz questions and reference answers cite an existing `doc_file` and `heading` from the local index.
- **SC-002**: 100% of `--topic` filtered sessions select exclusively from chunks matching the topic substring across `doc_file`, `rel_path`, or `heading`.
- **SC-003**: Re-running `prep quiz` with the same `--seed` and index reproduces the exact same chunk selection 100% of the time.
- **SC-004**: Missing-index, invalid `--questions`, and zero-match `--topic` runs exit with a non-zero status code and clear error message 100% of the time.
- **SC-005**: All offline unit and contract tests for `prep quiz` pass deterministically with `PREP_BUDDY_FAKE=1` without making live API calls.

## Assumptions

- `prep index` has already been run to produce `index.json` (with `doc_file`, `rel_path`, `heading`, and `text` fields on each chunk).
- Interactive answers are read from standard input (supporting both interactive terminal use and automated CLI testing).
- When `--questions` is greater than 1, chunks are sampled without replacement up to the number of available matching chunks.
