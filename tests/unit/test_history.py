"""Unit tests for prep_buddy.history."""

from __future__ import annotations

from pathlib import Path

from prep_buddy.chunker import DocChunk
from prep_buddy.history import (
    QuizAttempt,
    StudyHistoryStore,
    compute_module_stats,
    prioritize_review_chunks,
)


def _sample_chunks() -> list[DocChunk]:
    return [
        DocChunk(
            doc_file="AG Pairs.md",
            rel_path="01. Intermediate Module/AG Pairs.md",
            heading="## Optimal",
            text="Carry forward countG.",
            content_hash="h_ag",
        ),
        DocChunk(
            doc_file="Max Sum Contiguous Subarray.md",
            rel_path="02. Advanced Module/Max Sum Contiguous Subarray.md",
            heading="## Optimal",
            text="Kadane algorithm.",
            content_hash="h_kadane",
        ),
        DocChunk(
            doc_file="Pattern - Sliding Window.md",
            rel_path="Patterns/Pattern - Sliding Window.md",
            heading="## Complexity",
            text="O(N) time.",
            content_hash="h_window",
        ),
        DocChunk(
            doc_file="Mistake - Overflow.md",
            rel_path="Mistakes/Mistake - Overflow.md",
            heading="## Fix",
            text="Cast to long.",
            content_hash="h_mistake",
        ),
    ]


def test_history_store_save_load_and_record(tmp_path: Path) -> None:
    path = tmp_path / "study_history.json"
    store = StudyHistoryStore.load(path)
    assert store.attempts == []

    store.record(
        QuizAttempt(
            doc_file="AG Pairs.md",
            rel_path="01. Intermediate Module/AG Pairs.md",
            heading="## Optimal",
            content_hash="h_ag",
            verdict="Incorrect",
            missed_points=["countG"],
            timestamp="2026-12-08T10:00:00+00:00",
        )
    )
    store.save(path)

    reloaded = StudyHistoryStore.load(path)
    assert len(reloaded.attempts) == 1
    assert reloaded.attempts[0].verdict == "Incorrect"


def test_prioritize_review_chunks_orders_incorrect_partial_unpracticed_and_skips_correct(
    tmp_path: Path,
) -> None:
    chunks = _sample_chunks()
    store = StudyHistoryStore(
        attempts=[
            QuizAttempt(
                doc_file="AG Pairs.md",
                rel_path="01. Intermediate Module/AG Pairs.md",
                heading="## Optimal",
                content_hash="h_ag",
                verdict="Correct",
                missed_points=[],
                timestamp="2026-12-08T10:00:00+00:00",
            ),
            QuizAttempt(
                doc_file="Pattern - Sliding Window.md",
                rel_path="Patterns/Pattern - Sliding Window.md",
                heading="## Complexity",
                content_hash="h_window",
                verdict="Partially Correct",
                missed_points=["O(1)"],
                timestamp="2026-12-08T10:01:00+00:00",
            ),
            QuizAttempt(
                doc_file="Mistake - Overflow.md",
                rel_path="Mistakes/Mistake - Overflow.md",
                heading="## Fix",
                content_hash="h_mistake",
                verdict="Incorrect",
                missed_points=["cast"],
                timestamp="2026-12-08T10:02:00+00:00",
            ),
        ]
    )

    ordered = prioritize_review_chunks(chunks, store, include_all=False)
    assert [c.content_hash for c in ordered] == ["h_mistake", "h_window", "h_kadane"]

    ordered_all = prioritize_review_chunks(chunks, store, include_all=True)
    assert [c.content_hash for c in ordered_all] == [
        "h_mistake",
        "h_window",
        "h_kadane",
        "h_ag",
    ]


def test_compute_module_stats_aggregates_accuracy_and_mastery() -> None:
    store = StudyHistoryStore(
        attempts=[
            QuizAttempt(
                doc_file="AG Pairs.md",
                rel_path="01. Intermediate Module/AG Pairs.md",
                heading="## Optimal",
                content_hash="h_ag",
                verdict="Incorrect",
                missed_points=["countG"],
                timestamp="2026-12-08T10:00:00+00:00",
            ),
            QuizAttempt(
                doc_file="AG Pairs.md",
                rel_path="01. Intermediate Module/AG Pairs.md",
                heading="## Optimal",
                content_hash="h_ag",
                verdict="Correct",
                missed_points=[],
                timestamp="2026-12-08T10:05:00+00:00",
            ),
            QuizAttempt(
                doc_file="Pattern - Sliding Window.md",
                rel_path="Patterns/Pattern - Sliding Window.md",
                heading="## Complexity",
                content_hash="h_window",
                verdict="Partially Correct",
                missed_points=["O(1)"],
                timestamp="2026-12-08T10:06:00+00:00",
            ),
        ]
    )

    stats = compute_module_stats(store)
    assert stats["total_attempts"] == 3
    assert stats["correct_attempts"] == 1
    assert stats["accuracy_pct"] == 33.3
    assert stats["mastered_total"] == 1
    assert stats["needs_review_total"] == 1

    by_mod = {m["module"]: m for m in stats["modules"]}
    assert by_mod["01. Intermediate Module"]["mastered"] == 1
    assert by_mod["01. Intermediate Module"]["needs_review"] == 0
    assert by_mod["Patterns"]["mastered"] == 0
    assert by_mod["Patterns"]["needs_review"] == 1
