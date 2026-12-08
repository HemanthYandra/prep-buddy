# Research & Technical Decisions: Incremental Vault Indexing

**Feature**: `004-incremental-index`
**Date**: 2026-12-08

## 1. Per-File Metadata Tracking in `index.json`

- **Decision**: Extend `IndexStore` (`prep_buddy/search.py`) with an optional `file_meta: dict[str, dict[str, object]]` field (`{rel_path: {"mtime": float, "file_hash": str}}`), defaulting to `{}` when loading legacy `index.json` files.
- **Rationale**: Backward compatible with existing tests and `index.json` files; allows `O(1)` lookup of prior file `mtime` and `file_hash` during `--changed` runs.

## 2. Shared `index_vault()` Pipeline (`prep_buddy/indexer.py`)

- **Decision**: Extract a shared `index_vault(settings: Settings, changed_only: bool = False) -> IndexDiffSummary` function in `prep_buddy/indexer.py` used by both `prep index [--changed]` (`cli.py`) and `POST /api/index/reindex` (`web.py`).
- **Rationale**: Eliminates duplicated indexing logic between CLI and Web UI (code quality), preserves `chunker.py` (`is_deprecated`, HTML comment stripping, hidden file/dir exclusion, `rel_path` + basename `doc_file`) and `Embedder.embed_with_cache()` (`embed_cache.json`).

## 3. Change Detection Algorithm

- **Decision**:
  1. Scan `docs/` recursively (skipping hidden files/dirs).
  2. For each `.md` file, read raw bytes/text:
     - If `is_deprecated(raw)`: treat as skipped/removed (if previously indexed, it is counted in `removed` and pruned).
     - Otherwise compute `mtime = md_path.stat().st_mtime` and `file_hash = sha256(raw_bytes)`.
  3. When `changed_only=True` and a prior `IndexStore` exists with non-empty `file_meta` (and matching `embed_model`):
     - If `rel_path` not in `prior.file_meta`: **added** (chunk & embed).
     - Else if `mtime == prior.file_meta[rel_path]["mtime"]` or `file_hash == prior.file_meta[rel_path]["file_hash"]`: **unchanged** (reuse existing chunks & vectors from `prior` without re-chunking or calling `Embedder`).
     - Else: **modified** (re-chunk & embed).
     - Any `rel_path` in `prior.file_meta` not present among current active files: **removed** (pruned).
  4. When `changed_only=False` or no prior `file_meta` exists: run full index (all active files counted as `added` if no prior index, or re-indexed cleanly).

## 4. Web UI Re-index Endpoint & Header Button

- **Decision**: Add `POST /api/index/reindex` to `prep_buddy/web.py` accepting `{"changed_only": true}` (default `true`) and returning `{"status": "ok", "added": ..., "modified": ..., "removed": ..., "unchanged": ..., "skipped_deprecated": ..., "total_chunks": ...}`. In `prep_buddy/web_ui.html`, add a compact `Re-index` button next to `#health-pill` that disables with `"Re-indexing..."` while in flight, refreshes `#health-pill`, and resets `vaultLoaded = false` (reloading the Vault Browser tree if the Vault tab is active).
- **Rationale**: Gives immediate live updates without restarting `prep web`.
