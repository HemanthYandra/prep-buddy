# Data Model: Incremental Vault Indexing

**Feature**: `004-incremental-index`
**Date**: 2026-12-08

## Entities

### 1. `FileMeta` (inside `IndexStore.file_meta`)
| Field | Type | Description |
|---|---|---|
| `mtime` | `float` | Last modified timestamp (`st_mtime`) when indexed |
| `file_hash` | `str` | SHA-256 hex digest of raw file bytes |

### 2. `IndexStore` (`index.json`)
| Field | Type | Description |
|---|---|---|
| `embed_model` | `str` | Provider/model tag |
| `chunks` | `list[DocChunk]` | Indexed chunks |
| `vectors` | `list[list[float]]` | Aligned L2-normalized vectors |
| `file_meta` | `dict[str, dict]` | Map `rel_path -> {"mtime": float, "file_hash": str}` (defaults to `{}`) |

### 3. `IndexDiffSummary`
| Field | Type | Description |
|---|---|---|
| `added` | `int` | Count of newly added active files |
| `modified` | `int` | Count of modified active files |
| `removed` | `int` | Count of deleted or newly deprecated files pruned from index |
| `unchanged` | `int` | Count of unchanged files whose chunks/vectors were preserved |
| `skipped_deprecated` | `int` | Count of deprecated files skipped |
| `total_chunks` | `int` | Total chunks in the resulting `index.json` |
| `cache_hits` | `int` | Embedding cache hits for newly embedded chunks |
| `cache_misses` | `int` | Embedding cache misses for newly embedded chunks |
