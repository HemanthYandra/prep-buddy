# Quickstart & Validation Guide: `prep quiz`

**Feature**: `002-active-recall-quiz`
**Date**: 2026-12-08

## 1. Run Offline Tests

```bash
PREP_BUDDY_FAKE=1 uv run pytest tests/unit/test_quiz.py -q
```

## 2. Run Interactive Quiz (Offline Fake Mode)

```bash
PREP_BUDDY_FAKE=1 uv run prep index
PREP_BUDDY_FAKE=1 uv run prep quiz --topic "Strings" --questions 1 --seed 42
```

Enter an answer at the prompt (or `quit` to exit early) and verify the verdict, covered/missed points, reference answer, and `doc_file` + `heading` citation are displayed.
