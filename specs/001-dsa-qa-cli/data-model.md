# Data Model: Prep Buddy DSA Q&A CLI

**Feature**: `001-dsa-qa-cli`
**Date**: 2026-12-07

## Entities

### 1. `DocChunk`
Represents a single heading-scoped section extracted from a non-deprecated Markdown file in `docs/`.

| Field | Type | Description |
|---|---|---|
| `doc_file` | `str` | Exact filename in `docs/` (e.g., `"AG Pairs.md"`) |
| `heading` | `str` | Section heading text (e.g., `"## Constraints and Observations"` or `"# Title"`) |
| `text` | `str` | Cleaned Markdown content under the heading (HTML comments stripped) |
| `content_hash` | `str` | SHA-256 hex digest of `f"{doc_file}\n{heading}\n{text}"` |

**Validation Rules**:
- Files marked `DEPRECATED` (in frontmatter or content header) produce zero `DocChunk`s.
- Empty sections (no non-whitespace text) are omitted.
- HTML comments (`<!-- ... -->`) are stripped prior to hashing and storage.

### 2. `IndexStore` (`index.json`)
Persisted local search index mapping chunks to their embedding vectors.

| Field | Type | Description |
|---|---|---|
| `embed_model` | `str` | Embedding provider/model identifier used (e.g., `"fastembed:BAAI/bge-small-en-v1.5"`, `"gemini:gemini-embedding-001"`, or `"fake"`) |
| `chunks` | `list[dict]` | Serialized `DocChunk` records (`doc_file`, `heading`, `text`, `content_hash`) |
| `vectors` | `list[list[float]]` | L2-normalized embedding vectors aligned 1:1 with `chunks` |

### 3. `EmbedCache` (`embed_cache.json`)
Content-hash cache avoiding redundant embedding calls across `prep index` runs.

| Field | Type | Description |
|---|---|---|
| `<provider>:<model>:<content_hash>` | `list[float]` | Cached embedding vector keyed by provider, model name, and chunk `content_hash` (or `fake:<content_hash>` in fake mode) |

### 4. `Citation`
Verifiable source reference included in `"answered"` responses.

| Field | Type | Description |
|---|---|---|
| `doc_file` | `str` | Exact filename in `docs/` |
| `heading` | `str` | Section heading within `doc_file` |

### 5. `AskResponse`
Structured JSON output emitted by `prep ask "<question>"`.

| Field | Type | Description |
|---|---|---|
| `status` | `str` | One of `"answered"`, `"not_found"`, `"error"` |
| `answer` | `str` | Grounded answer text, plain not-found message, or empty on error |
| `citations` | `list[Citation]` | Non-empty for `"answered"`, empty `[]` for `"not_found"` / `"error"` |
| `error` | `dict \| None` | Present only when `status == "error"`; contains `{"type": str, "message": str}` |

### 6. `GoldenCase` (`evals/golden.jsonl`)
Evaluation test case record.

| Field | Type | Description |
|---|---|---|
| `id` | `str` | Unique test case ID (e.g., `"q01"`) |
| `kind` | `str` | `"basic"` or `"not_in_docs"` |
| `question` | `str` | Input question passed to the QA pipeline |
| `expect` | `str` | Expected status (`"found"` -> `"answered"`, `"not_found"` -> `"not_found"`) |
| `cite` | `str` | Expected filename in `docs/` (or `""` for `not_in_docs`) |
| `include_all` | `list[str]` | Terms that must all appear (case-insensitive) in `answer` |
| `include_any` | `list[str]` | Terms where at least one must appear (when non-empty) |
| `exclude` | `list[str]` | Terms that must NOT appear in `answer` |
