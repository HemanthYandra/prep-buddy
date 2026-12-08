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


def test_hybrid_search_prefers_concept_note_over_mistake_note() -> None:
    chunks = [
        DocChunk(
            doc_file="Mistake - Array Boundaries, In-Place Mutation & Overflow.md",
            heading="## Why It Failed",
            text="Java evaluates int * int in 32-bit int before widening to long, causing overflow.",
            content_hash="h1",
        ),
        DocChunk(
            doc_file="Concept - Bit Manipulation Basics.md",
            heading="## 3. Signed Representation, Bit Ranges & Overflow",
            text="In long c = a * b, a * b overflows in 32-bit int before widening to long; cast (long) a * b.",
            content_hash="h2",
        ),
    ]
    # Give Mistake note slightly higher raw cosine than Concept note
    vectors = [
        [0.85, 0.52],
        [0.80, 0.60],
    ]
    store = IndexStore(embed_model="fake", chunks=chunks, vectors=vectors)

    hits = hybrid_search(
        store=store,
        query_vector=[1.0, 0.0],
        query_text="In Java, why does long c = a * b still risk integer overflow when a and b are int?",
        top_k=5,
        threshold=0.25,
    )

    assert hits[0].chunk.doc_file == "Concept - Bit Manipulation Basics.md"


def test_hybrid_search_surfaces_concept_strings_for_ascii_concatenation() -> None:
    chunks = [
        DocChunk(
            doc_file="Alice and Capitalizing.md",
            heading="## Approach",
            text="Convert ASCII characters in Java.",
            content_hash="h1",
        ),
        DocChunk(
            doc_file="Concept - Strings & Immutability.md",
            heading="## ASCII & Case Toggling",
            text="ASCII difference is 32. Repeated += on String in a loop degrades to O(N^2); use StringBuilder or char[].",
            content_hash="h2",
        ),
        DocChunk(
            doc_file="Concept - Strings & Immutability.md",
            heading="## String Immutability & `StringBuilder`",
            text="String is immutable; use StringBuilder for incremental appends.",
            content_hash="h3",
        ),
    ]
    vectors = [
        [0.78, 0.62],
        [0.75, 0.66],
        [0.40, 0.91],
    ]
    store = IndexStore(embed_model="fake", chunks=chunks, vectors=vectors)

    hits = hybrid_search(
        store=store,
        query_vector=[1.0, 0.0],
        query_text="What is the ASCII difference between uppercase and lowercase letters, and why avoid += String concatenation in a loop?",
        top_k=5,
        threshold=0.25,
    )

    assert hits[0].chunk.doc_file == "Concept - Strings & Immutability.md"
    assert any("String Immutability" in h.chunk.heading for h in hits)


def test_hybrid_search_expands_small_concept_file_even_when_second_in_top_hits() -> None:
    chunks = [
        DocChunk(
            doc_file="Toggle Case.md",
            heading="## Intuition",
            text="ASCII difference is 32.",
            content_hash="h1",
        ),
        DocChunk(
            doc_file="Concept - Strings & Immutability.md",
            heading="## ASCII & Case Toggling",
            text="ASCII difference is 32; repeated += on String degrades to O(N^2).",
            content_hash="h2",
        ),
        DocChunk(
            doc_file="Concept - Strings & Immutability.md",
            heading="## String Immutability & `StringBuilder`",
            text="String is immutable; use StringBuilder or char[].",
            content_hash="h3",
        ),
    ]
    vectors = [
        [0.95, 0.31],
        [0.80, 0.60],
        [0.0, 1.0],
    ]
    store = IndexStore(embed_model="fake", chunks=chunks, vectors=vectors)

    hits = hybrid_search(
        store=store,
        query_vector=[1.0, 0.0],
        query_text="ASCII difference 32",
        top_k=5,
        threshold=0.25,
    )

    assert any("String Immutability" in h.chunk.heading for h in hits)


def test_hybrid_search_expands_concept_file_up_to_12_chunks() -> None:
    chunks = [
        DocChunk(
            doc_file="Concept - Strings & Immutability.md",
            heading=f"## Section {i}",
            text="String immutability and StringBuilder." if i == 9 else f"Section {i} content.",
            content_hash=f"h{i}",
        )
        for i in range(10)
    ]
    vectors = [[1.0, 0.0]] + [[0.0, 1.0]] * 9
    store = IndexStore(embed_model="fake", chunks=chunks, vectors=vectors)

    hits = hybrid_search(
        store=store,
        query_vector=[1.0, 0.0],
        query_text="String immutability",
        top_k=2,
        threshold=0.25,
    )

    assert len(hits) == 10
    assert any(h.chunk.heading == "## Section 9" for h in hits)


