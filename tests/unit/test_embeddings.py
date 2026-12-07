"""Unit tests for prep_buddy.embeddings."""

from __future__ import annotations

from pathlib import Path
from types import SimpleNamespace
from unittest.mock import MagicMock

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


def test_live_batching_up_to_50_strings_with_inter_batch_sleep(monkeypatch, tmp_path: Path) -> None:
    embedder = Embedder(_make_settings(tmp_path, fake=False))
    mock_client = MagicMock()
    sleeps: list[float] = []
    monkeypatch.setattr("prep_buddy.embeddings.time.sleep", lambda s: sleeps.append(s))

    def fake_embed_content(model: str, contents: list[str]):
        embs = [SimpleNamespace(values=[float(i + 1), 0.0]) for i, _ in enumerate(contents)]
        return SimpleNamespace(embeddings=embs)

    mock_client.models.embed_content.side_effect = fake_embed_content
    embedder._client = mock_client

    texts = [f"chunk {i}" for i in range(105)]
    vecs = embedder.embed_texts(texts)

    assert len(vecs) == 105
    assert mock_client.models.embed_content.call_count == 3
    batch_sizes = [
        len(call.kwargs["contents"]) for call in mock_client.models.embed_content.call_args_list
    ]
    assert batch_sizes == [50, 50, 5]
    # Sleep 2.0s between consecutive batches (2 gaps for 3 batches)
    assert sleeps == [2.0, 2.0]


def test_fake_mode_skips_inter_batch_sleep(monkeypatch, tmp_path: Path) -> None:
    embedder = Embedder(_make_settings(tmp_path, fake=True))
    sleeps: list[float] = []
    monkeypatch.setattr("prep_buddy.embeddings.time.sleep", lambda s: sleeps.append(s))

    texts = [f"chunk {i}" for i in range(105)]
    vecs = embedder.embed_texts(texts)

    assert len(vecs) == 105
    assert sleeps == []


def test_live_retries_on_429_resource_exhausted(monkeypatch, tmp_path: Path) -> None:
    embedder = Embedder(_make_settings(tmp_path, fake=False))
    mock_client = MagicMock()
    sleeps: list[float] = []
    monkeypatch.setattr("prep_buddy.embeddings.time.sleep", lambda s: sleeps.append(s))

    ok_resp = SimpleNamespace(embeddings=[SimpleNamespace(values=[1.0, 0.0])])
    mock_client.models.embed_content.side_effect = [
        RuntimeError("429 RESOURCE_EXHAUSTED: rate limit"),
        RuntimeError("429 RESOURCE_EXHAUSTED: rate limit"),
        ok_resp,
    ]
    embedder._client = mock_client

    vecs = embedder.embed_texts(["hello"])

    assert len(vecs) == 1
    assert mock_client.models.embed_content.call_count == 3
    assert sleeps == [60, 60]


def test_live_raises_after_max_retries_on_429(monkeypatch, tmp_path: Path) -> None:
    embedder = Embedder(_make_settings(tmp_path, fake=False))
    mock_client = MagicMock()
    sleeps: list[float] = []
    monkeypatch.setattr("prep_buddy.embeddings.time.sleep", lambda s: sleeps.append(s))

    mock_client.models.embed_content.side_effect = RuntimeError("429 RESOURCE_EXHAUSTED")
    embedder._client = mock_client

    with pytest.raises(RuntimeError, match="429 RESOURCE_EXHAUSTED"):
        embedder.embed_texts(["hello"])

    assert mock_client.models.embed_content.call_count == 4
    assert sleeps == [60, 60, 60]


def test_live_does_not_retry_non_rate_limit_error(monkeypatch, tmp_path: Path) -> None:
    embedder = Embedder(_make_settings(tmp_path, fake=False))
    mock_client = MagicMock()
    sleeps: list[float] = []
    monkeypatch.setattr("prep_buddy.embeddings.time.sleep", lambda s: sleeps.append(s))

    mock_client.models.embed_content.side_effect = ValueError("Invalid request")
    embedder._client = mock_client

    with pytest.raises(ValueError, match="Invalid request"):
        embedder.embed_texts(["hello"])

    assert mock_client.models.embed_content.call_count == 1
    assert sleeps == []

