"""Unit tests for prep_buddy.search."""

from __future__ import annotations

from pathlib import Path

from prep_buddy.chunker import DocChunk
from prep_buddy.search import IndexStore


def test_index_store_save_and_load(tmp_path: Path) -> None:
    index_path = tmp_path / "index.json"
    chunks = [
        DocChunk(doc_file="a.md", heading="# Title", text="hello world", content_hash="h1"),
    ]
    vectors = [[1.0, 0.0, 0.0]]
    store = IndexStore(embed_model="fake", chunks=chunks, vectors=vectors)
    store.save(index_path)

    loaded = IndexStore.load(index_path)
    assert loaded.embed_model == "fake"
    assert len(loaded.chunks) == 1
    assert loaded.chunks[0].doc_file == "a.md"
    assert loaded.chunks[0].heading == "# Title"
    assert loaded.vectors == [[1.0, 0.0, 0.0]]


def test_cosine_search_top_k_and_threshold() -> None:
    chunks = [
        DocChunk(doc_file="a.md", heading="## A", text="alpha", content_hash="h1"),
        DocChunk(doc_file="b.md", heading="## B", text="beta", content_hash="h2"),
        DocChunk(doc_file="c.md", heading="## C", text="gamma", content_hash="h3"),
    ]
    vectors = [
        [1.0, 0.0, 0.0],
        [0.6, 0.8, 0.0],
        [0.0, 0.0, 1.0],
    ]
    store = IndexStore(embed_model="fake", chunks=chunks, vectors=vectors)

    hits = store.search([1.0, 0.0, 0.0], top_k=2, threshold=0.5)
    assert [h.chunk.doc_file for h in hits] == ["a.md", "b.md"]
    assert hits[0].score > hits[1].score

    # Below threshold returns empty
    no_hits = store.search([0.0, 1.0, 0.0], top_k=2, threshold=0.95)
    assert no_hits == []

