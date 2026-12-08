"""Markdown chunking, HTML comment stripping, and DEPRECATED filtering."""

from __future__ import annotations

import hashlib
import re
from dataclasses import asdict, dataclass
from pathlib import Path

_FRONTMATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.DOTALL)
_HTML_COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)
_HEADING_RE = re.compile(r"^(#{1,3})\s+(.+?)\s*$")
_DEPRECATED_HEADER_RE = re.compile(r"\bDEPRECATED\b|status\s*:\s*deprecated", re.IGNORECASE)


@dataclass(frozen=True)
class DocChunk:
    """A single heading-scoped chunk extracted from a Markdown note."""

    doc_file: str
    heading: str
    text: str
    content_hash: str
    rel_path: str = ""

    def to_dict(self) -> dict[str, str]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, str]) -> DocChunk:
        return cls(
            doc_file=data["doc_file"],
            heading=data["heading"],
            text=data["text"],
            content_hash=data["content_hash"],
            rel_path=data.get("rel_path", data["doc_file"]),
        )


def is_deprecated(content: str) -> bool:
    """Return True if the Markdown file is marked DEPRECATED in frontmatter or header lines."""
    fm_match = _FRONTMATTER_RE.match(content)
    if fm_match and _DEPRECATED_HEADER_RE.search(fm_match.group(1)):
        return True

    body = content[fm_match.end() :] if fm_match else content
    header_window = "\n".join(body.splitlines()[:10])
    return bool(_DEPRECATED_HEADER_RE.search(header_window))


def strip_frontmatter_and_comments(content: str) -> str:
    """Remove YAML frontmatter and HTML comments from Markdown text."""
    fm_match = _FRONTMATTER_RE.match(content)
    body = content[fm_match.end() :] if fm_match else content
    return _HTML_COMMENT_RE.sub("", body)


def _make_hash(doc_file: str, heading: str, text: str) -> str:
    payload = f"{doc_file}\n{heading}\n{text}".encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def chunk_markdown(
    doc_file: str,
    content: str,
    rel_path: str | None = None,
) -> list[DocChunk]:
    """Split a Markdown document by #, ##, ### headings into DocChunk objects."""
    cleaned = strip_frontmatter_and_comments(content)
    chunks: list[DocChunk] = []
    effective_rel_path = rel_path if rel_path is not None else doc_file

    current_heading = f"# {Path(doc_file).stem}"
    current_lines: list[str] = []
    in_code_block = False

    def flush() -> None:
        text = "\n".join(current_lines).strip()
        if text:
            chunks.append(
                DocChunk(
                    doc_file=doc_file,
                    heading=current_heading,
                    text=text,
                    content_hash=_make_hash(effective_rel_path, current_heading, text),
                    rel_path=effective_rel_path,
                )
            )

    for line in cleaned.splitlines():
        stripped = line.strip()
        if stripped.startswith("```"):
            in_code_block = not in_code_block
            current_lines.append(line)
            continue

        if not in_code_block:
            heading_match = _HEADING_RE.match(line)
            if heading_match:
                flush()
                current_heading = f"{heading_match.group(1)} {heading_match.group(2)}"
                current_lines = []
                continue

        current_lines.append(line)

    flush()
    return chunks


def chunk_directory(docs_dir: Path) -> tuple[list[DocChunk], dict[str, object]]:
    """Scan `docs_dir` for .md files, skip DEPRECATED files, and return chunks + stats."""
    if not docs_dir.exists():
        raise FileNotFoundError(f"Docs directory not found: {docs_dir}")

    all_chunks: list[DocChunk] = []
    indexed_files = 0
    skipped_files: list[str] = []

    for md_path in sorted(docs_dir.rglob("*.md")):
        rel = md_path.relative_to(docs_dir)
        if any(part.startswith(".") for part in rel.parts):
            continue
        rel_path = rel.as_posix()
        raw = md_path.read_text(encoding="utf-8")
        if is_deprecated(raw):
            skipped_files.append(rel_path)
            continue
        file_chunks = chunk_markdown(md_path.name, raw, rel_path=rel_path)
        all_chunks.extend(file_chunks)
        indexed_files += 1

    stats: dict[str, object] = {
        "indexed_files": indexed_files,
        "skipped_files": skipped_files,
        "total_chunks": len(all_chunks),
    }
    return all_chunks, stats
