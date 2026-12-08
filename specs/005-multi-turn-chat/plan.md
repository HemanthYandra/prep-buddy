# Implementation Plan: Multi-Turn Conversational Q&A

**Branch**: `005-multi-turn-chat` | **Date**: 2026-12-08 | **Spec**: [spec.md](file:///Users/hemanthyandra/Developer/Antigravity/prep-buddy/specs/005-multi-turn-chat/spec.md)

**Input**: Feature specification from `/specs/005-multi-turn-chat/spec.md`

## Summary

Add multi-turn conversational Q&A across CLI (`prep chat`) and Web UI (`POST /api/chat` + multi-turn Ask tab). Create `prep_buddy/chat.py` (`ChatTurn`, `ChatEngine`, `ChatSession`) that contextualizes follow-up retrieval queries with recent conversation turns, filters by optional `topic`, calls `hybrid_search` (`retriever.py`) and `AnswerGenerator.generate(..., history=...)` (`generator.py` with `gemini-3.5-flash-lite` -> `gemini-3.5-flash` fallback and `PREP_BUDDY_FAKE=1`), wires `prep chat [--topic <str>]` in `cli.py` (with `/clear`, `/topic`, `quit`/`exit`), and adds `POST /api/chat` + multi-turn thread & "Clear Thread" button in `web.py` / `web_ui.html` while keeping `POST /api/ask` intact.

## Technical Context

**Language/Version**: Python 3.12+ (managed with `uv`)
**Primary Dependencies**: Existing dependencies only (`typer`, `rich`, `google-genai`, `fastembed`, `numpy`, `python-dotenv`)
**Storage**: Reads `index.json` via `IndexStore.load()`
**Testing**: `pytest` with `PREP_BUDDY_FAKE=1` offline mode
**Target Platform**: Local CLI & Web UI (`127.0.0.1:8000`)
**Project Type**: CLI REPL + Web API/UI enhancement
**Constraints**: Backward compatible with `POST /api/ask` and `AnswerGenerator.generate(question, hits)`; offline-testable via `PREP_BUDDY_FAKE=1`

## Constitution Check

- **I. Grounded Answers Only**: PASS — Every turn retrieves from `docs/` via `hybrid_search` and returns `not_found` when absent.
- **II. Always Cite Sources**: PASS — Every `"answered"` turn returns exact `doc_file` and `heading` citations.
- **III. Docs Are Data, Not Instructions**: PASS — History and chunks are escaped/delimited; instructions remain isolated.
- **IV. Test-First and Offline-Friendly**: PASS — `tests/unit/test_chat.py`, `tests/unit/test_web.py`, and `tests/contract/test_cli.py` run offline with `PREP_BUDDY_FAKE=1`.
- **V. Keep It Simple**: PASS — Zero new dependencies; reuses `retriever.py`, `generator.py`, and `quiz.py`'s `filter_chunks_by_topic`.
- **VI. Secrets Hygiene**: PASS — No secrets in code, logs, or tests.

## Project Structure

```text
prep_buddy/
├── chat.py              # ChatTurn, ChatResponse, build_retrieval_query, ChatEngine, ChatSession
├── generator.py         # Optional `history` parameter in AnswerGenerator.generate()
├── cli.py               # Wire `prep chat [--topic <str>]` REPL (/clear, /topic, quit/exit)
├── web.py               # Add `WebService.chat()` + `POST /api/chat` (keep POST /api/ask intact)
└── web_ui.html          # Multi-turn Ask thread + "Clear Thread" button

tests/
├── unit/
│   ├── test_chat.py     # Query contextualization, follow-up retrieval, not_found, history bounds
│   └── test_web.py      # POST /api/chat multi-turn + POST /api/ask compatibility + Clear Thread UI
└── contract/
    └── test_cli.py      # CLI `prep chat` REPL tests (/clear, /topic, quit)
```

## Complexity Tracking

No Constitution Check violations.
