# Data Model: Local Web UI (`prep web`)

**Feature**: `003-local-web-ui`
**Date**: 2026-12-08

## API & Domain Payloads

### 1. `WebAskRequest` / `WebAskResponse`
- **Request (`POST /api/ask`)**: `{"question": str, "topic": str | None}`
- **Response**:
  - `status`: `"answered" | "not_found" | "error"`
  - `answer`: `str`
  - `citations`: `list[{"doc_file": str, "heading": str, "rel_path": str}]`
  - `chunks`: `list[{"doc_file": str, "heading": str, "rel_path": str, "text": str, "score": float}]`
  - `error`: `{"type": str, "message": str} | None`

### 2. `WebQuizQuestionRequest` / `WebQuizQuestionResponse`
- **Request (`POST /api/quiz/question`)**: `{"topic": str | None, "seed": int | None}`
- **Response**: `{"chunk_hash": str, "question": str, "doc_file": str, "heading": str, "rel_path": str}`

### 3. `WebQuizEvaluateRequest` / `WebQuizEvaluateResponse`
- **Request (`POST /api/quiz/evaluate`)**: `{"chunk_hash": str, "question": str, "user_answer": str}`
- **Response**: `{"verdict": str, "covered_points": list[str], "missed_points": list[str], "reference_answer": str, "doc_file": str, "heading": str, "rel_path": str}`

### 4. `VaultTreeResponse` / `VaultNoteResponse`
- **Vault Tree (`GET /api/vault`)**: `{"notes": list[{"doc_file": str, "rel_path": str, "folder": str, "chunk_count": int}]}`
- **Vault Note (`GET /api/vault/note?rel_path=...`)**: `{"doc_file": str, "rel_path": str, "chunks": list[{"heading": str, "text": str, "content_hash": str}]}`