def test_hybrid_search_expands_concept_file_at_rank_4_even_behind_other_concept_file() -> None:
    chunks = [
        DocChunk(doc_file="Other1.md", heading="## A", text="alpha", content_hash="h1"),
        DocChunk(doc_file="Concept - First.md", heading="## B", text="beta", content_hash="h2"),
        DocChunk(doc_file="Other2.md", heading="## C", text="gamma", content_hash="h3"),
        DocChunk(
            doc_file="Concept - Strings & Immutability.md",
            heading="## ASCII & Case Toggling",
            text="ASCII difference is 32.",
            content_hash="h4",
        ),
        DocChunk(
            doc_file="Concept - Strings & Immutability.md",
            heading="## String Immutability & `StringBuilder`",
            text="String is immutable; use StringBuilder or char[].",
            content_hash="h5",
        ),
    ]
    vectors = [
        [0.95, 0.31],
        [0.90, 0.43],
        [0.85, 0.52],
        [0.80, 0.60],
        [0.0, 1.0],
    ]
    store = IndexStore(embed_model="fake", chunks=chunks, vectors=vectors)

    hits = hybrid_search(
        store=store,
        query_vector=[1.0, 0.0],
        query_text="unrelated",
        top_k=4,
        threshold=0.25,
    )

    assert any("String Immutability" in h.chunk.heading for h in hits)


def test_hybrid_search_raises_clear_error_on_dimension_mismatch() -> None:
    import pytest

    chunks = [DocChunk(doc_file="a.md", heading="## H", text="text", content_hash="h1")]
    store = IndexStore(embed_model="fastembed:BAAI/bge-small-en-v1.5", chunks=chunks, vectors=[[1.0] * 384])

    with pytest.raises(ValueError, match="dimension mismatch"):
        hybrid_search(store=store, query_vector=[1.0] * 256, query_text="test", top_k=5, threshold=0.25)


def test_hybrid_search_retrieves_equilibrium_index_optimal_for_nl_question() -> None:
    # Build >12 chunks for Equilibrium Index so small-file expansion alone doesn't trigger
    eq_chunks = [
        DocChunk(
            doc_file="Equilibrium Index of an Array.md",
            heading=f"## Filler {i}",
            text="Array index element.",
            content_hash=f"eq_f{i}",
        )
        for i in range(13)
    ] + [
        DocChunk(
            doc_file="Equilibrium Index of an Array.md",
            heading="### Complexity",
            text="Time Complexity: O(N), Space Complexity: O(1).",
            content_hash="eq_comp",
        ),
        DocChunk(
            doc_file="Equilibrium Index of an Array.md",
            heading="## Optimal",
            text="Compute totalSum and leftSum, then rightSum = totalSum - leftSum - A[i].",
            content_hash="eq_opt",
        ),
    ]
    other_chunks = [
        DocChunk(
            doc_file=f"Other {i}.md",
            heading="### Complexity",
            text="Time Complexity: O(N), Space Complexity: O(1).",
            content_hash=f"oth_{i}",
        )
        for i in range(5)
    ]
    all_chunks = other_chunks + eq_chunks
    vectors = [[0.9, 0.43]] * 5 + [[0.2, 0.98]] * 13 + [[0.85, 0.52], [0.2, 0.98]]
    store = IndexStore(embed_model="fake", chunks=all_chunks, vectors=vectors)

    hits = hybrid_search(
        store=store,
        query_vector=[1.0, 0.0],
        query_text="How do you find Equilibrium Index in O(N) time and O(1) space?",
        top_k=5,
        threshold=0.25,
    )

    assert hits[0].chunk.doc_file == "Equilibrium Index of an Array.md"
    assert any(h.chunk.heading == "## Optimal" for h in hits)


def test_hybrid_search_source_file_restricts_to_exact_note() -> None:
    chunks = [
        DocChunk(
            doc_file="NoteA.md",
            rel_path="Patterns/NoteA.md",
            heading="## Core",
            text="Sliding window tracks a contiguous subarray.",
            content_hash="ha",
        ),
        DocChunk(
            doc_file="NoteB.md",
            rel_path="Patterns/NoteB.md",
            heading="## Core",
            text="Sliding window tracks a contiguous subarray with hash map.",
            content_hash="hb",
        ),
    ]
    store = IndexStore(
        embed_model="fake",
        chunks=chunks,
        vectors=[[1.0, 0.0], [1.0, 0.0]],
    )

    scoped = hybrid_search(
        store=store,
        query_vector=[1.0, 0.0],
        query_text="Sliding window",
        top_k=5,
        threshold=0.25,
        source_file="Patterns/NoteA.md",
    )
    assert len(scoped) == 1
    assert scoped[0].chunk.rel_path == "Patterns/NoteA.md"

    unscoped = hybrid_search(
        store=store,
        query_vector=[1.0, 0.0],
        query_text="Sliding window",
        top_k=5,
        threshold=0.25,
    )
    assert len(unscoped) == 2


