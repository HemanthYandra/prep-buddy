# Prep Buddy

A grounded CLI RAG assistant that answers Data Structures and Algorithms (DSA) interview preparation questions strictly from the Markdown study notes in `docs/`.

## Setup

1. Install dependencies with `uv`:
   ```bash
   uv sync
   ```
2. Create your `.env` file from `.env.example` and set your Gemini API key:
   ```bash
   cp .env.example .env
   ```
   Edit `.env` and set `GEMINI_API_KEY` (leave `PREP_BUDDY_FAKE=0` for live Gemini calls, or set `PREP_BUDDY_FAKE=1` for offline deterministic mode).

## Usage

### Build or update the index
```bash
uv run prep index
uv run prep index --changed
```
Scans `docs/`, embeds heading-scoped chunks locally with `fastembed` (`BAAI/bge-small-en-v1.5` by default, or `gemini-embedding-001` when `PREP_BUDDY_EMBED_PROVIDER=gemini`), caches vectors by provider/model + content hash in `embed_cache.json`, and saves chunks + vectors + per-file metadata to `index.json`. Passing `--changed` incrementally re-chunks/embeds only added or modified files, prunes deleted/deprecated files, preserves unchanged vectors, and prints `added`, `modified`, `removed`, and `unchanged` counts.

### Ask a question
```bash
uv run prep ask "Why must ans be long in AG Pairs?"
```
Embeds the query (`is_query=True`, automatically prepending the BAAI retrieval query prefix for `BAAI/bge-*` models), runs hybrid retrieval (`prep_buddy/retriever.py`) combining `numpy` cosine similarity, IDF/filename lexical boosts, and sibling-chunk expansion for small notes (`top_k=10`, `similarity_threshold=0.25`), and generates a grounded answer via `gemini-3.5-flash-lite` (with exponential-backoff retries, automatic fallback to `gemini-3.5-flash` on `503`/`429`/`404` model-unavailable errors, and plain-text Big-O normalization).

Returns structured JSON with `status` (`"answered"`, `"not_found"`, or `"error"`), `answer`, and `citations` (`doc_file` and `heading`). When retrieval finds no chunks above threshold or the docs do not cover the topic, `status` is `"not_found"` without guessing. API or quota errors return `status: "error"` with `error` details instead of being disguised as `not_found`.

### Run golden evaluation
```bash
uv run prep eval
uv run prep eval --debug
```
Runs all 15 test cases in `evals/golden.jsonl` (15/15, 100% pass rate) and prints the pass rate. Passing `--debug` displays exact failure reasons for any failing case.

### Run active-recall quiz & weak-topic review
```bash
uv run prep quiz
uv run prep quiz --topic "Strings" --questions 3 --seed 42
uv run prep review --topic "Patterns" --questions 3
uv run prep stats
```
`prep quiz` selects chunks from `index.json` (optionally filtered by `--topic` and reproducibly sampled with `--seed`), asks a grounded DSA interview question, and grades your response strictly against the source note with verdict (`Correct`, `Partially Correct`, or `Incorrect`), covered vs. missed points, reference answer, and exact citation. Every evaluated attempt is persisted to `study_history.json`. `prep review` prioritizes `Incorrect` -> `Partially Correct` -> unpracticed chunks (pass `--all` to include recently `Correct` chunks), and `prep stats` displays accuracy and mastered vs. needs-review counts per vault folder.

### Run multi-turn chat REPL
```bash
uv run prep chat
uv run prep chat --topic "Strings"
```
Starts an interactive multi-turn Q&A session that carries recent turn context into follow-up retrieval and generation. Supports `/topic <str>` (or `/topic` to clear), `/clear` (reset history), and `quit` / `exit`.

### Launch local web UI
```bash
uv run prep web --host 127.0.0.1 --port 8000 --open
```
Starts a local web server serving a matte-black / warm-amber dark-mode UI with three tabs: **Ask** (multi-turn grounded Q&A thread + **Clear Thread** + citations + chunk previews), **Quiz** (topic-filtered active-recall practice), and **Vault Browser** (browse the nested `docs/` folder hierarchy and inspect note sections), plus a header **Re-index** button.

### Run offline tests
```bash
PREP_BUDDY_FAKE=1 uv run pytest -q
```
Runs the full `pytest` suite offline using deterministic fake embeddings and generator stubs without consuming API quota.

## Safety & Grounding Features

- **DEPRECATED filtering:** Markdown files marked `DEPRECATED` (in frontmatter or header lines) are skipped during `prep index`.
- **Prompt-injection resilience:** HTML comments (`<!-- ... -->`) are stripped before indexing, `<doc_chunk>` delimiters are escaped, and retrieved chunks are passed to the model strictly as untrusted data.
- **Strict JSON & citations:** Every `"answered"` response cites the exact `doc_file` and section `heading` from `docs/` and never fabricates answers when topics are absent.
