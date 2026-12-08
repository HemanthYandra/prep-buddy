"""Unit tests for prep_buddy.embeddings."""

from __future__ import annotations

from pathlib import Path
from types import SimpleNamespace
from unittest.mock import MagicMock

import numpy as np
import pytest

from prep_buddy.config import Settings
from prep_buddy.embeddings import Embedder


def _make_settings(
    tmp_path: Path,
    fake: bool = True,
    embed_provider: str = "gemini",
    embed_model: str = "gemini-embedding-001",
) -> Settings:
    return Settings(
        gemini_api_key=None if fake else "dummy-test-key",
        fake_mode=fake,
        embed_provider=embed_provider,
        embed_model=embed_model,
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

    assert v1 is not None
    assert np.allclose(v1, v2)
    assert len(v1) == 384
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
        embed_provider="gemini",
        embed_model="gemini-embedding-001",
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


def test_fastembed_provider_uses_text_embedding_and_normalizes(monkeypatch, tmp_path: Path) -> None:
    import sys

    created_models: list[str] = []

    class FakeTextEmbedding:
        def __init__(self, model_name: str) -> None:
            created_models.append(model_name)

        def embed(self, texts: list[str]):
            for idx, _ in enumerate(texts):
                yield np.array([3.0, 4.0], dtype=np.float32) if idx == 0 else np.array([0.0, 5.0], dtype=np.float32)

    monkeypatch.setitem(sys.modules, "fastembed", SimpleNamespace(TextEmbedding=FakeTextEmbedding))

    settings = _make_settings(
        tmp_path,
        fake=False,
        embed_provider="fastembed",
        embed_model="BAAI/bge-small-en-v1.5",
    )
    embedder = Embedder(settings)
    vecs = embedder.embed_texts(["first chunk", "second chunk"])

    assert created_models == ["BAAI/bge-small-en-v1.5"]
    assert len(vecs) == 2
    assert np.allclose(vecs[0], [0.6, 0.8], atol=1e-5)
    assert np.allclose(vecs[1], [0.0, 1.0], atol=1e-5)


def test_embed_cache_separates_providers_and_models(monkeypatch, tmp_path: Path) -> None:
    import json
    import sys

    class FakeTextEmbedding:
        def __init__(self, model_name: str) -> None:
            self.model_name = model_name

        def embed(self, texts: list[str]):
            for _ in texts:
                yield np.array([1.0, 0.0], dtype=np.float32)

    monkeypatch.setitem(sys.modules, "fastembed", SimpleNamespace(TextEmbedding=FakeTextEmbedding))

    fast_settings = _make_settings(
        tmp_path,
        fake=False,
        embed_provider="fastembed",
        embed_model="BAAI/bge-small-en-v1.5",
    )
    fast_embedder = Embedder(fast_settings)
    vecs_fast, stats_fast = fast_embedder.embed_with_cache(["hello"], ["hash1"])
    assert stats_fast == {"hits": 0, "misses": 1}

    gemini_settings = _make_settings(
        tmp_path,
        fake=False,
        embed_provider="gemini",
        embed_model="gemini-embedding-001",
    )
    gemini_embedder = Embedder(gemini_settings)
    mock_client = MagicMock()
    mock_client.models.embed_content.return_value = SimpleNamespace(
        embeddings=[SimpleNamespace(values=[0.0, 1.0])]
    )
    gemini_embedder._client = mock_client

    vecs_gemini, stats_gemini = gemini_embedder.embed_with_cache(["hello"], ["hash1"])
    assert stats_gemini == {"hits": 0, "misses": 1}
    assert not np.allclose(vecs_fast, vecs_gemini)

    cache = json.loads((tmp_path / "embed_cache.json").read_text(encoding="utf-8"))
    assert "fastembed:BAAI/bge-small-en-v1.5:hash1" in cache
    assert "gemini:gemini-embedding-001:hash1" in cache


def test_fastembed_replaces_gemini_model_name_with_bge_small(monkeypatch, tmp_path: Path) -> None:
    import sys

    created_models: list[str] = []

    class FakeTextEmbedding:
        def __init__(self, model_name: str) -> None:
            created_models.append(model_name)

        def embed(self, texts: list[str]):
            for _ in texts:
                yield np.array([1.0, 0.0], dtype=np.float32)

    monkeypatch.setitem(sys.modules, "fastembed", SimpleNamespace(TextEmbedding=FakeTextEmbedding))

    settings = _make_settings(
        tmp_path,
        fake=False,
        embed_provider="fastembed",
        embed_model="gemini-embedding-001",
    )
    embedder = Embedder(settings)
    vecs = embedder.embed_texts(["hello"])

    assert created_models == ["BAAI/bge-small-en-v1.5"]
    assert len(vecs) == 1


def test_fastembed_prepends_bge_query_prefix_only_when_is_query_true(monkeypatch, tmp_path: Path) -> None:
    import sys

    seen_batches: list[list[str]] = []

    class FakeTextEmbedding:
        def __init__(self, model_name: str) -> None:
            self.model_name = model_name

        def embed(self, texts: list[str]):
            seen_batches.append(list(texts))
            for _ in texts:
                yield np.array([1.0, 0.0], dtype=np.float32)

    monkeypatch.setitem(sys.modules, "fastembed", SimpleNamespace(TextEmbedding=FakeTextEmbedding))

    settings = _make_settings(
        tmp_path,
        fake=False,
        embed_provider="fastembed",
        embed_model="BAAI/bge-small-en-v1.5",
    )
    embedder = Embedder(settings)

    embedder.embed_texts(["doc passage"], is_query=False)
    embedder.embed_texts(["user question"], is_query=True)

    assert seen_batches[0] == ["doc passage"]
    assert seen_batches[1] == [
        "Represent this sentence for searching relevant passages: user question"
    ]



