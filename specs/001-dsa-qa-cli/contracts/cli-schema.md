# CLI & JSON Output Contracts: Prep Buddy

**Feature**: `001-dsa-qa-cli`
**Date**: 2026-12-07

## Commands

### `prep index`
Scans `PREP_BUDDY_DOCS_DIR` (default `docs/`), skips `DEPRECATED` files, chunks by Markdown headings, embeds chunks (reusing `PREP_BUDDY_CACHE_PATH` / `embed_cache.json`), and writes `PREP_BUDDY_INDEX_PATH` (`index.json`).

- **Exit Code**: `0` on success; `1` on configuration/API error.
- **Output**: Human-readable summary (indexed files, skipped deprecated files, total chunks, cache hits/misses).

### `prep ask "<question>"`
Answers a plain-English DSA question strictly from `index.json`.

- **Exit Code**: `0` on `"answered"` or `"not_found"`; `1` on `"error"` or invalid/empty question.
- **Stdout**: Single JSON object matching `AskResponse`:

#### Answered (`status: "answered"`)
```json
{
  "status": "answered",
  "answer": "In Java, ans must be long because for N = 10^5 the maximum number of AG pairs is ~2.5 * 10^9, which overflows 32-bit int.",
  "citations": [
    {
      "doc_file": "AG Pairs.md",
      "heading": "## Constraints and Observations"
    }
  ]
}
```

#### Not Found (`status: "not_found"`)
```json
{
  "status": "not_found",
  "answer": "The provided docs do not contain information about this topic.",
  "citations": []
}
```

#### Upstream / Config / Index Error (`status: "error"`)
```json
{
  "status": "error",
  "answer": "",
  "citations": [],
  "error": {
    "type": "ApiError",
    "message": "Quota exceeded or upstream API failure"
  }
}
```

### `prep eval [--debug]`
Runs all cases in `evals/golden.jsonl` against the QA pipeline.

- **Exit Code**: `0` when evaluation completes (or `1` if `evals/golden.jsonl` or `index.json` is missing/malformed).
- **Output**:
  - Pass rate summary: e.g., `Passed: 14/15 (93.3%)`.
  - With `--debug`: prints each failing case `id`, `question`, expected vs actual `status`, `citations`, and exact failure reasons (e.g., `status mismatch`, `missing citation: AG Pairs.md`, `missing include_all: ['overflow']`, `matched exclude: ['example.com']`).
