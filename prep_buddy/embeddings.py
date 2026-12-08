"""Embedding adapter with google-genai, PREP_BUDDY_FAKE=1, and content-hash caching."""

from __future__ import annotations

import hashlib
import json
import re
import time
from pathlib import Path

import numpy as np

from prep_buddy.config import Settings

_FAKE_DIM = 384
_DEFAULT_FASTEMBED_MODEL = "BAAI/bge-small-en-v1.5"
_BGE_QUERY_PREFIX = "Represent this sentence for searching relevant passages: "
_BATCH_SIZE = 50
_INTER_BATCH_SLEEP_SECONDS = 2.0
_MAX_RETRIES = 3
_RETRY_BACKOFF_SECONDS = 60
_TOKEN_RE = re.compile(r"[a-z0-9_]+")


def _is_rate_limit_error(exc: Exception) -> bool:
    """Return True if exception represents a 429 / RESOURCE_EXHAUSTED rate-limit error."""
    if getattr(exc, "code", None) == 429:
        return True
    msg = str(exc).upper()
    return "429" in msg or "RESOURCE_EXHAUSTED" in msg


def _fake_embed(text: str, dim: int = _FAKE_DIM) -> list[float]:
    """Build a deterministic L2-normalized feature-hashed vector for offline testing."""
    target_dim = dim if dim > 0 else _FAKE_DIM
    vec = np.zeros(target_dim, dtype=np.float32)
    tokens = _TOKEN_RE.findall(text.lower())
    if not tokens:
        vec[0] = 1.0
        return vec.tolist()

    for tok in tokens:
        digest = hashlib.blake2b(tok.encode("utf-8"), digest_size=8).digest()
        idx = int.from_bytes(digest[:4], "little") % target_dim
        sign = 1.0 if (digest[4] & 1) == 0 else -1.0
        vec[idx] += sign

    norm = float(np.linalg.norm(vec))
    if norm > 0:
        vec /= norm
    else:
        vec[0] = 1.0
    return vec.tolist()


class Embedder:
    """Computes and caches text embeddings via google-genai or deterministic fake mode."""

    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self._client = None
        self._fastembed_model = None

    def _get_client(self):
        if self._client is None:
            if not self.settings.gemini_api_key:
                raise RuntimeError("GEMINI_API_KEY is required when PREP_BUDDY_FAKE=0.")
            from google import genai

            self._client = genai.Client(api_key=self.settings.gemini_api_key)
        return self._client

    def _resolve_fastembed_model(self) -> str:
        model = self.settings.embed_model.strip()
        if not model or model.lower().startswith("gemini-"):
            return _DEFAULT_FASTEMBED_MODEL
        return model

    def _get_fastembed_model(self):
        if self._fastembed_model is None:
            from fastembed import TextEmbedding

            self._fastembed_model = TextEmbedding(model_name=self._resolve_fastembed_model())
        return self._fastembed_model

    def _embed_fastembed(self, texts: list[str], is_query: bool = False) -> list[list[float]]:
        """Embed texts locally using fastembed TextEmbedding and L2-normalize."""
        model = self._get_fastembed_model()
        resolved_model = self._resolve_fastembed_model()
        inputs = (
            [f"{_BGE_QUERY_PREFIX}{t}" for t in texts]
            if is_query and resolved_model.lower().startswith("baai/bge-")
            else texts
        )
        vectors: list[list[float]] = []
        for raw_vec in model.embed(inputs):
            arr = np.asarray(raw_vec, dtype=np.float32)
            norm = float(np.linalg.norm(arr))
            if norm > 0:
                arr = arr / norm
            vectors.append(arr.tolist())
        return vectors

    def _embed_batch_with_retry(self, client, batch: list[str]):
        """Call embed_content on a batch with retry-with-backoff on 429 RESOURCE_EXHAUSTED."""
        for attempt in range(_MAX_RETRIES + 1):
            try:
                return client.models.embed_content(
                    model=self.settings.embed_model,
                    contents=batch,
                )
            except Exception as exc:
                if _is_rate_limit_error(exc) and attempt < _MAX_RETRIES:
                    time.sleep(_RETRY_BACKOFF_SECONDS)
                    continue
                raise

    def embed_texts(
        self, texts: list[str], is_query: bool = False, dim: int | None = None
    ) -> list[list[float]]:
        """Embed a list of texts into L2-normalized float vectors."""
        if not texts:
            return []
        if self.settings.fake_mode:
            target_dim = dim if dim and dim > 0 else _FAKE_DIM
            return [_fake_embed(t, dim=target_dim) for t in texts]
        if self.settings.embed_provider == "fastembed":
            return self._embed_fastembed(texts, is_query=is_query)

        client = self._get_client()
        vectors: list[list[float]] = []
        for start in range(0, len(texts), _BATCH_SIZE):
            if start > 0:
                time.sleep(_INTER_BATCH_SLEEP_SECONDS)
            batch = texts[start : start + _BATCH_SIZE]
            resp = self._embed_batch_with_retry(client, batch)
            for i in range(len(batch)):
                arr = np.asarray(resp.embeddings[i].values, dtype=np.float32)
                norm = float(np.linalg.norm(arr))
                if norm > 0:
                    arr = arr / norm
                vectors.append(arr.tolist())
        return vectors

    def load_cache(self) -> dict[str, list[float]]:
        """Load cached embeddings from `embed_cache.json`."""
        path: Path = self.settings.cache_path
        if not path.exists():
            return {}
        return json.loads(path.read_text(encoding="utf-8"))

    def save_cache(self, cache: dict[str, list[float]]) -> None:
        """Persist cached embeddings to `embed_cache.json`."""
        path: Path = self.settings.cache_path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(cache), encoding="utf-8")

    def embed_with_cache(
        self, texts: list[str], content_hashes: list[str]
    ) -> tuple[list[list[float]], dict[str, int]]:
        """Embed texts using content-hash cache, returning vectors and hit/miss stats."""
        cache = self.load_cache()
        effective_model = (
            self._resolve_fastembed_model()
            if self.settings.embed_provider == "fastembed"
            else self.settings.embed_model
        )
        model_tag = (
            "fake"
            if self.settings.fake_mode
            else f"{self.settings.embed_provider}:{effective_model}"
        )

        results: list[list[float] | None] = [None] * len(texts)
        miss_indices: list[int] = []
        miss_texts: list[str] = []

        for idx, (text, chash) in enumerate(zip(texts, content_hashes, strict=True)):
            key = f"{model_tag}:{chash}"
            if key in cache:
                results[idx] = cache[key]
            else:
                miss_indices.append(idx)
                miss_texts.append(text)

        if miss_texts:
            new_vecs = self.embed_texts(miss_texts)
            for idx, vec in zip(miss_indices, new_vecs, strict=True):
                key = f"{model_tag}:{content_hashes[idx]}"
                cache[key] = vec
                results[idx] = vec
            self.save_cache(cache)

        final_vecs = [v for v in results if v is not None]
        stats = {"hits": len(texts) - len(miss_indices), "misses": len(miss_indices)}
        return final_vecs, stats
