# HTTP & CLI Contracts: `prep web`

**Feature**: `003-local-web-ui`
**Date**: 2026-12-08

## CLI Command

```text
prep web [--host 127.0.0.1] [--port 8000]
```

Starts `ThreadingHTTPServer` serving the HTML UI at `GET /` and JSON APIs under `/api/*`.

## HTTP Endpoints

- `GET /` -> `200 OK` (`text/html; charset=utf-8`): Self-contained dark-mode UI with Ask, Quiz, and Vault Browser tabs.
- `GET /api/health` -> `200 OK`: `{"status": "ok", "index_loaded": bool, "chunk_count": int}`
- `POST /api/ask` -> `200 OK` (or `400` on empty question, `503` on missing index / upstream error): `WebAskResponse`.
- `POST /api/quiz/question` -> `200 OK` (or `404` if topic matches 0 chunks, `503` on missing index / upstream error): `WebQuizQuestionResponse`.
- `POST /api/quiz/evaluate` -> `200 OK` (or `404` if `chunk_hash` unknown, `503` on missing index / upstream error): `WebQuizEvaluateResponse`.
- `GET /api/vault` -> `200 OK` (or `503` on missing index): `VaultTreeResponse`.
- `GET /api/vault/note?rel_path=<str>` -> `200 OK` (or `404` if note not found, `503` on missing index): `VaultNoteResponse`.
