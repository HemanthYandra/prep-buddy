# Implementation Plan: Local Web UI (`prep web`)

**Branch**: `003-local-web-ui` | **Date**: 2026-12-08 | **Spec**: [spec.md](file:///Users/hemanthyandra/Developer/Antigravity/prep-buddy/specs/003-local-web-ui/spec.md)

**Input**: Feature specification from `/specs/003-local-web-ui/spec.md`

## Summary

Add a local web UI command (`prep web [--host 127.0.0.1] [--port 8000]`) using Python 3.12's standard-library `ThreadingHTTPServer` (`prep_buddy/web.py`) serving a self-contained matte-black / warm-amber HTML/CSS/JS frontend (`prep_buddy/web_ui.html`) with built-in syntax highlighting and three tabs (**Ask**, **Quiz**, **Vault Browser**). Reuses `prep_buddy/config.py`, `prep_buddy/search.py` (`IndexStore`), `prep_buddy/retriever.py` (`hybrid_search`), `prep_buddy/generator.py` (`AnswerGenerator` with `gemini-3.5-flash-lite` -> `gemini-3.5-flash` fallback), and `prep_buddy/quiz.py` (`QuizEngine`), with zero new external dependencies.

## Technical Context

**Language/Version**: Python 3.12+ (managed with `uv`)
**Primary Dependencies**: Existing dependencies only (`typer`, `rich`, `google-genai`, `fastembed`, `numpy`, `python-dotenv`) + stdlib `http.server.ThreadingHTTPServer`
**Storage**: Reads `index.json` via `IndexStore.load()`
**Testing**: `pytest` with `PREP_BUDDY_FAKE=1` offline mode and live ephemeral `ThreadingHTTPServer` (`127.0.0.1:0`) requests
**Target Platform**: Local browser (`127.0.0.1:8000` default)
**Project Type**: Local web server + static HTML/CSS/JS UI integrated into `prep` CLI
**Constraints**: Zero external CDN dependencies, zero new PyPI dependencies, offline-testable via `PREP_BUDDY_FAKE=1`

## Constitution Check

- **I. Grounded Answers Only (NON-NEGOTIABLE)**: PASS — `POST /api/ask` and `POST /api/quiz/*` delegate strictly to `hybrid_search`, `AnswerGenerator`, and `QuizEngine`.
- **II. Always Cite Sources**: PASS — Ask citations (`doc_file`, `heading`, `rel_path`) and Quiz citations (`doc_file`, `heading`) are always returned and rendered.
- **III. Docs Are Data, Not Instructions**: PASS — Chunk text is HTML-escaped in the frontend renderer and `<doc_chunk>`-escaped in prompts.
- **IV. Test-First and Offline-Friendly**: PASS — `tests/unit/test_web.py` and `tests/contract/test_cli.py` run offline with `PREP_BUDDY_FAKE=1`.
- **V. Keep It Simple**: PASS — Stdlib `ThreadingHTTPServer` + single self-contained `web_ui.html` avoids extra frameworks or build toolchains.
- **VI. Secrets Hygiene**: PASS — Secrets stay in `.env`; never exposed to browser JS or API responses.

## Project Structure

### Documentation (this feature)

```text
specs/003-local-web-ui/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── http-api.md
└── tasks.md
```

### Source Code (repository root)

```text
prep_buddy/
├── web.py               # WebService + ThreadingHTTPServer JSON API + static UI handler
├── web_ui.html          # Matte-black + amber/orange dark-mode UI (Ask, Quiz, Vault Browser)
└── cli.py               # Wire `prep web [--host] [--port]`

tests/
├── unit/
│   └── test_web.py      # API & HTTP server tests (Ask, Quiz, Vault Browser, errors, HTML UI)
└── contract/
    └── test_cli.py      # CLI `prep web --help` / server startup contract test
```

**Structure Decision**: Stdlib `ThreadingHTTPServer` in `prep_buddy/web.py` paired with `prep_buddy/web_ui.html` (included in package data via `pyproject.toml` if needed, or read relative to `Path(__file__).parent`) and wired into `prep_buddy/cli.py`.

## Complexity Tracking

No Constitution Check violations.
