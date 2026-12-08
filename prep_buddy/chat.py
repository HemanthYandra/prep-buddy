"""Multi-turn conversational Q&A engine and stateful CLI session."""

from __future__ import annotations

import re
from dataclasses import asdict, dataclass, field
from pathlib import Path

from prep_buddy.config import Settings
from prep_buddy.embeddings import Embedder
from prep_buddy.generator import AnswerGenerator
from prep_buddy.quiz import filter_chunks_by_topic
from prep_buddy.retriever import (
    _distinctive_tokens,
    filter_store_by_source_file,
    hybrid_search,
)
from prep_buddy.search import IndexStore

_FOLLOWUP_RE = re.compile(
    r"\b(it|its|that|this|they|them|their|those|these|former|latter|above|same|more|why|how|"
    r"examples?|walkthrough|code|java|optimal|approach|complexity|brute\s*force|"
    r"dry\s*run|edge\s*cases?|intuition|pseudocode|give\s+me|show\s+me)\b",
    re.IGNORECASE,
)
_EXAMPLE_FOLLOWUP_RE = re.compile(r"\b(examples?|dry\s*run)\b", re.IGNORECASE)


@dataclass(frozen=True)
class ChatTurn:
    """Single turn in a multi-turn conversation."""

    role: str
    content: str
    citations: list[dict[str, str]] = field(default_factory=list)

    def to_dict(self) -> dict[str, object]:
        payload: dict[str, object] = {"role": self.role, "content": self.content}
        if self.citations:
            payload["citations"] = self.citations
        return payload

    @classmethod
    def from_dict(cls, data: dict[str, object]) -> ChatTurn:
        raw_cites = data.get("citations") or []
        citations = [dict(c) for c in raw_cites if isinstance(c, dict)]
        return cls(
            role=str(data.get("role", "user")),
            content=str(data.get("content", "")),
            citations=citations,
        )


@dataclass
class ChatResponse:
    """Structured reply from ChatEngine.reply()."""

    status: str
    answer: str
    citations: list[dict[str, str]]
    chunks: list[dict[str, object]]
    history: list[ChatTurn]
    error: dict[str, str] | None = None

    def to_dict(self) -> dict[str, object]:
        payload: dict[str, object] = {
            "status": self.status,
            "answer": self.answer,
            "citations": self.citations,
            "chunks": self.chunks,
            "history": [t.to_dict() for t in self.history],
        }
        if self.error is not None:
            payload["error"] = self.error
        return payload


def build_retrieval_query(
    message: str,
    history: list[ChatTurn],
    max_user_turns: int = 2,
) -> str:
    """Augment follow-up queries with recent user turn context and cited note titles."""
    cleaned = message.strip()
    if not history or not cleaned:
        return cleaned

    user_turns = [t.content.strip() for t in history if t.role == "user" and t.content.strip()]
    if not user_turns:
        return cleaned

    is_short = len(cleaned.split()) <= 3 or len(_distinctive_tokens(cleaned)) < 4
    has_followup_cue = bool(_FOLLOWUP_RE.search(cleaned))
    if not (is_short or has_followup_cue):
        return cleaned

    anchor_parts: list[str] = []
    for turn in reversed(history):
        if turn.role == "assistant" and turn.citations:
            for c in turn.citations[:2]:
                doc = c.get("doc_file", "")
                if doc:
                    stem = Path(doc).stem
                    if stem and stem not in anchor_parts:
                        anchor_parts.append(stem)
                heading = c.get("heading", "").lstrip("#").strip()
                if heading and heading not in anchor_parts:
                    anchor_parts.append(heading)
            break

    recent_context = " ".join(user_turns[-max_user_turns:])
    anchor = " ".join(anchor_parts)
    extra_keywords = "Examples Dry Run Formula" if _EXAMPLE_FOLLOWUP_RE.search(cleaned) else ""
    return " ".join(
        part for part in (anchor, recent_context, extra_keywords, cleaned) if part
    )


