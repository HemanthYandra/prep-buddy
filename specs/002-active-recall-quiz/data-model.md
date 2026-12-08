# Data Model: Active-Recall Quiz (`prep quiz`)

**Feature**: `002-active-recall-quiz`
**Date**: 2026-12-08

## Entities

### 1. `QuizQuestion`
A generated interview question grounded in a single `DocChunk`.

| Field | Type | Description |
|---|---|---|
| `question` | `str` | Focused DSA interview question grounded strictly in `chunk.text` |
| `chunk` | `DocChunk` | Source chunk (`doc_file`, `rel_path`, `heading`, `text`) |

### 2. `QuizEvaluation`
Structured grading result for a user's answer.

| Field | Type | Description |
|---|---|---|
| `verdict` | `str` | One of `"Correct"`, `"Partially Correct"`, `"Incorrect"` |
| `covered_points` | `list[str]` | Key points from `chunk.text` present in the user's answer |
| `missed_points` | `list[str]` | Key points from `chunk.text` omitted or incorrect in the user's answer |
| `reference_answer` | `str` | Concise grounded model answer derived strictly from `chunk.text` |
| `doc_file` | `str` | Exact source filename (`chunk.doc_file`) |
| `heading` | `str` | Exact section heading (`chunk.heading`) |
