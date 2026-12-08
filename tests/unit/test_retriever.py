"""Unit tests for prep_buddy.retriever hybrid lexical/filename scoring."""

from __future__ import annotations

from prep_buddy.chunker import DocChunk
from prep_buddy.retriever import hybrid_search
from prep_buddy.search import IndexStore


def test_hybrid_search_boosts_matching_filename_and_distinctive_tokens() -> None:
    chunks = [
        DocChunk(
            doc_file="Concept - Memory Management & Sorting Basics.md",
            heading="## Types",
            text="long and int types in Java.",
            content_hash="h1",
        ),
        DocChunk(
            doc_file="AG Pairs.md",
            heading="## Constraints and Observations",
            text="For N = 10^5, the maximum number of AG pairs overflows int, so ans must be long.",
            content_hash="h2",
        ),
    ]
    # Give the non-AG chunk a slightly higher raw cosine score than AG Pairs.md
    vectors = [
        [0.95, 0.31],
        [0.90, 0.43],
    ]
    store = IndexStore(embed_model="fake", chunks=chunks, vectors=vectors)

    hits = hybrid_search(
        store=store,
        query_vector=[1.0, 0.0],
        query_text='In the Special Subsequences "AG" problem, why must ans be long?',
        top_k=2,
        threshold=0.25,
    )

    assert len(hits) == 2
    assert hits[0].chunk.doc_file == "AG Pairs.md"


def test_hybrid_search_does_not_boost_unrelated_not_in_docs_queries() -> None:
    chunks = [
        DocChunk(
            doc_file="AG Pairs.md",
            heading="## Optimal",
            text="Count AG pairs in O(N) time.",
            content_hash="h1",
        ),
    ]
    vectors = [[0.1, 0.99]]
    store = IndexStore(embed_model="fake", chunks=chunks, vectors=vectors)

    hits = hybrid_search(
        store=store,
        query_vector=[1.0, 0.0],
        query_text="How does Dijkstra's shortest path algorithm work?",
        top_k=5,
        threshold=0.25,
    )

    assert hits == []


def test_hybrid_search_boosts_rare_tokens_even_when_cosine_is_0_08() -> None:
    chunks = [
        DocChunk(
            doc_file="Contest 1 - Notes & Takeaways.md",
            heading="## Overflow",
            text="Watch out for overflow in loops.",
            content_hash="h1",
        ),
        DocChunk(
            doc_file="Concept - Bit Manipulation Basics.md",
            heading="## 3. Signed Representation, Bit Ranges & Overflow",
            text="In long c = a * b, a * b overflows in 32-bit int before widening; cast (long) a * b.",
            content_hash="h2",
        ),
    ]
    # Give Contest 1 higher raw cosine, and Bit Manipulation low cosine (0.08 > 0.05)
    vectors = [
        [0.26, 0.965],
        [0.08, 0.996],
    ]
    store = IndexStore(embed_model="fake", chunks=chunks, vectors=vectors)

    hits = hybrid_search(
        store=store,
        query_vector=[1.0, 0.0],
        query_text="Why does long c = a * b still risk int overflow, and how do you cast to prevent it?",
        top_k=5,
        threshold=0.25,
    )

    assert len(hits) >= 1
    assert hits[0].chunk.doc_file == "Concept - Bit Manipulation Basics.md"


def test_hybrid_search_includes_sibling_chunks_of_small_top_file() -> None:
    chunks = [
        DocChunk(doc_file="binary-search-basics.md", heading="## Problem Statement", text="Sorted array.", content_hash="h1"),
        DocChunk(doc_file="binary-search-basics.md", heading="### Intuition", text="Halve range.", content_hash="h2"),
        DocChunk(doc_file="binary-search-basics.md", heading="### Java Code", text="int mid = l + (r - l) / 2;", content_hash="h3"),
        DocChunk(doc_file="binary-search-basics.md", heading="### Complexity", text="Time Complexity: O(log N), Space: O(1).", content_hash="h4"),
        DocChunk(doc_file="binary-search-basics.md", heading="## Key Learnings", text="Avoid integer overflow with l + (r - l) / 2.", content_hash="h5"),
    ]
    # Only Key Learnings has high cosine; Complexity has 0.0 cosine
    vectors = [
        [0.0, 1.0],
        [0.0, 1.0],
        [0.0, 1.0],
        [0.0, 1.0],
        [1.0, 0.0],
    ]
    store = IndexStore(embed_model="fake", chunks=chunks, vectors=vectors)

    hits = hybrid_search(
        store=store,
        query_vector=[1.0, 0.0],
        query_text="How to compute mid to avoid integer overflow?",
        top_k=2,
        threshold=0.25,
    )

    headings = {h.chunk.heading for h in hits}
    assert "### Complexity" in headings
    assert "## Key Learnings" in headings

