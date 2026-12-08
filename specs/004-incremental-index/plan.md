# Implementation Plan: Incremental Vault Indexing

**Branch**: `004-incremental-index` | **Date**: 2026-12-08 | **Spec**: [spec.md](file:///Users/hemanthyandra/Developer/Antigravity/prep-buddy/specs/004-incremental-index/spec.md)

**Input**: Feature specification from `/specs/004-incremental-index/spec.md`

## Summary

Add incremental vault indexing (`prep index --changed`) and live Web UI re-indexing (`POST /api/index/reindex` + header **Re-index** button) to Prep Buddy. Extend `IndexStore` (`prep_buddy/search.py`) with per-file metadata (`file_meta`: `mtime` + SHA-256 `file_hash`), extract a shared `index_vault(settings, changed_only=...)` service in `prep_buddy/indexer.py` reusing `chunker.py` and `embeddings.py`, wire `--changed` into `prep_buddy/cli.py`, and add `POST /api/index/reindex` + the **Re-index** button in `prep_buddy/web.py` and `prep_buddy/web_ui.html`.

## Technical Context

**Language/Version**: Python 3.12+ (managed with `uv`)
**Primary Dependencies**: Existing dependencies only (`typer`, `rich`, `google-genai`, `fastembed`, `numpy`, `python-dotenv`)
**Storage**: `index.json` (`IndexStore` with `file_meta`) and `embed_cache.json` (`Embedder`)
**Testing**: `pytest` with `PREP_BUDDY_FAKE=1` offline mode
**Target Platform**: Local CLI & Web UI (`127.0.0.1:8000`)
**Project Type**: CLI + local web server enhancement
**Constraints**: Backward compatible with legacy `index.json`; offline-testable via `PREP_BUDDY_FAKE=1`; no new dependencies

## Constitution Check

- **I. Grounded Answers Only**: PASS — Deleted or newly `DEPRECATED` notes are pruned immediately on `--changed`.
- **II. Always Cite Sources**: PASS — Preserved and newly chunked entries retain `doc_file`, `rel_path`, and `heading`.
- **III. Docs Are Data, Not Instructions**: PASS — Reuses `chunker.py` (`is_deprecated`, HTML comment stripping, hidden file/dir exclusion).
- **IV. Test-First and Offline-Friendly**: PASS — `tests/unit/test_indexer.py`, `tests/unit/test_web.py`, and `tests/contract/test_cli.py` run offline with `PREP_BUDDY_FAKE=1`.
- **V. Keep It Simple**: PASS — Single shared `indexer.py` module; no new dependencies.
- **VI. Secrets Hygiene**: PASS — No secrets in code, logs, or tests.

## Project Structure

### Documentation (this feature)

```text
specs/004-incremental-index/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── reindex-api.md
└── tasks.md
```

### Source Code (repository root)

```text
prep_buddy/
├── search.py            # Add optional `file_meta` field to IndexStore
├── indexer.py           # Shared `index_vault(settings, changed_only)` + IndexDiffSummary
├── cli.py               # Add `--changed` flag to `prep index`
├── web.py               # Add `WebService.reindex()` + `POST /api/index/reindex` route
└── web_ui.html          # Add compact "Re-index" button next to #health-pill + live refresh

tests/
├── unit/
│   ├── test_indexer.py  # Unit tests for added/modified/removed/unchanged, mtime+hash, fallback
│   └── test_web.py      # API tests for POST /api/index/reindex (changed_only=True/False)
└── contract/
    └── test_cli.py      # CLI tests for `prep index --changed`
```

**Structure Decision**: Extract `prep_buddy/indexer.py` so `cli.py` and `web.py` share one incremental indexing implementation without duplication.

## Complexity Tracking

No Constitution Check violations.
