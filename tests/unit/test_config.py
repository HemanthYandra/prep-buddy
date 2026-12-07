"""Unit tests for prep_buddy.config."""

from __future__ import annotations

from pathlib import Path

from prep_buddy.config import load_settings


def test_defaults_and_fake_mode(monkeypatch, tmp_path: Path) -> None:
    monkeypatch.setenv("PREP_BUDDY_FAKE", "1")
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.delenv("PREP_BUDDY_EMBED_MODEL", raising=False)
    monkeypatch.delenv("PREP_BUDDY_GEN_MODEL", raising=False)

    settings = load_settings(env_path=tmp_path / ".env.missing")

    assert settings.fake_mode is True
    assert settings.embed_model == "gemini-embedding-001"
    assert settings.gen_model == "gemini-3.5-flash-lite"
    assert settings.docs_dir == Path("docs")
    assert settings.index_path == Path("index.json")
    assert settings.cache_path == Path("embed_cache.json")


def test_loads_from_dotenv_file(monkeypatch, tmp_path: Path) -> None:
    monkeypatch.delenv("PREP_BUDDY_FAKE", raising=False)
    monkeypatch.delenv("PREP_BUDDY_DOCS_DIR", raising=False)
    env_file = tmp_path / ".env"
    env_file.write_text(
        "PREP_BUDDY_FAKE=1\n"
        "PREP_BUDDY_DOCS_DIR=custom_docs\n"
        "PREP_BUDDY_TOP_K=3\n"
        "PREP_BUDDY_SIMILARITY_THRESHOLD=0.42\n",
        encoding="utf-8",
    )

    settings = load_settings(env_path=env_file)

    assert settings.fake_mode is True
    assert settings.docs_dir == Path("custom_docs")
    assert settings.top_k == 3
    assert settings.similarity_threshold == 0.42
