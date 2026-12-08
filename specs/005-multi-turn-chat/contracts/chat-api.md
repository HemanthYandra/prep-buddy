# CLI & HTTP Contracts: Multi-Turn Chat

**Feature**: `005-multi-turn-chat`
**Date**: 2026-12-08

## CLI: `prep chat [--topic <str>]`

Interactive REPL commands:
- `<question>`: Runs `ChatSession.send(question)` and prints grounded answer + citations with Rich.
- `/clear`: Clears `ChatSession.history` and prints confirmation.
- `/topic <str>`: Sets `active_topic` filter; `/topic` with no argument clears the topic filter.
- `quit` or `exit`: Exits cleanly with code `0`.

## HTTP: `POST /api/chat`

- **Request**: `{"message": str, "history": list[{"role": str, "content": str}], "topic": str | None}`
- **Response (`200 OK`)**:
  `{"status": "answered" | "not_found", "answer": str, "citations": [...], "chunks": [...], "history": [...]}`
- **Error (`400` / `404` / `502` / `503`)**:
  `{"status": "error", "error": {"type": str, "message": str}}`
