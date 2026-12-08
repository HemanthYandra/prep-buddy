# Feature Specification: Incremental Vault Indexing (`prep index --changed` & Web Re-index)

**Feature Branch**: `004-incremental-index`

**Created**: 2026-12-08

**Status**: Draft

**Input**: User description: "Incremental vault indexing (`prep index --changed` + Web UI re-index trigger): Add `--changed` flag to `prep index` (`uv run prep index --changed`) that detects added, modified, and removed `.md` files in `docs/` compared against existing `index.json` / `embed_cache.json` metadata (content hash + mtime), re-chunking and re-embedding only changed/new files while pruning deleted files and preserving unchanged chunks. Print counts of `added`, `modified`, `removed`, and `unchanged` files (plus total chunks) in both CLI output and JSON/API responses. Add `POST /api/index/reindex` (supporting `changed_only: true` by default) and a compact 'Re-index' button next to the `Index ready (N chunks)` badge in the web header that shows a loading state, triggers incremental re-indexing, and updates the live chunk count + Vault Browser tree without restarting the server."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Incremental CLI Indexing (`prep index --changed`) (Priority: P1)

A software engineer edits a few study notes in `docs/`, adds a new note, or deletes an old note, and runs `prep index --changed`. Instead of re-chunking and re-embedding the entire vault from scratch, the system detects only added, modified, and removed Markdown files against stored file metadata, reuses unchanged chunks and vectors, prunes deleted files, and prints a clear diff summary (`added`, `modified`, `removed`, `unchanged`, plus total chunks).

**Why this priority**: Incremental indexing keeps index updates near-instant as the study vault grows and avoids redundant embedding computation.

**Independent Test**: Can be tested independently by running a full `prep index`, then adding one file, editing one file, deleting one file, and leaving others untouched, running `prep index --changed`, and verifying the diff counts (`added=1, modified=1, removed=1, unchanged=...`), preserved unchanged vectors, and pruned deleted chunks.

**Acceptance Scenarios**:

1. **Given** an existing index and a `docs/` directory where 1 file was added, 1 modified, 1 removed, and others unchanged, **When** the engineer runs `prep index --changed`, **Then** only the added and modified files are re-chunked and embedded, the removed file's chunks are pruned, unchanged chunks are preserved verbatim, and the summary prints `added`, `modified`, `removed`, `unchanged`, and total chunk counts.
2. **Given** an existing index and no changes in `docs/`, **When** the engineer runs `prep index --changed`, **Then** 0 files are re-embedded (`added=0, modified=0, removed=0`) and the existing index remains intact.
3. **Given** an active note is updated to include a `DEPRECATED` marker, **When** the engineer runs `prep index --changed`, **Then** the newly deprecated note's chunks are removed from the index.

---

### User Story 2 - Web UI Re-index Trigger (`POST /api/index/reindex` & Header Button) (Priority: P2)

While studying in the local web UI (`prep web`), the engineer edits or adds notes in `docs/` and clicks the compact **Re-index** button next to the `Index ready (N chunks)` badge in the header. The button shows a loading state, calls `POST /api/index/reindex` (with `changed_only: true` by default), updates the live chunk count in the header badge, and refreshes the **Vault Browser** tree—all without restarting the server.

**Why this priority**: Seamless in-browser re-indexing lets the engineer iterate on notes and immediately query or quiz them without switching back to a terminal.

**Independent Test**: Can be tested independently by calling `POST /api/index/reindex` with `changed_only: true` after modifying `docs/`, verifying the JSON diff counts (`added`, `modified`, `removed`, `unchanged`, `total_chunks`), and verifying that subsequent `/api/health` and `/api/vault/tree` calls reflect the updated corpus.

**Acceptance Scenarios**:

1. **Given** the web server is running and notes in `docs/` have changed, **When** the engineer clicks **Re-index** (or calls `POST /api/index/reindex`), **Then** incremental re-indexing runs, the header badge updates to the new `Index ready (N chunks)` count, and the Vault Browser tree reflects the updated files.
2. **Given** `POST /api/index/reindex` is called with `{"changed_only": false}`, **When** the request completes, **Then** a full re-index runs and returns the updated counts.

---

### Edge Cases

- What happens when `prep index --changed` is run before any `index.json` exists? It gracefully falls back to a full index of all non-deprecated files in `docs/` (reporting all indexed files as `added`).
- What happens when an existing `index.json` lacks file-level metadata (legacy index format)? `prep index --changed` falls back safely to a full index and writes the file metadata for subsequent incremental runs.
- What happens when `prep index --changed` encounters hidden files/folders (`.obsidian`, `.trash`, `.git`, `.DS_Store`)? Hidden files and folders continue to be ignored.
- What happens when an embedding error occurs during incremental re-indexing (CLI or Web)? The existing `index.json` is not corrupted, and a clear error is returned.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST support a `--changed` flag on `prep index` that compares current non-deprecated `.md` files in `docs/` against stored per-file metadata (file content hash and modification time) in `index.json`.
- **FR-002**: When `--changed` is used, system MUST only re-chunk and embed added or modified files, prune chunks belonging to removed or newly `DEPRECATED` files, and preserve unchanged chunks and vectors verbatim.
- **FR-003**: System MUST fall back cleanly to a full index when `index.json` is missing or lacks per-file metadata.
- **FR-004**: System MUST report `added`, `modified`, `removed`, `unchanged` file counts and `total_chunks` in both `prep index` CLI output and `POST /api/index/reindex` JSON responses.
- **FR-005**: System MUST expose `POST /api/index/reindex` accepting an optional `changed_only` boolean (defaulting to `true`) and returning the diff summary counts.
- **FR-006**: The web UI header MUST include a compact **Re-index** button next to the `Index ready (N chunks)` status badge that displays a loading state while re-indexing, updates the badge chunk count, and refreshes the Vault Browser tree without requiring a server restart.
- **FR-007**: All incremental indexing and web re-index behaviors MUST work offline in `PREP_BUDDY_FAKE=1` mode and be covered by automated tests.

### Key Entities

- **File Index Metadata**: Per-file tracking record (`rel_path`, `mtime`, `file_hash`) stored alongside chunks in `index.json` to detect added, modified, removed, and unchanged files.
- **Index Diff Summary**: Structured result containing `added`, `modified`, `removed`, `unchanged`, `skipped_deprecated`, and `total_chunks`.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: `prep index --changed` re-embeds 0 unchanged files when only a subset of `docs/` is modified, added, or removed.
- **SC-002**: 100% of deleted or newly `DEPRECATED` files have their chunks removed from `index.json` on `--changed` runs.
- **SC-003**: `POST /api/index/reindex` updates `index.json` and returns accurate `added`, `modified`, `removed`, `unchanged`, and `total_chunks` counts without restarting the server.
- **SC-004**: 100% of unit and API tests for incremental indexing and web re-indexing pass offline with `PREP_BUDDY_FAKE=1`.

## Assumptions

- Per-file metadata (`file_meta`) is stored inside `index.json` keyed by `rel_path`.
- When a file's `mtime` matches the stored `mtime`, it is treated as unchanged without re-hashing; when `mtime` differs, its SHA-256 file hash is compared against stored `file_hash` to avoid unnecessary re-embedding on touch-only edits.
