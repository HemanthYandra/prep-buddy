# Quickstart & Validation Guide: Spaced-Repetition Review

**Feature**: `006-spaced-repetition-review`
**Date**: 2026-12-08

## 1. Run Offline Tests

```bash
PREP_BUDDY_FAKE=1 uv run pytest tests/unit/test_history.py tests/unit/test_web.py tests/contract/test_cli.py -q
```

## 2. CLI Review & Stats

```bash
PREP_BUDDY_FAKE=1 uv run prep review --topic "Strings" --questions 2
PREP_BUDDY_FAKE=1 uv run prep stats
```
