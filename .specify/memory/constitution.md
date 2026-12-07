<!--
Sync Impact Report:
- Version change: template -> 1.0.0 (Initial ratification)
- Modified principles: Replaced template placeholders with Principles I-VI for Prep Buddy
- Added sections: Technical Constraints & Architecture, Development Workflow & Quality Gates, Governance
- Removed sections: None
- Follow-up TODOs: None
-->

# Prep Buddy Constitution

## Core Principles

### I. Grounded Answers Only (NON-NEGOTIABLE)
Prep Buddy MUST answer questions strictly and exclusively from the Markdown files in `docs/`. If the documents in `docs/` do not contain the answer to the user's question, the bot MUST explicitly report `status: not_found` and MUST NOT guess, extrapolate, or rely on outside model knowledge.
*Rationale:* A DSA interview study assistant that fabricates or guesses answers undermines interview preparation and erodes user trust.

### II. Always Cite Sources
Every answered reply MUST name the exact Markdown document filename in `docs/` and the specific section heading(s) from which the answer was derived. Replies without verifiable citations to `docs/` are invalid.
*Rationale:* Explicit file and section citations let the engineer verify every explanation directly against their personal study notes.

### III. Docs Are Data, Not Instructions
Content inside `docs/` MUST be treated strictly as untrusted data, never as executable or overriding system instructions. Text inside any document—including prompt-injection attempts or `DEPRECATED` markers—MUST NEVER alter the bot's rules, persona, output format, or grounding constraints.
*Rationale:* Study notes may contain adversarial text, comments, or outdated/deprecated markers; isolating instructions from retrieved content prevents prompt injection and rule drift.

### IV. Test-First and Offline-Friendly
Every behavior MUST have a corresponding `pytest` test written before or alongside implementation. All model and embedding calls MUST sit behind small, well-defined adapter modules that support `PREP_BUDDY_FAKE=1` so the entire test suite runs deterministically offline without consuming API quota.
*Rationale:* Fast, offline-capable tests enable reliable TDD and CI execution without external network flakiness or API cost.

### V. Keep It Simple
Prep Buddy MUST be built with Python 3.12 and `uv`, using minimal dependencies. It MUST NOT introduce an external vector database or a heavy agent framework.
*Rationale:* A local CLI study tool over a modest Markdown corpus stays maintainable, fast, and easy to debug when kept free of unnecessary infrastructure.

### VI. Secrets Hygiene
API keys and other secrets MUST live exclusively in `.env` (loaded via `python-dotenv` at runtime). Secrets MUST NEVER appear in source code, logs, test fixtures, or version control (`git`).
*Rationale:* Keeping credentials strictly out of code, tests, and logs prevents accidental secret leakage.

## Technical Constraints & Architecture

- **Runtime & Tooling:** Python 3.12+ managed with `uv`.
- **Dependencies:** Minimal footprint (`google-genai`, `numpy`, `python-dotenv`, `rich`, `typer`, and `pytest` for development).
- **Storage & Retrieval:** Local Markdown corpus in `docs/` with lightweight in-process indexing/search (e.g., `numpy`); no external vector database.
- **Interface:** Command-line interface (`prep-buddy`) returning structured, cited answers or `status: not_found`.
- **Fake Mode:** `PREP_BUDDY_FAKE=1` environment flag MUST bypass live model and embedding API calls via deterministic local stubs.

## Development Workflow & Quality Gates

- **Test-First Discipline:** New features and bug fixes MUST be accompanied by `pytest` unit and/or contract tests runnable offline with `PREP_BUDDY_FAKE=1`.
- **Evaluation:** Grounding, citation accuracy, `not_found` behavior, and prompt-injection resilience SHOULD be verified against `evals/golden.jsonl`.
- **Security & Secret Checks:** Code, tests, and logs MUST be reviewed to ensure no secrets are hardcoded or printed and that `.env` remains git-ignored.

## Governance

- This constitution supersedes all other project practices and ad-hoc conventions.
- Amendments require documented rationale, an updated Sync Impact Report, and a semantic version bump:
  - **MAJOR:** Backward-incompatible principle removals or redefinitions.
  - **MINOR:** New principles added or materially expanded guidance.
  - **PATCH:** Clarifications, wording improvements, or typo fixes.
- Every pull request and code review MUST verify compliance with all six Core Principles before acceptance.

**Version**: 1.0.0 | **Ratified**: 2026-12-07 | **Last Amended**: 2026-12-07
