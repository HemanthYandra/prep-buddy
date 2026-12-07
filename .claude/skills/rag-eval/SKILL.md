---
name: rag-eval
description: Run Prep Buddy's golden evaluation (evals/golden.jsonl), report the pass rate, and diagnose each failure. Use after changing retrieval, prompts, chunking, or docs, or when asked how accurate Prep Buddy is.
---
# RAG Eval

1. Run `uv run prep eval --debug` once (never in a loop, as it makes live Gemini API requests).
2. Report the pass rate as `"N of M passed"`, followed by a table of failures: `id`, `kind`, `question`, `expected`, `actual`.
3. For each failure, diagnose whether the root cause is **retrieval** (wrong chunk/score below threshold), **prompt** (right chunk retrieved, wrong answer/citation), or **doc** (missing/ambiguous note in `docs/`).
4. Never edit `evals/golden.jsonl` to make a question pass. If a check looks flawed, explain why and ask first.
