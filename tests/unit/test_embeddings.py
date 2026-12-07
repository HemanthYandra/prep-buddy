"""Unit tests for prep_buddy.embeddings."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pytest

from prep_buddy.config import Settings
from prep_buddy.embeddings import Embedder


def _make_settings(tmp_path: Path, fake: bool = True) -> Settings:
    return Settings(
        gemini_api_key=None if fake else "dummy-test-key",
        fake_mode=fake,
        embed_model="gemini-embedding-1.0",
        gen_model="gemini-3.5-flash-lite",
        docs_dir=tmp_path / "docs",
        index_path=tmp_path / "index.json",
        cache_path=tmp_path / "embed_cache.json",
    )


def test_fake_embeddings_are_deterministic_and_normalized(tmp_path: Path) -> None:
    embedder = Embedder(_make_settings(tmp_path, fake=True))

    v1 = embedder.embed_texts(["Kadane algorithm maximum contiguous subarray"])[0]
    v2 = embedder.embed_texts(["Kadane algorithm maximum contiguous subarray"])[0]
    v_related = embedder.embed_texts(["maximum subarray sum Kadane"])[0]
    v_unrelated = embedder.embed_texts(["Consistent hashing virtual nodes ring"])[0]

    assert np.allclose(v1, v2)
    assert np.isclose(np.linalg.norm(v1), 1.0, atol=1e-5)
    assert float(np.dot(v1, v_related)) > float(np.dot(v1, v_unrelated))


def test_embed_cache_hits_and_misses(tmp_path: Path) -> None:
    settings = _make_settings(tmp_path, fake=True)
    embedder = Embedder(settings)

    texts = ["chunk alpha", "chunk beta"]
    hashes = ["hash_a", "hash_b"]
    vecs1, stats1 = embedder.embed_with_cache(texts, hashes)
    assert stats1 == {"hits": 0, "misses": 2}
    assert settings.cache_path.exists()

    # Second run with same hashes should hit cache
    embedder2 = Embedder(settings)
    vecs2, stats2 = embedder2.embed_with_cache(texts, hashes)
    assert stats2 == {"hits": 2, "misses": 0}
    assert np.allclose(vecs1, vecs2)


def test_live_mode_requires_api_key(tmp_path: Path) -> None:
    settings = Settings(
        gemini_api_key=None,
        fake_mode=False,
        embed_model="gemini-embedding-1.0",
        gen_model="gemini-3.5-flash-lite",
        docs_dir=tmp_path / "docs",
        index_path=tmp_path / "index.json",
        cache_path=tmp_path / "embed_cache.json",
    )
    embedder = Embedder(settings)
    with pytest.raises(RuntimeError, match="GEMINI_API_KEY"):
        embedder.embed_texts(["hello"])
