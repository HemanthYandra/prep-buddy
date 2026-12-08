"""Full and incremental vault indexing shared by CLI (`prep index`) and Web UI."""

from __future__ import annotations

import hashlib
from dataclasses import asdict, dataclass
from pathlib import Path

from prep_buddy.chunker import DocChunk, chunk_markdown, is_deprecated
from prep_buddy.config import Settings
from prep_buddy.embeddings import Embedder
from prep_buddy.search import IndexStore


@dataclass(frozen=True)
class IndexDiffSummary:
    """Summary of an indexing run."""

    changed_only: bool
    added: int
    modified: int
    removed: int
    unchanged: int
    skipped_deprecated: int
    total_chunks: int
    cache_hits: int
    cache_misses: int

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


def _model_tag(settings: Settings) -> str:
    if settings.fake_mode:
        return "fake"
    model = settings.embed_model
    if settings.embed_provider == "fastembed" and (
        not model or model.lower().startswith("gemini-")
    ):
        model = "BAAI/bge-small-en-v1.5"
    return f"{settings.embed_provider}:{model}"


def _scan_active_files(docs_dir: Path) -> tuple[dict[str, tuple[Path, float, str]], int]:
    """Return active Markdown files `{rel_path: (path, mtime, raw_text)}` and deprecated count."""
    if not docs_dir.exists():
        raise FileNotFoundError(f"Docs directory not found: {docs_dir}")

    active: dict[str, tuple[Path, float, str]] = {}
    skipped_deprecated = 0
    for md_path in sorted(docs_dir.rglob("*.md")):
        rel = md_path.relative_to(docs_dir)
        if any(part.startswith(".") for part in rel.parts):
            continue
        rel_path = rel.as_posix()
        raw = md_path.read_text(encoding="utf-8")
        if is_deprecated(raw):
            skipped_deprecated += 1
            continue
        mtime = md_path.stat().st_mtime
        active[rel_path] = (md_path, mtime, raw)
    return active, skipped_deprecated


def _sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def index_vault(settings: Settings, changed_only: bool = False) -> IndexDiffSummary:
    """Index `docs_dir` into `index_path`, incrementally when `changed_only=True`."""
    active_files, skipped_deprecated = _scan_active_files(settings.docs_dir)
    target_tag = _model_tag(settings)

    prior: IndexStore | None = None
    if changed_only and settings.index_path.exists():
        candidate = IndexStore.load(settings.index_path)
        if candidate.file_meta and candidate.embed_model == target_tag:
            prior = candidate

    prior_chunks_by_rel: dict[str, list[tuple[DocChunk, list[float]]]] = {}
    if prior is not None:
        for chunk, vec in zip(prior.chunks, prior.vectors, strict=True):
            key = chunk.rel_path or chunk.doc_file
            prior_chunks_by_rel.setdefault(key, []).append((chunk, vec))

    final_chunks: list[DocChunk] = []
    final_vectors: list[list[float]] = []
    new_file_meta: dict[str, dict[str, object]] = {}

    pending_chunks: list[DocChunk] = []
    added = 0
    modified = 0
    unchanged = 0

    for rel_path, (md_path, mtime, raw) in active_files.items():
        file_hash = _sha256_text(raw)
        new_file_meta[rel_path] = {"mtime": mtime, "file_hash": file_hash}

        if prior is not None and rel_path in prior.file_meta:
            prev_meta = prior.file_meta[rel_path]
            is_same = (
                prev_meta.get("mtime") == mtime
                or prev_meta.get("file_hash") == file_hash
            )
            if is_same:
                for prev_chunk, prev_vec in prior_chunks_by_rel.get(rel_path, []):
                    final_chunks.append(prev_chunk)
                    final_vectors.append(prev_vec)
                unchanged += 1
                continue
            modified += 1
        else:
            added += 1

        pending_chunks.extend(chunk_markdown(md_path.name, raw, rel_path=rel_path))

    removed = 0
    if prior is not None:
        removed = sum(1 for rel_path in prior.file_meta if rel_path not in active_files)

    cache_hits = 0
    cache_misses = 0
    if pending_chunks:
        embedder = Embedder(settings)
        embed_inputs = [f"{c.doc_file}\n{c.heading}\n{c.text}" for c in pending_chunks]
        hashes = [c.content_hash for c in pending_chunks]
        new_vecs, stats = embedder.embed_with_cache(embed_inputs, hashes)
        cache_hits = stats["hits"]
        cache_misses = stats["misses"]
        final_chunks.extend(pending_chunks)
        final_vectors.extend(new_vecs)

    store = IndexStore(
        embed_model=target_tag,
        chunks=final_chunks,
        vectors=final_vectors,
        file_meta=new_file_meta,
    )
    store.save(settings.index_path)

    return IndexDiffSummary(
        changed_only=changed_only,
        added=added,
        modified=modified,
        removed=removed,
        unchanged=unchanged,
        skipped_deprecated=skipped_deprecated,
        total_chunks=len(final_chunks),
        cache_hits=cache_hits,
        cache_misses=cache_misses,
    )
