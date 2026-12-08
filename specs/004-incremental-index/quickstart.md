# Quickstart & Validation Guide: Incremental Indexing

**Feature**: `004-incremental-index`
**Date**: 2026-12-08

## 1. Run Offline Tests

```bash
PREP_BUDDY_FAKE=1 uv run pytest tests/unit/test_indexer.py tests/unit/test_web.py tests/contract/test_cli.py -q
```

## 2. CLI Incremental Indexing

```bash
PREP_BUDDY_FAKE=1 uv run prep index
PREP_BUDDY_FAKE=1 uv run prep index --changed
```

## 3. Web UI Re-index

Start `PREP_BUDDY_FAKE=1 uv run prep web`, click **Re-index** next to `Index ready (N chunks)` in the header, and verify the chunk count and Vault Browser tree update live.
