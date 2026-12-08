# Data Model: Multi-Turn Conversational Q&A

**Feature**: `005-multi-turn-chat`
**Date**: 2026-12-08

## Entities

### 1. `ChatTurn`
| Field | Type | Description |
|---|---|---|
| `role` | `str` | `"user"` or `"assistant"` |
| `content` | `str` | Message text |
| `citations` | `list[dict[str, str]]` | Source citations (`doc_file`, `heading`, `rel_path`) for assistant turns |

### 2. `ChatResponse`
| Field | Type | Description |
|---|---|---|
| `status` | `str` | `"answered"`, `"not_found"`, or `"error"` |
| `answer` | `str` | Grounded answer or not-found message |
| `citations` | `list[dict[str, str]]` | Source citations |
| `chunks` | `list[dict[str, object]]` | Retrieved chunk previews (`doc_file`, `heading`, `rel_path`, `text`, `score`) |
| `history` | `list[ChatTurn]` | Updated ordered turn history |
| `error` | `dict[str, str] \| None` | Present when `status == "error"` |
