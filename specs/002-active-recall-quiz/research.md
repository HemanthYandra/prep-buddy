# Research & Technical Decisions: Active-Recall Quiz (`prep quiz`)

**Feature**: `002-active-recall-quiz`
**Date**: 2026-12-08

## 1. Index Loading & Topic Filtering

- **Decision**: Reuse `IndexStore.load(settings.index_path)` from `prep_buddy/search.py` to load `DocChunk` records from `index.json`. Filter chunks in `prep_buddy/quiz.py` using case-insensitive substring matching on `doc_file`, `rel_path`, or `heading`.
- **Rationale**: Avoids duplicating `index.json` parsing logic and works seamlessly with nested directories (`rel_path`) and basename citations (`doc_file`).

## 2. Deterministic Sampling (`--seed` & `--questions`)

- **Decision**: Use `random.Random(seed).sample(filtered_chunks, k=min(questions, len(filtered_chunks)))` (without replacement) when `seed` is provided, or `random.sample(...)` when `seed` is `None`. Reject `questions < 1` upfront with exit code `1`.
- **Rationale**: Standard-library `random.Random(seed)` gives 100% reproducible sequences without extra dependencies.

## 3. Question Generation & Answer Evaluation

- **Decision**: Reuse `AnswerGenerator._get_client()`, `_generate_with_retry()`, `_escape_doc_chunk_tags()`, `_parse_model_json()`, and `_normalize_big_o()` from `prep_buddy/generator.py` (`gemini-3.5-flash-lite` with automatic `gemini-3.5-flash` fallback on 503/429/404).
  - **Question Generation (`generate_question(chunk)`):** Prompts the model to generate one focused DSA interview question grounded strictly in the `<doc_chunk>` text. In `PREP_BUDDY_FAKE=1` mode, deterministically builds a question from `chunk.doc_file` and `chunk.heading` (e.g., `"Explain the key concepts and details in '<heading>' from <doc_file>."`).
  - **Answer Evaluation (`evaluate_answer(chunk, question, user_answer)`):** Prompts the model to grade `user_answer` strictly against `<doc_chunk>`, returning JSON with `verdict` (`"Correct"`, `"Partially Correct"`, or `"Incorrect"`), `covered_points`, `missed_points`, and `reference_answer`. In `PREP_BUDDY_FAKE=1` mode, compares normalized non-stopword tokens of `user_answer` against `chunk.text` to deterministically assign `Correct` / `Partially Correct` / `Incorrect`, `covered_points`, `missed_points`, and `reference_answer`.
- **Rationale**: Reuses all retry, fallback, XML-delimiter escaping, and JSON-repair hardening already tested in `generator.py`.

## 4. Interactive Prompt & Early Exit

- **Decision**: Use `typer.prompt("Your answer (or 'quit'/'exit' to stop)", default="", show_default=False)` and Rich panels/tables for displaying the question, verdict, covered/missed points, reference answer, and exact citation (`doc_file` + `heading`). Exit cleanly on `quit` / `exit` (case-insensitive).
- **Rationale**: `typer.prompt` works cleanly both interactively in a terminal and in `CliRunner.invoke(app, ["quiz", ...], input=...)` contract tests.