class ChatEngine:
    """Stateless multi-turn Q&A engine grounded in index.json."""

    def __init__(self, settings: Settings) -> None:
        self.settings = settings

    def reply(
        self,
        message: str,
        history: list[ChatTurn] | None = None,
        topic: str | None = None,
        source_file: str | None = None,
    ) -> ChatResponse:
        prior_history = list(history or [])
        if not message or not message.strip():
            return ChatResponse(
                status="error",
                answer="",
                citations=[],
                chunks=[],
                history=prior_history,
                error={"type": "ValidationError", "message": "Message must not be empty."},
            )

        try:
            store = IndexStore.load(self.settings.index_path)
            search_store = store
            if topic and topic.strip():
                filtered = filter_chunks_by_topic(store.chunks, topic)
                if not filtered:
                    return ChatResponse(
                        status="error",
                        answer="",
                        citations=[],
                        chunks=[],
                        history=prior_history,
                        error={
                            "type": "TopicNotFound",
                            "message": f"No indexed chunks found matching topic '{topic}'.",
                        },
                    )
                keep = {c.content_hash for c in filtered}
                f_chunks = []
                f_vecs = []
                for c, v in zip(store.chunks, store.vectors, strict=True):
                    if c.content_hash in keep:
                        f_chunks.append(c)
                        f_vecs.append(v)
                search_store = IndexStore(
                    embed_model=store.embed_model,
                    chunks=f_chunks,
                    vectors=f_vecs,
                    file_meta=store.file_meta,
                )

            if source_file and source_file.strip():
                search_store = filter_store_by_source_file(search_store, source_file)

            retrieval_query = build_retrieval_query(message, prior_history)
            embedder = Embedder(self.settings)
            if (
                self.settings.fake_mode
                and search_store.vectors
                and len(search_store.vectors[0]) != 384
            ):
                query_vec = embedder.embed_texts(
                    [retrieval_query], is_query=True, dim=len(search_store.vectors[0])
                )[0]
            else:
                query_vec = embedder.embed_texts([retrieval_query], is_query=True)[0]
            hits = hybrid_search(
                search_store,
                query_vec,
                query_text=retrieval_query,
                top_k=self.settings.top_k,
                threshold=self.settings.similarity_threshold,
            )
            if not hits and source_file and source_file.strip() and search_store.chunks:
                hits = hybrid_search(
                    search_store,
                    query_vec,
                    query_text=retrieval_query,
                    top_k=self.settings.top_k,
                    threshold=0.0,
                )
        except Exception as exc:
            return ChatResponse(
                status="error",
                answer="",
                citations=[],
                chunks=[],
                history=prior_history,
                error={"type": type(exc).__name__, "message": str(exc)},
            )

        gen_history = [{"role": t.role, "content": t.content} for t in prior_history[-4:]]
        gen_resp = AnswerGenerator(self.settings).generate(message, hits, history=gen_history)
        if gen_resp.status == "error":
            return ChatResponse(
                status="error",
                answer="",
                citations=[],
                chunks=[],
                history=prior_history,
                error=gen_resp.error,
            )

        rel_lookup = {
            (h.chunk.doc_file, h.chunk.heading): (h.chunk.rel_path or h.chunk.doc_file)
            for h in hits
        }
        citations = [
            {
                "doc_file": c["doc_file"],
                "heading": c["heading"],
                "rel_path": rel_lookup.get((c["doc_file"], c["heading"]), c["doc_file"]),
            }
            for c in gen_resp.citations
        ]
        chunk_previews = [
            {
                "doc_file": h.chunk.doc_file,
                "heading": h.chunk.heading,
                "rel_path": h.chunk.rel_path or h.chunk.doc_file,
                "text": h.chunk.text,
                "score": round(h.score, 4),
            }
            for h in hits
        ]
        updated_history = prior_history + [
            ChatTurn(role="user", content=message.strip()),
            ChatTurn(role="assistant", content=gen_resp.answer, citations=citations),
        ]
        return ChatResponse(
            status=gen_resp.status,
            answer=gen_resp.answer,
            citations=citations,
            chunks=chunk_previews,
            history=updated_history,
        )


class ChatSession:
    """Stateful multi-turn chat session for the `prep chat` CLI REPL."""

    def __init__(self, settings: Settings, topic: str | None = None) -> None:
        self.engine = ChatEngine(settings)
        self.topic: str | None = topic.strip() if topic and topic.strip() else None
        self.history: list[ChatTurn] = []

    def clear(self) -> None:
        self.history = []

    def set_topic(self, topic: str | None) -> None:
        self.topic = topic.strip() if topic and topic.strip() else None

    def send(self, message: str) -> ChatResponse:
        resp = self.engine.reply(message, history=self.history, topic=self.topic)
        if resp.status != "error":
            self.history = resp.history
        return resp
