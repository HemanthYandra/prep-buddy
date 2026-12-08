"""Unit tests for prep_buddy.chat."""

from __future__ import annotations

from pathlib import Path

from prep_buddy.chunker import DocChunk
from prep_buddy.config import Settings
from prep_buddy.embeddings import Embedder
from prep_buddy.search import IndexStore
from prep_buddy.chat import ChatEngine, ChatSession, ChatTurn, build_retrieval_query


def _build_chat_settings(tmp_path: Path) -> Settings:
    settings = Settings(
        gemini_api_key=None,
        fake_mode=True,
        embed_provider="fastembed",
        embed_model="BAAI/bge-small-en-v1.5",
        gen_model="gemini-3.5-flash-lite",
        docs_dir=tmp_path / "docs",
        index_path=tmp_path / "index.json",
        cache_path=tmp_path / "embed_cache.json",
        similarity_threshold=0.22,
    )
    chunks = [
        DocChunk(
            doc_file="Max Sum Contiguous Subarray.md",
            rel_path="02. Advanced Module/Max Sum Contiguous Subarray.md",
            heading="## Optimal",
            text="Kadane algorithm tracks currSum and maxSum, resetting currSum = 0 when negative.",
            content_hash="h_kadane_opt",
        ),
        DocChunk(
            doc_file="Max Sum Contiguous Subarray.md",
            rel_path="02. Advanced Module/Max Sum Contiguous Subarray.md",
            heading="### Complexity",
            text="Kadane algorithm runs in O(N) time and O(1) space.",
            content_hash="h_kadane_comp",
        ),
        DocChunk(
            doc_file="Concept - Strings & Immutability.md",
            rel_path="01. Intermediate Module/04. Strings/Concept - Strings & Immutability.md",
            heading="## String Immutability & `StringBuilder`",
            text="Java String objects are immutable; use StringBuilder or char[] inside loops.",
            content_hash="h_strings",
        ),
    ]
    embedder = Embedder(settings)
    vecs = embedder.embed_texts([f"{c.doc_file}\n{c.heading}\n{c.text}" for c in chunks])
    IndexStore(embed_model="fake", chunks=chunks, vectors=vecs).save(settings.index_path)
    return settings


def test_build_retrieval_query_combines_recent_user_turns() -> None:
    history = [
        ChatTurn(role="user", content="How does Kadane algorithm work?"),
        ChatTurn(role="assistant", content="It tracks currSum and maxSum."),
    ]
    combined = build_retrieval_query("What is its time and space complexity?", history)
    assert "Kadane" in combined
    assert "complexity" in combined


def test_chat_engine_resolves_followup_and_handles_not_found(tmp_path: Path) -> None:
    settings = _build_chat_settings(tmp_path)
    engine = ChatEngine(settings)

    # Turn 1
    r1 = engine.reply("How does Kadane algorithm work?", history=[])
    assert r1.status == "answered"
    assert r1.citations[0]["doc_file"] == "Max Sum Contiguous Subarray.md"
    assert len(r1.history) == 2

    # Turn 2 follow-up using pronoun "its"
    r2 = engine.reply("What is its time and space complexity?", history=r1.history)
    assert r2.status == "answered"
    assert r2.citations[0]["doc_file"] == "Max Sum Contiguous Subarray.md"
    assert len(r2.history) == 4

    # Turn 2b follow-up without pronouns ("java code" / "optimal algorithm")
    r2b = engine.reply("can you please give me the java code?", history=r1.history)
    assert r2b.status == "answered"
    assert r2b.citations[0]["doc_file"] == "Max Sum Contiguous Subarray.md"

    r2c = engine.reply("Could you please give me the optimal algorithm?", history=r1.history)
    assert r2c.status == "answered"
    assert r2c.citations[0]["doc_file"] == "Max Sum Contiguous Subarray.md"

    # Turn 3 completely absent topic -> not_found
    r3 = engine.reply("Explain Dijkstra priority queue relaxation.", history=r2.history)
    assert r3.status == "not_found"
    assert r3.citations == []


def test_chat_session_clear_and_topic_switching(tmp_path: Path) -> None:
    settings = _build_chat_settings(tmp_path)
    session = ChatSession(settings, topic="Strings")

    r1 = session.send("Why use StringBuilder?")
    assert r1.status == "answered"
    assert r1.citations[0]["doc_file"] == "Concept - Strings & Immutability.md"
    assert len(session.history) == 2

    session.clear()
    assert session.history == []

    session.set_topic("Advanced Module")
    r2 = session.send("How does Kadane algorithm work?")
    assert r2.status == "answered"
    assert r2.citations[0]["doc_file"] == "Max Sum Contiguous Subarray.md"


def test_followup_example_anchors_prefix_sum_and_returns_answered(tmp_path: Path) -> None:
    settings = Settings(
        gemini_api_key=None,
        fake_mode=True,
        embed_provider="fastembed",
        embed_model="BAAI/bge-small-en-v1.5",
        gen_model="gemini-3.5-flash-lite",
        docs_dir=tmp_path / "docs",
        index_path=tmp_path / "index.json",
        cache_path=tmp_path / "embed_cache.json",
        similarity_threshold=0.22,
    )
    chunks = [
        DocChunk(
            doc_file="Concept - Prefix Sum.md",
            rel_path="01. Intermediate Module/01. Prefix Sum/Concept - Prefix Sum.md",
            heading="## Core Idea & Mental Model",
            text="Prefix sum precomputes cumulative sums so range sum queries run in O(1).",
            content_hash="ps_idea",
        ),
        DocChunk(
            doc_file="Concept - Prefix Sum.md",
            rel_path="01. Intermediate Module/01. Prefix Sum/Concept - Prefix Sum.md",
            heading="## Examples & Dry Run",
            text="Input: A = [2, 4, 6], query(1, 2). Formula: ps[R] - ps[L-1] = 12 - 2 = 10. Output: 10.",
            content_hash="ps_ex",
        ),
    ]
    embedder = Embedder(settings)
    vecs = embedder.embed_texts([f"{c.doc_file}\n{c.heading}\n{c.text}" for c in chunks])
    IndexStore(embed_model="fake", chunks=chunks, vectors=vecs).save(settings.index_path)

    engine = ChatEngine(settings)
    r1 = engine.reply("Could you please give me the intuition of prefix sum?")
    assert r1.status == "answered"
    assert r1.citations[0]["doc_file"] == "Concept - Prefix Sum.md"

    anchored_query = build_retrieval_query("can you give me an example?", r1.history)
    assert "prefix sum" in anchored_query.lower()
    assert "examples" in anchored_query.lower()

    r2 = engine.reply("can you give me an example?", history=r1.history)
    assert r2.status == "answered"
    assert r2.citations[0]["doc_file"] == "Concept - Prefix Sum.md"
