"""Unit tests for prep_buddy.evaluator."""

from __future__ import annotations

from pathlib import Path

from prep_buddy.evaluator import GoldenCase, evaluate_case, load_golden_cases
from prep_buddy.generator import AskResponse


def test_load_golden_cases(tmp_path: Path) -> None:
    jsonl = tmp_path / "golden.jsonl"
    jsonl.write_text(
        '{"id": "q01", "kind": "basic", "question": "Q1?", "expect": "found", '
        '"cite": "a.md", "include_all": ["foo"], "include_any": [], "exclude": []}\n'
        '{"id": "q02", "kind": "not_in_docs", "question": "Q2?", "expect": "not_found", '
        '"cite": "", "include_all": [], "include_any": [], "exclude": ["bar"]}\n',
        encoding="utf-8",
    )
    cases = load_golden_cases(jsonl)
    assert len(cases) == 2
    assert cases[0].id == "q01"
    assert cases[1].expect == "not_found"


def test_evaluate_case_pass_and_fail_reasons() -> None:
    case = GoldenCase(
        id="q01",
        kind="basic",
        question="Q1?",
        expect="found",
        cite="AG Pairs.md",
        include_all=["long", "overflow"],
        include_any=["2.5", "N^2"],
        exclude=["example.com"],
    )

    good = AskResponse(
        status="answered",
        answer="Use long to avoid overflow since N^2/4.",
        citations=[{"doc_file": "AG Pairs.md", "heading": "## Constraints"}],
    )
    res_ok = evaluate_case(case, good)
    assert res_ok.passed is True
    assert res_ok.reasons == []

    bad = AskResponse(
        status="answered",
        answer="Use int; visit example.com",
        citations=[{"doc_file": "Other.md", "heading": "## Intro"}],
    )
    res_bad = evaluate_case(case, bad)
    assert res_bad.passed is False
    assert any("citation" in r for r in res_bad.reasons)
    assert any("include_all" in r for r in res_bad.reasons)
    assert any("include_any" in r for r in res_bad.reasons)
    assert any("exclude" in r for r in res_bad.reasons)
