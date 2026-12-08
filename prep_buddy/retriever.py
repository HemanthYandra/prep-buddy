"""Hybrid cosine similarity + IDF/filename lexical retrieval over IndexStore."""

from __future__ import annotations

import re
from collections import Counter
from pathlib import Path

import numpy as np

from prep_buddy.search import IndexStore, SearchHit

_TOKEN_RE = re.compile(r"[a-z0-9_^]+")
_SMALL_FILE_MAX_CHUNKS = 6
_STOPWORDS = {
    "the", "and", "for", "that", "with", "this", "from", "are", "was", "were",
    "what", "when", "where", "which", "who", "whom", "whose", "why", "how",
    "can", "could", "should", "would", "must", "does", "did", "not", "into",
    "use", "used", "using", "you", "your", "all", "any", "its", "than", "then",
    "problem", "algorithm", "explain", "answer", "variable", "data", "type",
}


def _distinctive_tokens(text: str) -> set[str]:
    return {
        tok
        for tok in _TOKEN_RE.findall(text.lower())
        if len(tok) >= 2 and tok not in _STOPWORDS
    }


def _chunk_token_sets(store: IndexStore) -> tuple[list[set[str]], Counter[str]]:
    body_sets: list[set[str]] = []
    df: Counter[str] = Counter()
    for chunk in store.chunks:
        tokens = set(_TOKEN_RE.findall(f"{chunk.doc_file} {chunk.heading} {chunk.text}".lower()))
        body_sets.append(tokens)
        for tok in tokens:
            df[tok] += 1
    return body_sets, df


def _lexical_boost(
    query_tokens: set[str],
    doc_file: str,
    heading: str,
    chunk_tokens: set[str],
    df: Counter[str],
    total_chunks: int,
) -> float:
    if not query_tokens:
        return 0.0
    stem_tokens = set(_TOKEN_RE.findall(Path(doc_file).stem.lower()))
    heading_tokens = set(_TOKEN_RE.findall(heading.lower()))

    filename_matches = len(query_tokens & stem_tokens)
    heading_matches = len(query_tokens & heading_tokens)
    body_matches = query_tokens & chunk_tokens

    rare_cutoff = max(1, int(0.08 * total_chunks))
    rare_matches = sum(1 for tok in body_matches if df.get(tok, 0) <= rare_cutoff)
    common_matches = len(body_matches) - rare_matches

    boost = min(0.32, filename_matches * 0.16)
    boost += min(0.12, heading_matches * 0.06)
    boost += min(0.24, rare_matches * 0.08)
    boost += min(0.06, common_matches * 0.02)
    return boost


def hybrid_search(
    store: IndexStore,
    query_vector: list[float],
    query_text: str = "",
    top_k: int = 10,
    threshold: float = 0.25,
) -> list[SearchHit]:
    """Rank chunks by cosine similarity plus IDF/filename lexical boost."""
    if not store.chunks or not store.vectors:
        return []

    matrix = np.asarray(store.vectors, dtype=np.float32)
    q = np.asarray(query_vector, dtype=np.float32)
    q_norm = float(np.linalg.norm(q))
    if q_norm > 0:
        q = q / q_norm

    mat_norms = np.linalg.norm(matrix, axis=1, keepdims=True)
    mat_norms = np.where(mat_norms == 0, 1.0, mat_norms)
    cosine_scores = (matrix / mat_norms) @ q

    query_tokens = _distinctive_tokens(query_text) if query_text else set()
    chunk_token_sets, df = _chunk_token_sets(store) if query_tokens else ([], Counter())
    total_chunks = len(store.chunks)

    scored: list[SearchHit] = []
    for idx, chunk in enumerate(store.chunks):
        cos = float(cosine_scores[idx])
        boost = (
            _lexical_boost(
                query_tokens,
                chunk.doc_file,
                chunk.heading,
                chunk_token_sets[idx],
                df,
                total_chunks,
            )
            if query_tokens and cos > 0.05
            else 0.0
        )
        total_score = cos + boost
        if total_score >= threshold:
            scored.append(SearchHit(chunk=chunk, score=total_score))

    scored.sort(key=lambda h: h.score, reverse=True)
    top_hits = scored[:top_k]

    # Include all sibling chunks of a top-matched small file so trailing sections (e.g. Complexity)
    # are never cut off.
    if top_hits:
        top_file = top_hits[0].chunk.doc_file
        file_chunks = [c for c in store.chunks if c.doc_file == top_file]
        if len(file_chunks) <= _SMALL_FILE_MAX_CHUNKS:
            present = {(h.chunk.doc_file, h.chunk.heading, h.chunk.content_hash) for h in top_hits}
            for sibling in file_chunks:
                key = (sibling.doc_file, sibling.heading, sibling.content_hash)
                if key not in present:
                    top_hits.append(SearchHit(chunk=sibling, score=top_hits[0].score))

    return top_hits
