# Prep Buddy

A grounded CLI RAG assistant that answers Data Structures and Algorithms (DSA) interview preparation questions from `docs/` only.
Spec-driven: read `.specify/memory/constitution.md` and `specs/001-dsa-qa-cli/` before changing behaviour.

## Commands
- `uv sync`: install dependencies
- `PREP_BUDDY_FAKE=1 uv run pytest -q`: offline tests (must pass before every commit)
- `uv run prep index`, `uv run prep ask "<question>"`, `uv run prep eval [--debug]`: live Gemini API commands (run deliberately, never in a loop)

## Architecture
- **Embeddings (`prep_buddy/embeddings.py`):** Local `fastembed` (`BAAI/bge-small-en-v1.5` by default, with `is_query=True` BAAI query prefixing) or `gemini-embedding-001` when `PREP_BUDDY_EMBED_PROVIDER=gemini`, cached by `<provider>:<model>:<hash>` in `embed_cache.json`.
- **Hybrid Retrieval (`prep_buddy/retriever.py`):** Cosine similarity in `numpy` + IDF/filename lexical boosts + sibling-chunk expansion for small notes (`top_k=10`, `similarity_threshold=0.25`).
- **Generation (`prep_buddy/generator.py`):** `gemini-3.5-flash-lite` with exponential-backoff retries, automatic fallback to `gemini-2.5-flash` on `503 UNAVAILABLE`, and plain-text Big-O normalization.
- **Golden Eval (`evals/golden.jsonl`):** 15/15 (100%) pass rate via `uv run prep eval`.

## House Rules
- Never read, print, or edit `.env`. Setting names are documented in `.env.example`.
- All embedding and LLM calls go through `prep_buddy/embeddings.py` and `prep_buddy/generator.py` with `PREP_BUDDY_FAKE=1` offline support.
- Write failing pytest tests before changing behaviour.
- Never edit `evals/golden.jsonl` to force a question to pass.
