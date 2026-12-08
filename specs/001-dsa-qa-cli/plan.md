# Implementation Plan: Prep Buddy DSA Q&A CLI

**Branch**: `001-dsa-qa-cli` | **Date**: 2026-12-07 | **Spec**: [spec.md](file:///Users/hemanthyandra/Developer/Antigravity/prep-buddy/specs/001-dsa-qa-cli/spec.md)

**Input**: Feature specification from `/specs/001-dsa-qa-cli/spec.md`

## Summary

Prep Buddy is a Python 3.12 CLI bot (`prep`) built with `uv`, `typer`, `rich`, `numpy`, `python-dotenv`, and `google-genai` that answers DSA interview questions strictly from local Markdown notes in `docs/`. It chunks non-deprecated Markdown files by headings (stripping HTML comments), embeds and caches vectors by content hash (`embed_cache.json` + `index.json`), retrieves top-k chunks via `numpy` cosine similarity with a minimum threshold gate, and generates structured JSON replies (`status`, `answer`, `citations`, plus `error` on upstream failures) using `gemini-3.5-flash-lite` (or deterministic offline fakes when `PREP_BUDDY_FAKE=1`).

## Technical Context

**Language/Version**: Python 3.12+ (managed with `uv`)
**Primary Dependencies**: `typer`, `rich`, `google-genai`, `fastembed`, `numpy`, `python-dotenv`
**Storage**: Local JSON files (`index.json` for chunks + vectors, `embed_cache.json` for content-hashed embeddings)
**Testing**: `pytest` with `PREP_BUDDY_FAKE=1` offline fakes and mocks
**Target Platform**: Local CLI (macOS / Linux)
**Project Type**: CLI application (`prep = "prep_buddy.cli:app"` in `pyproject.toml`)
**Performance Goals**: Instant local cosine search (<50 ms over ~100 Markdown files); content-hash caching skips redundant embedding calls
**Constraints**: Offline-testable via `PREP_BUDDY_FAKE=1`; no external vector database or heavy agent framework; secrets only in `.env`
**Scale/Scope**: ~100 Markdown study notes in `docs/`, ~15+ golden cases in `evals/golden.jsonl`

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **I. Grounded Answers Only (NON-NEGOTIABLE)**: PASS — Cosine similarity threshold gate returns `status: "not_found"` without calling the LLM when no chunk meets threshold; LLM system prompt restricts answers to retrieved chunks.
- **II. Always Cite Sources**: PASS — Chunks retain `(doc_file, heading)`; `"answered"` JSON requires non-empty `citations` naming doc file and section heading.
- **III. Docs Are Data, Not Instructions**: PASS — `DEPRECATED` files are skipped during indexing; HTML comments are stripped; retrieved chunks are passed as delimited data (`<doc_chunk>`) with strict system instructions.
- **IV. Test-First and Offline-Friendly**: PASS — `prep_buddy/embeddings.py` and `prep_buddy/generator.py` sit behind small adapter interfaces supporting `PREP_BUDDY_FAKE=1`; every module has `pytest` unit/contract tests.
- **V. Keep It Simple**: PASS — Uses only Python 3.12, `uv`, and the 5 existing dependencies in `pyproject.toml` (`google-genai`, `numpy`, `python-dotenv`, `rich`, `typer`); no external vector DB or agent framework.
- **VI. Secrets Hygiene**: PASS — `python-dotenv` loads `.env` at runtime; `.env` is git-ignored; tests use `PREP_BUDDY_FAKE=1` and never contain real keys.

*Post-Design Re-Check*: All Phase 1 artifacts (`data-model.md`, `contracts/cli-schema.md`, `quickstart.md`) preserve all six principles with zero violations.

## Project Structure

### Documentation (this feature)

```text
specs/001-dsa-qa-cli/
├── plan.md              # This file (/speckit-plan command output)
├── research.md          # Phase 0 output (/speckit-plan command)
├── data-model.md        # Phase 1 output (/speckit-plan command)
├── quickstart.md        # Phase 1 output (/speckit-plan command)
├── contracts/           # Phase 1 output (/speckit-plan command)
│   └── cli-schema.md
└── tasks.md             # Phase 2 output (/speckit-tasks command - NOT created by /speckit-plan)
```

### Source Code (repository root)

```text
prep_buddy/
├── __init__.py
├── config.py            # Settings loaded from .env via python-dotenv
├── chunker.py           # Markdown parsing, DEPRECATED skip, HTML comment strip, heading split
├── embeddings.py        # fastembed (BAAI/bge-small-en-v1.5) or google-genai (gemini-embedding-001) + PREP_BUDDY_FAKE=1 + embed_cache.json
├── search.py            # index.json load/save + numpy cosine similarity
├── retriever.py         # Hybrid cosine + IDF/filename boost + small-file sibling expansion (top_k=10, threshold=0.25)
├── generator.py         # google-genai gemini-3.5-flash-lite (503/429/404 fallback to gemini-3.5-flash) + plain-text Big-O + fake mode
├── evaluator.py         # Golden eval runner for evals/golden.jsonl + --debug diagnostics
└── cli.py               # Typer + Rich CLI (prep index, prep ask, prep eval)

tests/
├── unit/
│   ├── test_config.py
│   ├── test_chunker.py
│   ├── test_embeddings.py
│   ├── test_search.py
│   ├── test_generator.py
│   └── test_evaluator.py
└── contract/
    └── test_cli.py
```

**Structure Decision**: Single Python package `prep_buddy/` at repository root matching `pyproject.toml`, with `tests/unit/` and `tests/contract/` directories already present in the repository.

## Complexity Tracking

No Constitution Check violations.
