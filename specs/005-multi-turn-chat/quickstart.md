# Quickstart & Validation Guide: Multi-Turn Chat

**Feature**: `005-multi-turn-chat`
**Date**: 2026-12-08

## 1. Run Offline Tests

```bash
PREP_BUDDY_FAKE=1 uv run pytest tests/unit/test_chat.py tests/unit/test_web.py tests/contract/test_cli.py -q
```

## 2. Run Interactive CLI Chat

```bash
PREP_BUDDY_FAKE=1 uv run prep chat --topic "Strings"
```
Type a question, then a follow-up, `/clear`, `/topic`, and `quit`.
