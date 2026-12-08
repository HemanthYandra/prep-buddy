# UI & Retrieval Contracts: Multi-Session Isolated Chats

**Feature**: `007-multi-chat-claude-ui`
**Date**: 2026-12-08

## Retrieval Anchoring (`prep_buddy/chat.py`)

- `build_retrieval_query(message, history)` returns `"{cited_doc_stem} {recent_user_turns} {message}"` when `message` is a follow-up (pronoun, short query, or follow-up phrase like `java code` / `optimal algorithm`), and returns `message` unchanged for self-contained new topics.

## Web UI Controls (`prep_buddy/web_ui.html`)

- Sidebar: **New chat** button, scrollable **Chats** list (click to switch, `✎` to rename, `✕` to delete), Workspace nav (**Chat**, **Quiz & Weak Spots**, **Vault Browser**), **Module Filter** pills, and **Knowledge Base** (`.md` upload, **Index Content**, **Clear Memory**).
- Main Canvas (Chat): `780px` centered reading column, empty-state hero with starter chips, Markdown/code rendering, collapsed `Sources (N)` drawers, and pinned bottom pill composer.
