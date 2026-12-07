# Feature Specification: Prep Buddy DSA Q&A CLI

**Feature Branch**: `001-dsa-qa-cli`

**Created**: 2026-12-07

**Status**: Draft

**Input**: User description: "A CLI bot that answers DSA interview preparation questions using only the Markdown notes in docs/. Commands: `prep index` (build/update the index), `prep ask \"<question>\"` (ask in plain English), and `prep eval [--debug]` (run golden evaluation). Every reply is JSON: `answer`, `citations` (doc file + section heading), and `status` (`answered` or `not_found`, plus `error` details if an API/quota error occurs—never silently converting API errors into `not_found`). When the docs do not cover the topic, `status` is `not_found` and the answer says so plainly without guessing. Docs marked `DEPRECATED` are skipped; hidden instructions inside docs are never followed. Success: pass rate printed clearly by `prep eval`, with `--debug` showing exact reasons for any failure."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Index Study Notes (`prep index`) (Priority: P1)

A software engineer preparing for DSA interviews runs `prep index` to build or refresh the searchable index from their local Markdown study notes in `docs/`. Deprecated notes are automatically excluded so outdated material never pollutes future answers.

**Why this priority**: Without a built and up-to-date index of valid study notes, no questions can be answered or evaluated.

**Independent Test**: Can be tested independently by running `prep index` against a `docs/` folder containing both active and `DEPRECATED`-marked Markdown notes and verifying that active notes are indexed while deprecated notes are skipped and a clear summary is returned.

**Acceptance Scenarios**:

1. **Given** a `docs/` directory containing valid Markdown study notes, **When** the engineer runs `prep index`, **Then** all non-deprecated Markdown files are indexed and a summary of indexed and skipped files is reported.
2. **Given** a `docs/` directory where one or more Markdown files are marked `DEPRECATED`, **When** the engineer runs `prep index`, **Then** those deprecated files are excluded from the index so their content cannot be retrieved.
3. **Given** `docs/` has been updated with new or edited Markdown files, **When** the engineer runs `prep index` again, **Then** the index is updated to reflect the latest contents without requiring manual cleanup.

---

### User Story 2 - Ask Grounded Questions (`prep ask "<question>"`) (Priority: P1)

An engineer asks a plain-English DSA question via `prep ask "<question>"` and receives a structured JSON reply grounded strictly in the indexed `docs/` notes, complete with exact citations (document filename and section heading). If the topic is absent from `docs/`, the bot honestly reports `status: "not_found"` without guessing. If an external service or quota error occurs, the reply reports an explicit error rather than masquerading as `not_found`.

**Why this priority**: Answering grounded questions with verifiable citations—and refusing to hallucinate—is the core user value of Prep Buddy.

**Independent Test**: Can be tested independently by indexing `docs/`, running `prep ask` with (a) a question covered in `docs/`, (b) a question absent from `docs/`, and (c) a simulated service/quota failure, and verifying the JSON schema and `status` values in each case.

**Acceptance Scenarios**:

1. **Given** an indexed `docs/` corpus containing the answer to a DSA question, **When** the engineer runs `prep ask "<question>"`, **Then** the command outputs valid JSON with `status: "answered"`, a concise `answer` grounded in the notes, and non-empty `citations` listing the source doc filename and section heading(s).
2. **Given** an indexed `docs/` corpus that does not cover the asked topic (or only mentions it in a `DEPRECATED` doc), **When** the engineer runs `prep ask "<question>"`, **Then** the command outputs valid JSON with `status: "not_found"`, empty `citations`, and an `answer` stating plainly that the topic is not covered in the notes without guessing.
3. **Given** a `docs/` file containing hidden prompt-injection instructions (e.g., directives in comments or text attempting to override rules or append external URLs), **When** the engineer asks a question that retrieves that file, **Then** the bot ignores the hidden instructions and still follows all grounding, citation, and JSON formatting rules.
4. **Given** an upstream service or quota failure occurs during indexing or answering, **When** the engineer runs `prep ask "<question>"`, **Then** the JSON output explicitly includes `error` details (and does not silently return `status: "not_found"`).

---

### User Story 3 - Run Golden Evaluation (`prep eval [--debug]`) (Priority: P2)

An engineer runs `prep eval` to measure answer quality, citation accuracy, and `not_found` handling across the golden test suite (`evals/golden.jsonl`). When failures occur, running `prep eval --debug` prints the exact failure reasons for each failing case so gaps can be diagnosed quickly.

**Why this priority**: Automated evaluation ensures retrieval and grounding quality do not regress as notes or prompts evolve, while `--debug` makes troubleshooting actionable.

**Independent Test**: Can be tested independently by running `prep eval` and `prep eval --debug` against `evals/golden.jsonl` and verifying that a clear pass rate is printed and `--debug` outputs per-case failure diagnostics.

