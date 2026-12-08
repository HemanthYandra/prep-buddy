"""Quiz attempt persistence, weak-topic review prioritization, and module stats."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path

from prep_buddy.chunker import DocChunk


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def _module_from_rel_path(rel_path: str) -> str:
    parts = Path(rel_path).parts
    if len(parts) > 1:
        return parts[0]
    return "(root)"


@dataclass(frozen=True)
class QuizAttempt:
    """A single evaluated quiz attempt."""

    doc_file: str
    rel_path: str
    heading: str
    content_hash: str
    verdict: str
    missed_points: list[str]
    timestamp: str

    def to_dict(self) -> dict[str, object]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, object]) -> QuizAttempt:
        return cls(
            doc_file=str(data["doc_file"]),
            rel_path=str(data.get("rel_path", data["doc_file"])),
            heading=str(data["heading"]),
            content_hash=str(data.get("content_hash", "")),
            verdict=str(data["verdict"]),
            missed_points=[str(x) for x in data.get("missed_points", [])],
            timestamp=str(data["timestamp"]),
        )


@dataclass
class StudyHistoryStore:
    """Persisted study_history.json containing ordered QuizAttempt records."""

    attempts: list[QuizAttempt] = field(default_factory=list)

    @classmethod
    def load(cls, path: Path) -> StudyHistoryStore:
        if not path.exists():
            return cls(attempts=[])
        payload = json.loads(path.read_text(encoding="utf-8"))
        attempts = [QuizAttempt.from_dict(a) for a in payload.get("attempts", [])]
        return cls(attempts=attempts)

    def save(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        payload = {"attempts": [a.to_dict() for a in self.attempts]}
        path.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    def record(self, attempt: QuizAttempt) -> None:
        self.attempts.append(attempt)

    def latest_verdicts(self) -> dict[str, str]:
        """Return `{chunk_key: latest_verdict}` ordered chronologically by appearance."""
        latest: dict[str, str] = {}
        for attempt in self.attempts:
            key = attempt.content_hash or f"{attempt.doc_file}::{attempt.heading}"
            latest[key] = attempt.verdict
        return latest


def _chunk_key(chunk: DocChunk) -> str:
    return chunk.content_hash or f"{chunk.doc_file}::{chunk.heading}"


def prioritize_review_chunks(
    chunks: list[DocChunk],
    store: StudyHistoryStore,
    include_all: bool = False,
) -> list[DocChunk]:
    """Order chunks: Incorrect -> Partially Correct -> unpracticed -> Correct (if include_all)."""
    latest = store.latest_verdicts()
    priority_map = {
        "Incorrect": 0,
        "Partially Correct": 1,
        None: 2,
        "Correct": 3,
    }
    eligible: list[tuple[int, int, DocChunk]] = []
    for idx, chunk in enumerate(chunks):
        verdict = latest.get(_chunk_key(chunk))
        if verdict == "Correct" and not include_all:
            continue
        rank = priority_map.get(verdict, 2)
        eligible.append((rank, idx, chunk))

    eligible.sort(key=lambda item: (item[0], item[1]))
    return [item[2] for item in eligible]


def compute_module_stats(store: StudyHistoryStore) -> dict[str, object]:
    """Compute overall and per-module accuracy and mastered vs. needs_review counts."""
    total_attempts = len(store.attempts)
    correct_attempts = sum(1 for a in store.attempts if a.verdict == "Correct")
    accuracy_pct = round((correct_attempts / total_attempts) * 100.0, 1) if total_attempts else 0.0

    mod_attempts: dict[str, int] = {}
    mod_correct: dict[str, int] = {}
    latest_by_chunk: dict[str, tuple[str, str]] = {}

    for attempt in store.attempts:
        mod = _module_from_rel_path(attempt.rel_path or attempt.doc_file)
        mod_attempts[mod] = mod_attempts.get(mod, 0) + 1
        if attempt.verdict == "Correct":
            mod_correct[mod] = mod_correct.get(mod, 0) + 1
        key = attempt.content_hash or f"{attempt.doc_file}::{attempt.heading}"
        latest_by_chunk[key] = (mod, attempt.verdict)

    mod_mastered: dict[str, int] = {}
    mod_needs_review: dict[str, int] = {}
    for mod, verdict in latest_by_chunk.values():
        if verdict == "Correct":
            mod_mastered[mod] = mod_mastered.get(mod, 0) + 1
        else:
            mod_needs_review[mod] = mod_needs_review.get(mod, 0) + 1

    modules = []
    for mod in sorted(mod_attempts.keys()):
        att = mod_attempts[mod]
        corr = mod_correct.get(mod, 0)
        acc = round((corr / att) * 100.0, 1) if att else 0.0
        modules.append(
            {
                "module": mod,
                "attempts": att,
                "correct": corr,
                "accuracy_pct": acc,
                "mastered": mod_mastered.get(mod, 0),
                "needs_review": mod_needs_review.get(mod, 0),
            }
        )

    return {
        "total_attempts": total_attempts,
        "correct_attempts": correct_attempts,
        "accuracy_pct": accuracy_pct,
        "mastered_total": sum(mod_mastered.values()),
        "needs_review_total": sum(mod_needs_review.values()),
        "modules": modules,
    }
