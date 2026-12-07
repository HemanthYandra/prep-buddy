# Prep Buddy

A grounded CLI RAG assistant that answers Data Structures and Algorithms (DSA) interview preparation questions from `docs/` only.
Spec-driven: read `.specify/memory/constitution.md` and `specs/001-dsa-qa-cli/` before changing behaviour.

## Commands
- `uv sync`: install dependencies
- `PREP_BUDDY_FAKE=1 uv run pytest -q`: offline tests (must pass before every commit)
- `uv run prep index`, `uv run prep ask "<question>"`, `uv run prep eval [--debug]`: live Gemini API commands (run deliberately, never in a loop)

## House Rules
- Never read, print, or edit `.env`. Setting names are documented in `.env.example`.
- All embedding and LLM calls go through `prep_buddy/embeddings.py` and `prep_buddy/generator.py` with `PREP_BUDDY_FAKE=1` offline support.
- Write failing pytest tests before changing behaviour.
- Never edit `evals/golden.jsonl` to force a question to pass.
