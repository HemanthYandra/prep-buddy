# CLI & HTTP Contracts: Incremental Indexing

**Feature**: `004-incremental-index`
**Date**: 2026-12-08

## CLI: `prep index [--changed]`

- `prep index`: Full re-index of `docs/`, saving `file_meta` to `index.json` and printing summary including `added`, `modified`, `removed`, `unchanged`, and `total_chunks`.
- `prep index --changed`: Incremental index comparing `docs/` against `index.json` `file_meta`; re-chunks/embeds only `added` and `modified` files, prunes `removed` files, preserves `unchanged` chunks/vectors, and prints diff summary.

## HTTP: `POST /api/index/reindex`

- **Request**: `{"changed_only": true}` (optional body; defaults to `{"changed_only": true}`).
- **Response (`200 OK`)**:
```json
{
  "status": "ok",
  "changed_only": true,
  "added": 1,
  "modified": 1,
  "removed": 1,
  "unchanged": 95,
  "skipped_deprecated": 1,
  "total_chunks": 1510,
  "cache_hits": 0,
  "cache_misses": 12
}
```
- **Error (`502` / `503`)**: Structured JSON `{"status": "error", "error": {"type": ..., "message": ...}}`.