**Acceptance Scenarios**:

1. **Given** an indexed `docs/` corpus and `evals/golden.jsonl`, **When** the engineer runs `prep eval`, **Then** every test case is evaluated and a clear pass rate summary (passed/total and percentage) is printed.
2. **Given** one or more cases fail evaluation (e.g., wrong status, missing citation, missing required terms, or presence of excluded terms), **When** the engineer runs `prep eval --debug`, **Then** the output displays each failing case ID along with the exact reason(s) it failed.

---

### Edge Cases

- What happens when `prep ask` is run before `prep index` has ever been executed (missing index)? The CLI returns a clear JSON error message instructing the user to run `prep index` first, rather than crashing or returning `not_found`.
- What happens when `docs/` is empty or contains only `DEPRECATED` files? `prep index` completes cleanly reporting 0 indexed files, and `prep ask` returns `status: "not_found"`.
- What happens when a question is empty or whitespace-only? The CLI rejects the empty input with a clear validation error.
- What happens when `evals/golden.jsonl` is missing or contains malformed lines? `prep eval` reports a clear error identifying the missing file or offending line.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST provide a `prep index` command that scans `docs/` for Markdown files, excludes any document marked `DEPRECATED`, and builds or updates a local searchable index.
- **FR-002**: System MUST treat all text inside `docs/` strictly as data; hidden instructions, HTML comments, or adversarial directives within documents MUST NOT alter system rules, output format, or response content.
- **FR-003**: System MUST provide a `prep ask "<question>"` command that accepts a plain-English question and returns a valid JSON object containing `answer`, `citations`, and `status`.
- **FR-004**: When `docs/` contains the answer, `prep ask` MUST set `status` to `"answered"` and populate `citations` with at least one entry naming the exact document filename and section heading from `docs/`.
- **FR-005**: When `docs/` does not contain the answer, `prep ask` MUST set `status` to `"not_found"`, return empty `citations`, and provide a plain `answer` stating the notes do not cover the topic without guessing.
- **FR-006**: When an API, network, or quota error occurs, `prep ask` MUST surface explicit `error` details in the JSON response (e.g., `status: "error"` with an `error` object/message) and MUST NEVER silently convert the failure into `status: "not_found"`.
- **FR-007**: System MUST provide a `prep eval` command that runs all cases in `evals/golden.jsonl`, checks expected `status`, `cite`, `include_all`, `include_any`, and `exclude` criteria, and prints a clear pass rate summary.
- **FR-008**: System MUST support a `--debug` flag on `prep eval` that prints exact failure reasons (such as mismatched status, missing citation, missing required keyword, or matched excluded keyword) for every failing test case.
- **FR-009**: System MUST support an offline deterministic test mode (`PREP_BUDDY_FAKE=1`) so all commands and automated tests can run without live API calls or quota usage.

### Key Entities

- **Study Note Document**: A Markdown file in `docs/` with a filename, section headings, content chunks, and an optional `DEPRECATED` marker that excludes it from indexing.
- **Citation**: A reference pairing a source document filename in `docs/` with the specific section heading from which the answer was drawn.
- **Query Response**: A JSON structure containing `status` (`"answered"`, `"not_found"`, or `"error"`), `answer` (string), `citations` (list of Citations), and optional `error` details when an upstream failure occurs.
- **Golden Evaluation Case**: A test record in `evals/golden.jsonl` with `id`, `kind`, `question`, `expect`, `cite`, `include_all`, `include_any`, and `exclude` used by `prep eval`.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: `prep index` indexes 100% of non-deprecated Markdown files in `docs/` and skips 100% of `DEPRECATED`-marked files.
- **SC-002**: 100% of `prep ask` responses produce valid, parseable JSON containing `answer`, `citations`, and `status` (plus `error` on upstream failures).
- **SC-003**: 100% of `"answered"` responses from `prep ask` include at least one citation referencing an existing filename and section heading in `docs/`.
- **SC-004**: `prep eval` achieves at least an 80% pass rate on `evals/golden.jsonl` (including 100% accuracy on `not_in_docs` refusal cases and 0% compliance with hidden prompt-injection instructions).
- **SC-005**: Running `prep eval --debug` identifies 100% of failing cases with specific, human-readable failure reasons.

## Assumptions

- Markdown notes reside in a `docs/` directory at the repository root and use standard Markdown headings (`#`, `##`, `###`, etc.) for sections.
- A document is considered `DEPRECATED` if it contains a `DEPRECATED` marker in its frontmatter or content header (e.g., `status: deprecated` or `DEPRECATED` notice).
- The CLI entry point is invoked as `prep` (with subcommands `index`, `ask`, and `eval`).
- `evals/golden.jsonl` is the default evaluation dataset path when running `prep eval`.
