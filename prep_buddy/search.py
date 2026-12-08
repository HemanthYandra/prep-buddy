"""Local vector index persistence and numpy cosine similarity search."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

from prep_buddy.chunker import DocChunk


@dataclass
class SearchHit:
    """A retrieved chunk paired with its cosine similarity score."""

    chunk: DocChunk
    score: float


@dataclass
class IndexStore:
    """Persisted index.json containing chunks and L2-normalized embedding vectors."""

    embed_model: str
    chunks: list[DocChunk]
    vectors: list[list[float]]
    file_meta: dict[str, dict[str, object]] = field(default_factory=dict)

    def save(self, index_path: Path) -> None:
        index_path.parent.mkdir(parents=True, exist_ok=True)
        payload = {
            "embed_model": self.embed_model,
            "chunks": [c.to_dict() for c in self.chunks],
            "vectors": self.vectors,
            "file_meta": self.file_meta,
        }
        index_path.write_text(json.dumps(payload), encoding="utf-8")

    @classmethod
    def load(cls, index_path: Path) -> IndexStore:
        if not index_path.exists():
            raise FileNotFoundError(
                f"Index file not found at {index_path}. Run `prep index` first."
            )
        payload = json.loads(index_path.read_text(encoding="utf-8"))
        chunks = [DocChunk.from_dict(c) for c in payload["chunks"]]
        return cls(
            embed_model=payload["embed_model"],
            chunks=chunks,
            vectors=payload["vectors"],
            file_meta=dict(payload.get("file_meta", {})),
        )

    def search(
        self,
        query_vector: list[float],
        top_k: int = 5,
        threshold: float = 0.25,
    ) -> list[SearchHit]:
        """Return up to top_k chunks whose cosine similarity meets `threshold`."""
        if not self.chunks or not self.vectors:
            return []

        matrix = np.asarray(self.vectors, dtype=np.float32)
        q = np.asarray(query_vector, dtype=np.float32)
        q_norm = float(np.linalg.norm(q))
        if q_norm > 0:
            q = q / q_norm

        mat_norms = np.linalg.norm(matrix, axis=1, keepdims=True)
        mat_norms = np.where(mat_norms == 0, 1.0, mat_norms)
        matrix_normed = matrix / mat_norms

        scores = matrix_normed @ q
        ranked_indices = np.argsort(scores)[::-1]

        hits: list[SearchHit] = []
        for idx in ranked_indices[:top_k]:
            score = float(scores[idx])
            if score >= threshold:
                hits.append(SearchHit(chunk=self.chunks[int(idx)], score=score))
        return hits
