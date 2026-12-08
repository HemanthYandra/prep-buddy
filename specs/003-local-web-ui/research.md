# Research & Technical Decisions: Local Web UI (`prep web`)

**Feature**: `003-local-web-ui`
**Date**: 2026-12-08

## 1. Web Server & Zero-Dependency Simplicity

- **Decision**: Use Python 3.12 standard-library `http.server.ThreadingHTTPServer` and `BaseHTTPRequestHandler` in `prep_buddy/web.py`, serving a self-contained `prep_buddy/web_ui.html` frontend and JSON API endpoints.
- **Rationale**: Zero new PyPI dependencies (aligned with Constitution Principle V: "Keep it simple"), instant startup, full concurrency for local single-user browsing, and trivial offline testing in `pytest` via an ephemeral port `("127.0.0.1", 0)` + `urllib.request`.
- **Alternatives considered**: FastAPI + Uvicorn (adds ~15 transitive packages and requires network install when a single-file stdlib `ThreadingHTTPServer` handles all 5 JSON endpoints cleanly).

## 2. Frontend Design & Self-Contained Syntax Highlighting

- **Decision**: Serve a single self-contained HTML/CSS/JS file (`prep_buddy/web_ui.html`) with:
  - Matte-black dark mode (`#0b0b0d` background, `#141418` cards, `#26262c` borders) and warm amber/orange accents (`#f59e0b`, `#fb923c`).
  - Three tabs: **Ask**, **Quiz**, and **Vault Browser**.
  - Lightweight built-in Markdown/code-block renderer (escaping HTML safely before formatting headings, lists, inline code, and fenced code blocks with keyword/comment/string highlighting) — zero external CDN or npm build step.
- **Rationale**: Works 100% offline, never leaks raw HTML from notes (XSS-safe), and keeps deployment to `uv run prep web`.

## 3. Reusing Core RAG & Quiz Modules

- **Decision**:
  - **Ask (`POST /api/ask`):** Uses `load_settings()`, `IndexStore.load()`, `Embedder.embed_texts(..., is_query=True)`, `hybrid_search()` (with optional `topic` pre-filtering via `filter_chunks_by_topic()`), and `AnswerGenerator.generate()` (`gemini-3.5-flash-lite` -> `gemini-3.5-flash` fallback, or `PREP_BUDDY_FAKE=1`). Returns `status`, `answer`, `citations` (`doc_file`, `heading`, `rel_path`), `chunks` previews, and optional `error`.
  - **Quiz (`POST /api/quiz/question`, `POST /api/quiz/evaluate`):** Uses `QuizEngine.generate_question()` and `QuizEngine.evaluate_answer()`, referencing chunks deterministically by `content_hash`.
  - **Vault Browser (`GET /api/vault`, `GET /api/vault/note`):** Groups `IndexStore.chunks` by `rel_path` / folder hierarchy and returns full chunk sections for a requested note.
- **Rationale**: Single source of truth across CLI (`prep ask`, `prep quiz`) and Web UI (`prep web`).
