"""Unit tests for prep_buddy.indexer (full & incremental --changed indexing)."""

from __future__ import annotations

import os
from pathlib import Path

from prep_buddy.config import Settings
from prep_buddy.embeddings import Embedder
from prep_buddy.indexer import index_vault
from prep_buddy.search import IndexStore


def _make_settings(tmp_path: Path, docs_dir: Path) -> Settings:
    return Settings(
        gemini_api_key=None,
        fake_mode=True,
        embed_provider="fastembed",
        embed_model="BAAI/bge-small-en-v1.5",
        gen_model="gemini-3.5-flash-lite",
        docs_dir=docs_dir,
        index_path=tmp_path / "index.json",
        cache_path=tmp_path / "embed_cache.json",
    )


def test_incremental_index_detects_added_modified_removed_unchanged(
    monkeypatch, tmp_path: Path
) -> None:
    docs_dir = tmp_path / "docs"
    docs_dir.mkdir()
    keep_path = docs_dir / "keep.md"
    edit_path = docs_dir / "edit.md"
    drop_path = docs_dir / "drop.md"
    old_path = docs_dir / "old.md"

    keep_path.write_text("# Keep\n## Section\nUnchanged content.\n", encoding="utf-8")
    edit_path.write_text("# Edit\n## Section\nOriginal content.\n", encoding="utf-8")
    drop_path.write_text("# Drop\n## Section\nWill be deleted.\n", encoding="utf-8")
    old_path.write_text("# Old\nStatus: DEPRECATED\n## Section\nIgnore.\n", encoding="utf-8")

    settings = _make_settings(tmp_path, docs_dir)

    # 1. Full index (or --changed when no index.json exists -> falls back to full index)
    summary1 = index_vault(settings, changed_only=True)
    assert summary1.added == 3
    assert summary1.modified == 0
    assert summary1.removed == 0
    assert summary1.unchanged == 0
    assert summary1.skipped_deprecated == 1
    assert summary1.total_chunks == 3

    # 2. Zero changes -> no re-embedding
    embed_calls: list[list[str]] = []
    orig_embed_texts = Embedder.embed_texts

    def spy_embed_texts(self, texts: list[str], is_query: bool = False):
        embed_calls.append(list(texts))
        return orig_embed_texts(self, texts, is_query=is_query)

    monkeypatch.setattr(Embedder, "embed_texts", spy_embed_texts)

    summary_noop = index_vault(settings, changed_only=True)
    assert summary_noop.added == 0
    assert summary_noop.modified == 0
    assert summary_noop.removed == 0
    assert summary_noop.unchanged == 3
    assert embed_calls == []

    # 3. Add 1, modify 1 (with bumped mtime), delete 1
    add_path = docs_dir / "added.md"
    add_path.write_text("# Added\n## New\nBrand new note.\n", encoding="utf-8")
    edit_path.write_text("# Edit\n## Section\nUpdated content here.\n", encoding="utf-8")
    st = edit_path.stat()
    os.utime(edit_path, (st.st_atime + 2, st.st_mtime + 2))
    drop_path.unlink()

    summary2 = index_vault(settings, changed_only=True)
    assert summary2.added == 1
    assert summary2.modified == 1
    assert summary2.removed == 1
    assert summary2.unchanged == 1
    assert summary2.total_chunks == 3

    # Only added.md and edit.md chunks were embedded (2 chunks, not keep.md)
    assert len(embed_calls) == 1
    assert len(embed_calls[0]) == 2

    store = IndexStore.load(settings.index_path)
    doc_files = {c.doc_file for c in store.chunks}
    assert doc_files == {"keep.md", "edit.md", "added.md"}


def test_incremental_index_prunes_newly_deprecated_file(tmp_path: Path) -> None:
    docs_dir = tmp_path / "docs"
    docs_dir.mkdir()
    note = docs_dir / "note.md"
    note.write_text("# Note\n## Idea\nActive content.\n", encoding="utf-8")

    settings = _make_settings(tmp_path, docs_dir)
    index_vault(settings, changed_only=False)

    note.write_text("# Note\nStatus: DEPRECATED\n## Idea\nOld.\n", encoding="utf-8")
    st = note.stat()
    os.utime(note, (st.st_atime + 2, st.st_mtime + 2))

    summary = index_vault(settings, changed_only=True)
    assert summary.removed == 1
    assert summary.total_chunks == 0
    assert summary.skipped_deprecated == 1
