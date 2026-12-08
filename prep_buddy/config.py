"""Configuration loading for Prep Buddy."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    """Runtime settings loaded from .env and environment variables."""

    gemini_api_key: str | None
    fake_mode: bool
    embed_model: str
    gen_model: str
    docs_dir: Path
    index_path: Path
    cache_path: Path
    embed_provider: str = "fastembed"
    eval_path: Path = Path("evals/golden.jsonl")
    history_path: Path = Path("study_history.json")
    top_k: int = 10
    similarity_threshold: float = 0.22


def load_settings(env_path: Path | None = None) -> Settings:
    """Load settings from `.env` (without overriding existing env vars) and defaults."""
    target_env = env_path if env_path is not None else Path(".env")
    if target_env.exists():
        load_dotenv(dotenv_path=target_env, override=False)

    fake_raw = os.getenv("PREP_BUDDY_FAKE", "0").strip().lower()
    fake_mode = fake_raw in {"1", "true", "yes", "on"}

    embed_provider = os.getenv("PREP_BUDDY_EMBED_PROVIDER", "fastembed").strip().lower()
    if embed_provider not in {"fastembed", "gemini"}:
        raise ValueError(
            f"Unsupported PREP_BUDDY_EMBED_PROVIDER={embed_provider!r}. Expected 'fastembed' or 'gemini'."
        )

    default_embed_model = (
        "BAAI/bge-small-en-v1.5" if embed_provider == "fastembed" else "gemini-embedding-001"
    )
    raw_embed_model = os.getenv("PREP_BUDDY_EMBED_MODEL", "").strip()
    if embed_provider == "fastembed" and (
        not raw_embed_model or raw_embed_model.lower().startswith("gemini-")
    ):
        embed_model = default_embed_model
    else:
        embed_model = raw_embed_model or default_embed_model

    default_threshold = "0.22" if fake_mode else "0.25"
    threshold_raw = (
        (os.getenv("PREP_BUDDY_SIMILARITY_THRESHOLD") or "").strip()
        or (os.getenv("PREP_BUDDY_MIN_SCORE") or "").strip()
        or default_threshold
    )
    top_k_raw = (os.getenv("PREP_BUDDY_TOP_K") or "").strip() or "10"
    return Settings(
        gemini_api_key=os.getenv("GEMINI_API_KEY") or None,
        fake_mode=fake_mode,
        embed_provider=embed_provider,
        embed_model=embed_model,
        gen_model=os.getenv("PREP_BUDDY_GEN_MODEL", "gemini-3.5-flash-lite"),
        docs_dir=Path(os.getenv("PREP_BUDDY_DOCS_DIR", "docs")),
        index_path=Path(os.getenv("PREP_BUDDY_INDEX_PATH", "index.json")),
        cache_path=Path(os.getenv("PREP_BUDDY_CACHE_PATH", "embed_cache.json")),
        eval_path=Path(os.getenv("PREP_BUDDY_EVAL_PATH", "evals/golden.jsonl")),
        history_path=Path(os.getenv("PREP_BUDDY_HISTORY_PATH", "study_history.json")),
        top_k=int(top_k_raw),
        similarity_threshold=float(threshold_raw),
    )
