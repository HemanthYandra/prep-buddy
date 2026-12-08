# Research & Technical Decisions: Multi-Turn Conversational Q&A

**Feature**: `005-multi-turn-chat`
**Date**: 2026-12-08

## 1. Retrieval Query Contextualization

- **Decision**: In `prep_buddy/chat.py`, `build_retrieval_query(message: str, history: list[ChatTurn], max_turns: int = 4) -> str` combines the last `max_turns` user messages (plus cited doc titles from recent assistant turns if helpful) with `message` when `history` is non-empty, unless `message` is already self-contained or long. Even simpler and deterministic: prepend the most recent user turn(s) (e.g. up to last 2 user turns) as context (`"{recent_user_context} {message}"`) so pronouns like `"it"`, `"its complexity"`, or `"that algorithm"` resolve cleanly in both `fastembed`/`BGE` and `PREP_BUDDY_FAKE=1` token vectors!
- **Rationale**: Zero extra LLM round-trips needed for query rewriting, deterministic in `PREP_BUDDY_FAKE=1` mode, and keeps latency low.

## 2. Passing Bounded History to `AnswerGenerator`

- **Decision**: Add an optional `history: list[dict[str, str]] | None = None` parameter to `AnswerGenerator.generate(question, hits, history=None)` in `prep_buddy/generator.py`. When `history` is provided, include a `<conversation_history>` block (bounded to the last 4 turns, escaped against `<doc_chunk>` / `<conversation_history>` injection) in the prompt so the model understands follow-up references while still answering strictly from `<doc_chunk>`.
- **Rationale**: Preserves 100% backward compatibility for single-turn `prep ask`, `prep eval`, and `POST /api/ask`.

## 3. Shared `ChatEngine` / `ChatSession` (`prep_buddy/chat.py`)

- **Decision**:
  - `ChatTurn(role, content, citations)` dataclass.
  - `ChatEngine(settings)` with `reply(message, history, topic=None) -> ChatResponse` (stateless per call, ideal for `POST /api/chat` and `ChatSession`).
  - `ChatSession(settings, topic=None)` wrapping `ChatEngine` with mutable `history`, `active_topic`, `clear()`, and `set_topic()` for the `prep chat` REPL.
- **Rationale**: Clean separation between stateful CLI REPL and stateless Web HTTP API while sharing the exact same retrieval + generation pipeline.

## 4. Web UI Multi-Turn Thread & Backward Compatibility

- **Decision**: Add `POST /api/chat` (`{"message", "history", "topic"}`) in `prep_buddy/web.py`, keeping `POST /api/ask` completely unchanged. Upgrade the **Ask** tab in `prep_buddy/web_ui.html` to maintain a client-side `chatHistory` array, render all turns in a clean scrollable thread with citations and expandable chunk previews, and provide a **Clear Thread** button.
