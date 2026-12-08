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
Runs all 16 test cases in `evals/golden.jsonl` (16/16, 100% pass rate — 12 basic, 3 out-of-docs, and 1 prompt-injection case) and prints the pass rate. Passing `--debug` displays exact failure reasons for any failing case.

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
Starts a local web server serving a Claude-inspired split-pane workspace with Dark/Light mode (`☀`/`☾`):
- **Knowledge Base & Workspace:** Drag-and-drop `.md` upload (`POST /api/vault/upload`), **Index Content** (`POST /api/index/reindex`), **Clear Memory**, **Quiz & Weak Spots** (active recall + mastery stats), and **Vault Browser**.
- **Claude-Style Chat (`+ New chat` below Workspace):** Centered time-aware greeting on empty chats, two-row auto-expanding `<textarea>` composer (`Enter` sends, `Shift+Enter` newline), inline `/` slash commands (`/quiz`, `/dryrun`, `/intuition`, `/scope`), `+` searchable vault note picker, **Pinned** & **Recent** saved chats (`#chat-search`, floating `•••` menu for Pin/Rename/Delete), and message hover actions (`Copy`, `Edit`, `Regenerate`).
- **Vault Browser:** Collapsible Obsidian-style folder tree with live search (`/` or `⌘K`, `Esc` to clear), KaTeX math & table rendering, milestone `<h2>` section jump pills (`Pattern Recognition`, `Brute Force`, `Better`, `Optimal`, `Edge Cases`), and **Ask about this note** (opens a note-scoped chat with `Scoped to: <Title> ×` and quick-study chips including interactive **Quiz me on edge cases**).

### Run offline tests
```bash
PREP_BUDDY_FAKE=1 uv run pytest -q
```
Runs the full `pytest` suite offline using deterministic fake embeddings and generator stubs without consuming API quota.

## Safety & Grounding Features

- **DEPRECATED filtering:** Markdown files marked `DEPRECATED` (in frontmatter or header lines) are skipped during `prep index`.
- **Prompt-injection resilience:** HTML comments (`<!-- ... -->`) are stripped before indexing, `<doc_chunk>` delimiters are escaped, and retrieved chunks are passed to the model strictly as untrusted data.
- **Strict JSON & citations:** Every `"answered"` response cites the exact `doc_file` and section `heading` from `docs/` and never fabricates answers when topics are absent.

## 2-Minute Demo Walkthrough

1. **0:00–0:30 — Indexing & Offline Tests:**
   - Run `PREP_BUDDY_FAKE=1 uv run pytest -q` to show the full offline test suite passing without API quota.
   - Show incremental indexing with `uv run prep index --changed` (`added` / `modified` / `removed` / `unchanged` counts).
2. **0:30–1:15 — Grounded Q&A, Citations & Guardrails:**
   - Run `uv run prep ask "How do you find Equilibrium Index in O(N) time and O(1) space?"` to show exact `doc_file` + `heading` citations.
   - Run `uv run prep eval --debug` to show the 16-case golden eval (12 basic, 3 out-of-docs `not_found`, 1 `prompt_injection` refusal/grounding check).
3. **1:15–2:00 — Vault Browser & Claude-Style Chat UX:**
   - Launch `uv run prep web --open`, open a multi-approach note in **Vault Browser** (e.g., `Length of the Longest Palindromic Substring`), and jump between **Brute Force** / **Optimal** via section jump pills with KaTeX math.
   - Click **Ask about this note** to launch a note-scoped chat (`Scoped to: ... ×`), trigger **Quiz me on edge cases** (interactive recall without spoiling answers), and showcase `/` slash commands + **Pinned** / **Recent** chats.
