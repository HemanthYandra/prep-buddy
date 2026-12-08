# Quickstart & Validation Guide: `prep web`

**Feature**: `003-local-web-ui`
**Date**: 2026-12-08

## 1. Run Offline Tests

```bash
PREP_BUDDY_FAKE=1 uv run pytest tests/unit/test_web.py -q
```

## 2. Launch Local Web UI

```bash
PREP_BUDDY_FAKE=1 uv run prep index
PREP_BUDDY_FAKE=1 uv run prep web --host 127.0.0.1 --port 8000
```

Open `http://127.0.0.1:8000` in a browser to use the **Ask**, **Quiz**, and **Vault Browser** tabs.
