# Data Model: Multi-Session Isolated Chats & Editorial Dark UI

**Feature**: `007-multi-chat-claude-ui`
**Date**: 2026-12-08

## Frontend Thread State (`localStorage`)

### `ChatThread`
| Field | Type | Description |
|---|---|---|
| `id` | `str` | Unique thread identifier |
| `title` | `str` | Auto-generated from first user prompt (editable via rename) |
| `topic` | `str \| null` | Optional module/topic filter scoped to this thread |
| `history` | `list[dict]` | Ordered turns (`role`, `content`, `citations`, `chunks`, `status`) |
| `updated_at` | `str` | ISO-8601 timestamp of last update |

### `ChatStore`
| Field | Type | Description |
|---|---|---|
| `threads` | `list[ChatThread]` | Saved chat threads |
| `activeThreadId` | `str` | Currently selected thread ID |
