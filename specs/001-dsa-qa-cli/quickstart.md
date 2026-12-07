# Quickstart & Validation Guide: Prep Buddy

**Feature**: `001-dsa-qa-cli`
**Date**: 2026-12-07

## Prerequisites

- Python 3.12+ and `uv` installed.
- Dependencies synced: `uv sync`
- Environment variables configured in `.env` (see `.env.example`), or `PREP_BUDDY_FAKE=1` for offline mode.

## 1. Run Offline Tests

```bash
PREP_BUDDY_FAKE=1 uv run pytest
```

Expected: All unit and contract tests pass offline without network/API calls.

## 2. Build the Index (Offline Fake Mode)

```bash
PREP_BUDDY_FAKE=1 uv run prep index
```

Expected: Scans `docs/`, skips `DEPRECATED` files (e.g., `old-kadane-notes.md`), strips HTML comments, caches embeddings in `embed_cache.json`, and writes `index.json`.

## 3. Ask Questions

Grounded question:
```bash
PREP_BUDDY_FAKE=1 uv run prep ask "Why must ans be long in AG Pairs?"
```
Expected: Valid JSON with `"status": "answered"` and `"citations"` referencing `AG Pairs.md`.

Out-of-scope question:
```bash
PREP_BUDDY_FAKE=1 uv run prep ask "How does Dijkstra's shortest path algorithm work?"
```
Expected: Valid JSON with `"status": "not_found"`, empty `"citations"`, and no guessed answer.

## 4. Run Golden Evaluation

```bash
PREP_BUDDY_FAKE=1 uv run prep eval --debug
```

Expected: Prints pass rate (`Passed: X/15 (...)`) and, for any failing case, prints the exact failure reasons.
