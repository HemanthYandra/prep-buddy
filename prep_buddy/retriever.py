"""Hybrid cosine similarity + IDF/filename lexical retrieval over IndexStore."""

from __future__ import annotations

import re
from collections import Counter
from pathlib import Path

import numpy as np

from prep_buddy.search import IndexStore, SearchHit

_TOKEN_RE = re.compile(r"[a-z0-9_^]+")
_SMALL_FILE_MAX_CHUNKS = 12
_STOPWORDS = {
    "the", "and", "for", "that", "with", "this", "from", "are", "was", "were",
    "what", "when", "where", "which", "who", "whom", "whose", "why", "how",
    "can", "could", "should", "would", "must", "does", "did", "not", "into",
    "use", "used", "using", "you", "your", "all", "any", "its", "than", "then",
    "find", "give", "show", "tell", "time", "space", "complexity",
    "problem", "algorithm", "explain", "answer", "variable", "data", "type",
}
_KEY_LARGE_FILE_HEADINGS = {
    "## Optimal",
    "## Constraints and Observations",
    "## Key Learnings",
    "## Core Idea & Mental Model",
}
_EXAMPLE_QUERY_RE = re.compile(r"\b(examples?|dry\s*run)\b", re.IGNORECASE)
_EXAMPLE_HEADING_RE = re.compile(r"\b(examples?|dry\s*run|formula)\b", re.IGNORECASE)
_EXAMPLE_BODY_RE = re.compile(
    r"(\b(?:examples?|dry\s*run|formula)\b|input:|output:)",
    re.IGNORECASE,
)


def _distinctive_tokens(text: str) -> set[str]:
    return {
        tok
        for tok in _TOKEN_RE.findall(text.lower())
        if len(tok) >= 2 and tok not in _STOPWORDS
    }


def _stem_variants(tokens: set[str]) -> set[str]:
    expanded = set(tokens)
    for tok in tokens:
        if len(tok) >= 5 and tok.endswith("s"):
            expanded.add(tok[:-1])
    return expanded


def _chunk_token_sets(store: IndexStore) -> tuple[list[set[str]], Counter[str]]:
    body_sets: list[set[str]] = []
    df: Counter[str] = Counter()
    for chunk in store.chunks:
        tokens = _stem_variants(
            set(_TOKEN_RE.findall(f"{chunk.doc_file} {chunk.heading} {chunk.text}".lower()))
        )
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
    chunk_text: str = "",
    is_example_query: bool = False,
) -> float:
    if not query_tokens:
        return 0.0
    stem_tokens = _stem_variants(set(_TOKEN_RE.findall(Path(doc_file).stem.lower())))
    heading_tokens = _stem_variants(set(_TOKEN_RE.findall(heading.lower())))
    expanded_query = _stem_variants(query_tokens)

    filename_matches = len(expanded_query & stem_tokens)
    heading_matches = len(expanded_query & heading_tokens)
    body_matches = expanded_query & chunk_tokens

    rare_cutoff = max(1, int(0.08 * total_chunks))
    rare_matches = sum(1 for tok in body_matches if df.get(tok, 0) <= rare_cutoff)
    common_matches = len(body_matches) - rare_matches

    boost = min(0.32, filename_matches * 0.16)
    boost += min(0.12, heading_matches * 0.06)
    boost += min(0.30, rare_matches * 0.10)
    boost += min(0.06, common_matches * 0.02)

    if body_matches or filename_matches or heading_matches:
        if doc_file.startswith("Concept - "):
            boost += 0.25
        elif doc_file.startswith("Mistake - "):
            boost -= 0.20

        if is_example_query:
            if _EXAMPLE_HEADING_RE.search(heading):
                boost += 0.22
            elif _EXAMPLE_BODY_RE.search(chunk_text):
                boost += 0.14

    return boost


def filter_store_by_source_file(store: IndexStore, source_file: str) -> IndexStore:
    """Return a sub-IndexStore restricted to chunks from the given relative path or filename."""
    target = source_file.strip()
    if not target:
        return store
    f_chunks = []
    f_vecs = []
    for c, v in zip(store.chunks, store.vectors, strict=True):
        if (c.rel_path or c.doc_file) == target or c.doc_file == target:
            f_chunks.append(c)
            f_vecs.append(v)
    return IndexStore(
        embed_model=store.embed_model,
        chunks=f_chunks,
        vectors=f_vecs,
        file_meta=store.file_meta,
    )


def hybrid_search(
    store: IndexStore,
    query_vector: list[float],
    query_text: str = "",
    top_k: int = 10,
    threshold: float = 0.25,
    source_file: str | None = None,
) -> list[SearchHit]:
    """Rank chunks by cosine similarity plus IDF/filename lexical boost."""
    if source_file and source_file.strip():
        store = filter_store_by_source_file(store, source_file)
    if not store.chunks or not store.vectors:
        return []

    matrix = np.asarray(store.vectors, dtype=np.float32)
    q = np.asarray(query_vector, dtype=np.float32)
    if matrix.ndim != 2 or matrix.shape[1] != q.shape[0]:
        raise ValueError(
            f"Embedding dimension mismatch: index has {matrix.shape[1] if matrix.ndim == 2 else 0}d vectors "
            f"(model={store.embed_model!r}), query has {q.shape[0]}d. Run `prep index` to rebuild."
        )
    q_norm = float(np.linalg.norm(q))
    if q_norm > 0:
        q = q / q_norm

    mat_norms = np.linalg.norm(matrix, axis=1, keepdims=True)
    mat_norms = np.where(mat_norms == 0, 1.0, mat_norms)
    cosine_scores = (matrix / mat_norms) @ q

    query_tokens = _distinctive_tokens(query_text) if query_text else set()
    is_example_query = bool(_EXAMPLE_QUERY_RE.search(query_text)) if query_text else False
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
                chunk_text=chunk.text,
                is_example_query=is_example_query,
            )
            if query_tokens and cos > 0.05
            else 0.0
        )
        total_score = cos + boost
        if total_score >= threshold:
            scored.append(SearchHit(chunk=chunk, score=total_score))

    scored.sort(key=lambda h: h.score, reverse=True)
    top_hits = scored[:top_k]

    # Include all sibling chunks of a top-matched small file (and any top-ranked Concept small file)
    # so trailing or introductory sections (e.g. Complexity, StringBuilder) are never cut off.
    if top_hits:
        expand_files: list[str] = [top_hits[0].chunk.doc_file]
        for h in top_hits:
            if h.chunk.doc_file.startswith("Concept - ") and h.chunk.doc_file not in expand_files:
                expand_files.append(h.chunk.doc_file)

        present = {(h.chunk.doc_file, h.chunk.heading, h.chunk.content_hash) for h in top_hits}
        for target_file in expand_files:
            file_chunks = [c for c in store.chunks if c.doc_file == target_file]
            if len(file_chunks) <= _SMALL_FILE_MAX_CHUNKS:
                for sibling in file_chunks:
                    key = (sibling.doc_file, sibling.heading, sibling.content_hash)
                    if key not in present:
                        present.add(key)
                        top_hits.append(SearchHit(chunk=sibling, score=top_hits[0].score))
            elif target_file == top_hits[0].chunk.doc_file and any(
                t in _distinctive_tokens(target_file) for t in query_tokens
            ):
                for sibling in file_chunks:
                    if sibling.heading in _KEY_LARGE_FILE_HEADINGS:
                        key = (sibling.doc_file, sibling.heading, sibling.content_hash)
                        if key not in present:
                            present.add(key)
                            top_hits.append(SearchHit(chunk=sibling, score=top_hits[0].score))

    return top_hits
