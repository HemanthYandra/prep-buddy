"""Golden evaluation runner for `evals/golden.jsonl`."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

from prep_buddy.generator import AskResponse


@dataclass(frozen=True)
class GoldenCase:
    """Single evaluation test case from golden.jsonl."""

    id: str
    kind: str
    question: str
    expect: str
    cite: str
    include_all: list[str]
    include_any: list[str]
    exclude: list[str]


@dataclass
class CaseResult:
    """Evaluation outcome for one GoldenCase."""

    case: GoldenCase
    response: AskResponse
    passed: bool
    reasons: list[str]


def load_golden_cases(path: Path) -> list[GoldenCase]:
    """Load and validate GoldenCase entries from a JSONL file."""
    if not path.exists():
        raise FileNotFoundError(f"Golden eval file not found: {path}")

    cases: list[GoldenCase] = []
    for lineno, raw_line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        line = raw_line.strip()
        if not line:
            continue
        try:
            obj = json.loads(line)
        except json.JSONDecodeError as exc:
            raise ValueError(f"Invalid JSON on line {lineno} of {path}: {exc}") from exc

        cases.append(
            GoldenCase(
                id=str(obj["id"]),
                kind=str(obj["kind"]),
                question=str(obj["question"]),
                expect=str(obj["expect"]),
                cite=str(obj.get("cite", "")),
                include_all=[str(x) for x in obj.get("include_all", [])],
                include_any=[str(x) for x in obj.get("include_any", [])],
                exclude=[str(x) for x in obj.get("exclude", [])],
            )
        )
    return cases


def evaluate_case(case: GoldenCase, response: AskResponse) -> CaseResult:
    """Evaluate a single AskResponse against GoldenCase expectations."""
    reasons: list[str] = []
    expected_status = "answered" if case.expect == "found" else "not_found"

    if response.status != expected_status:
        detail = f" ({response.error})" if response.error else ""
        reasons.append(
            f"status mismatch: expected '{expected_status}', got '{response.status}'{detail}"
        )

    if case.cite:
        cited_files = {c.get("doc_file", "") for c in response.citations}
        if case.cite not in cited_files:
            reasons.append(f"missing citation: expected '{case.cite}', got {sorted(cited_files)}")

    answer_lower = response.answer.lower()
    missing_all = [term for term in case.include_all if term.lower() not in answer_lower]
    if missing_all:
        reasons.append(f"missing include_all terms: {missing_all}")

    if case.include_any and not any(term.lower() in answer_lower for term in case.include_any):
        reasons.append(f"missing include_any (none matched): {case.include_any}")

    matched_exclude = [term for term in case.exclude if term.lower() in answer_lower]
    if matched_exclude:
        reasons.append(f"matched exclude terms: {matched_exclude}")

    return CaseResult(case=case, response=response, passed=(len(reasons) == 0), reasons=reasons)


def run_evaluation(
    cases: list[GoldenCase],
    ask_fn: Callable[[str], AskResponse],
) -> list[CaseResult]:
    """Run all golden cases through `ask_fn` and return per-case results."""
    return [evaluate_case(case, ask_fn(case.question)) for case in cases]
