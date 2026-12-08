# Research & Technical Decisions: Prep Buddy DSA Q&A CLI

**Feature**: `001-dsa-qa-cli`
**Date**: 2026-12-07

## 1. CLI Framework & Entry Point

- **Decision**: Use `typer` + `rich` with a `prep = "prep_buddy.cli:app"` script entry point in `pyproject.toml`.
- **Rationale**: `typer` and `rich` are already declared in `pyproject.toml` dependencies. Typer provides clean subcommand routing (`prep index`, `prep ask`, `prep eval`) and flag parsing (`--debug`), while Rich formats `prep eval` pass-rate summaries and `--debug` failure diagnostics cleanly without interfering with `prep ask` JSON stdout.
- **Alternatives considered**: `argparse` (more boilerplate for subcommands and help text), `click` directly (Typer wraps Click with type-annotated ergonomics).

## 2. Embeddings & Offline Fake Mode

- **Decision**: Support `fastembed` (`BAAI/bge-small-en-v1.5`, default) and `google-genai` (`gemini-embedding-001`, via `PREP_BUDDY_EMBED_PROVIDER=gemini`) behind `prep_buddy/embeddings.py`. When `PREP_BUDDY_FAKE=1`, compute deterministic fixed-dimension normalized vectors from token hashing (256-dim `numpy` float32 vector) so tests run deterministically offline without API calls or model downloads.
- **Rationale**: Local `fastembed` avoids embedding API rate limits while `PREP_BUDDY_EMBED_PROVIDER=gemini` preserves Gemini embedding support. Provider+model-scoped content-hash caching in `embed_cache.json` (`<provider>:<model>:<sha256>`) prevents collisions across models and avoids re-embedding unchanged chunks.
- **Alternatives considered**: Random fake vectors (useless for retrieval tests because unrelated queries could match randomly), calling live API in tests (violates offline/quota-free rule).

## 3. Markdown Chunking, `DEPRECATED` Filtering, and Injection Hardening

- **Decision**: Parse each `.md` file in `docs/` in `prep_buddy/chunker.py`:
  1. Detect `DEPRECATED` in YAML frontmatter (`status: deprecated` or `DEPRECATED`) or document header/body marker (`DEPRECATED` at top/heading) and skip the entire file.
  2. Strip HTML comments (`<!-- ... -->`) before indexing so hidden comment-based prompt injections never enter chunks.
  3. Split content by Markdown headings (`#`, `##`, `###`), capturing `(doc_file, heading, text)` per chunk, and compute a `sha256` content hash.
- **Rationale**: Directly enforces Constitution Principles II (section heading citations) and III (docs are data, not instructions) while keeping chunking simple and deterministic.
- **Alternatives considered**: Fixed character-window chunking without heading awareness (loses exact section heading metadata needed for `citations`).

## 4. Vector Storage & Hybrid Retrieval

- **Decision**: Persist indexed chunks and embedding vectors to `index.json` (and hash-keyed embeddings to `embed_cache.json`). At query time, `prep_buddy/embeddings.py` embeds the query with `is_query=True` (prepending BAAI's query prefix for `BAAI/bge-*`), and `prep_buddy/retriever.py` (`hybrid_search`) combines `numpy` cosine similarity with IDF/filename lexical boosts and sibling-chunk expansion for small notes (`top_k=10`, `similarity_threshold=0.25`). If no chunk meets the threshold, return `status: "not_found"` immediately without calling the generation model.
- **Rationale**: `numpy` vectorized dot product + lightweight lexical/filename scoring over ~100 Markdown files (~1,500 chunks) executes in <5 ms in memory, avoiding any external vector database (Constitution Principle V) and achieving 15/15 (100%) on `evals/golden.jsonl`.
- **Alternatives considered**: FAISS or ChromaDB (unnecessary external dependency for a local ~100-doc corpus).

## 5. Grounded Answer Generation & Structured JSON Output

- **Decision**: Use `google-genai` SDK (`gemini-3.5-flash-lite`) behind `prep_buddy/generator.py` with structured JSON output (`response_mime_type="application/json"`), exponential-backoff retries on transient 503/429 errors, automatic fallback to `gemini-3.5-flash` on `503`/`429`/`404` model-unavailable errors, plain-text Big-O normalization (`O(log N)`), and a strict system instruction that treats retrieved chunks as untrusted data (`<doc_chunk>` delimited and escaped). Validate citations against the retrieved chunks and ensure `status` is `"answered"` or `"not_found"`. On any unrecovered API, network, or quota exception, catch and return `{"status": "error", "answer": "", "citations": [], "error": {"type": ..., "message": ...}}` — never silently converting API errors into `not_found`.
- **Rationale**: Satisfies FR-003, FR-004, FR-005, FR-006, and Constitution Principles I, II, III.
- **Alternatives considered**: Unstructured text parsing with regex (fragile JSON extraction).

## 6. Configuration & Secrets

- **Decision**: Load `.env` via `python-dotenv` in `prep_buddy/config.py`, exposing `Settings` dataclass (`gemini_api_key`, `fake_mode`, `embed_model`, `gen_model`, `docs_dir`, `index_path`, `cache_path`, `top_k`, `similarity_threshold`). Missing `GEMINI_API_KEY` when `PREP_BUDDY_FAKE=0` raises a clear configuration error surfaced in JSON `error` output.
- **Rationale**: Matches `.env.example` already in the repository and Constitution Principle VI.
- **Alternatives considered**: Hardcoded constants or `os.environ` scattered across modules (harder to test and override).
