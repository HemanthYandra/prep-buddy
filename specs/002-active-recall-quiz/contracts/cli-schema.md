# CLI Contract: `prep quiz`

**Feature**: `002-active-recall-quiz`
**Date**: 2026-12-08

## Command Signature

```text
prep quiz [--topic <str>] [--questions <int>] [--seed <int>]
```

- `--topic`: Optional case-insensitive substring filter matched against `chunk.doc_file`, `chunk.rel_path`, or `chunk.heading`.
- `--questions`: Number of quiz questions to ask (default `1`, must be `>= 1`).
- `--seed`: Optional integer seed for deterministic chunk selection.

## Behavior & Exit Codes

- **Exit Code `0`**:
  - Completed all requested questions (up to available matching chunks), OR user exited early via `quit` / `exit`.
  - Displays each question, prompts for answer, and prints verdict (`Correct` / `Partially Correct` / `Incorrect`), key points covered vs. missed, reference answer, and citation (`doc_file` + `heading`).
- **Exit Code `1`**:
  - Missing `index.json` (prints instruction to run `prep index` first).
  - `--questions < 1`.
  - `--topic` matches 0 chunks.
  - Upstream API/config error during question generation or answer evaluation.
