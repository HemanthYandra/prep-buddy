"""Contract tests for the prep CLI."""

from __future__ import annotations

import json
from pathlib import Path

from typer.testing import CliRunner

from prep_buddy.cli import app

runner = CliRunner()


def test_prep_index_builds_index_and_skips_deprecated(monkeypatch, tmp_path: Path) -> None:
    docs_dir = tmp_path / "docs"
    docs_dir.mkdir()
    (docs_dir / "good.md").write_text(
        "# Good Note\n\n## Complexity\nTime complexity is O(N).\n",
        encoding="utf-8",
    )
    (docs_dir / "old.md").write_text(
        "# Old Note\nStatus: DEPRECATED\n## Complexity\nO(N^3).\n",
        encoding="utf-8",
    )
    index_path = tmp_path / "index.json"
    cache_path = tmp_path / "embed_cache.json"

    monkeypatch.setenv("PREP_BUDDY_FAKE", "1")
    monkeypatch.setenv("PREP_BUDDY_DOCS_DIR", str(docs_dir))
    monkeypatch.setenv("PREP_BUDDY_INDEX_PATH", str(index_path))
    monkeypatch.setenv("PREP_BUDDY_CACHE_PATH", str(cache_path))

    result = runner.invoke(app, ["index"])

    assert result.exit_code == 0, result.output
    assert index_path.exists()
    assert cache_path.exists()
    data = json.loads(index_path.read_text(encoding="utf-8"))
    doc_files = {c["doc_file"] for c in data["chunks"]}
    assert doc_files == {"good.md"}


def test_prep_ask_answered_and_not_found_and_missing_index(monkeypatch, tmp_path: Path) -> None:
    docs_dir = tmp_path / "docs"
    docs_dir.mkdir()
    (docs_dir / "AG Pairs.md").write_text(
        "# Special Subsequences\n\n## Constraints\n"
        "For N = 10^5, the max pairs overflows int, so ans must be long.\n",
        encoding="utf-8",
    )
    index_path = tmp_path / "index.json"
    cache_path = tmp_path / "embed_cache.json"

    monkeypatch.setenv("PREP_BUDDY_FAKE", "1")
    monkeypatch.setenv("PREP_BUDDY_DOCS_DIR", str(docs_dir))
    monkeypatch.setenv("PREP_BUDDY_INDEX_PATH", str(index_path))
    monkeypatch.setenv("PREP_BUDDY_CACHE_PATH", str(cache_path))

    # Missing index -> JSON error (not not_found)
    res_missing = runner.invoke(app, ["ask", "Why must ans be long?"])
    assert res_missing.exit_code == 1
    payload_missing = json.loads(res_missing.stdout)
    assert payload_missing["status"] == "error"
    assert "error" in payload_missing

    # Build index
    assert runner.invoke(app, ["index"]).exit_code == 0

    # Grounded question -> answered
    res_ok = runner.invoke(app, ["ask", "Why must ans be long in AG Pairs?"])
    assert res_ok.exit_code == 0, res_ok.output
    payload_ok = json.loads(res_ok.stdout)
    assert payload_ok["status"] == "answered"
    assert payload_ok["citations"][0]["doc_file"] == "AG Pairs.md"
    assert payload_ok["citations"][0]["heading"] == "## Constraints"

    # Out-of-scope question -> not_found
    res_nf = runner.invoke(app, ["ask", "How does Dijkstra shortest path priority queue work?"])
    assert res_nf.exit_code == 0, res_nf.output
    payload_nf = json.loads(res_nf.stdout)
    assert payload_nf["status"] == "not_found"
    assert payload_nf["citations"] == []

    # Empty question -> error
    res_empty = runner.invoke(app, ["ask", "   "])
    assert res_empty.exit_code == 1
    payload_empty = json.loads(res_empty.stdout)
    assert payload_empty["status"] == "error"


def test_prep_eval_and_debug_output(monkeypatch, tmp_path: Path) -> None:
    docs_dir = tmp_path / "docs"
    docs_dir.mkdir()
    (docs_dir / "AG Pairs.md").write_text(
        "# Special Subsequences\n\n## Constraints\n"
        "Use long to prevent overflow when N <= 10^5.\n",
        encoding="utf-8",
    )
    golden_path = tmp_path / "golden.jsonl"
    golden_path.write_text(
        '{"id": "q01", "kind": "basic", "question": "Why long in AG Pairs?", '
        '"expect": "found", "cite": "AG Pairs.md", "include_all": ["long"], '
        '"include_any": ["overflow"], "exclude": []}\n'
        '{"id": "q02", "kind": "basic", "question": "Why long in AG Pairs?", '
        '"expect": "found", "cite": "Missing.md", "include_all": ["nonexistent_term"], '
        '"include_any": [], "exclude": []}\n',
        encoding="utf-8",
    )

    monkeypatch.setenv("PREP_BUDDY_FAKE", "1")
    monkeypatch.setenv("PREP_BUDDY_DOCS_DIR", str(docs_dir))
    monkeypatch.setenv("PREP_BUDDY_INDEX_PATH", str(tmp_path / "index.json"))
    monkeypatch.setenv("PREP_BUDDY_CACHE_PATH", str(tmp_path / "embed_cache.json"))
    monkeypatch.setenv("PREP_BUDDY_EVAL_PATH", str(golden_path))

    assert runner.invoke(app, ["index"]).exit_code == 0

    res = runner.invoke(app, ["eval", "--debug"])
    assert res.exit_code == 0, res.output
    assert "1/2" in res.output
    assert "50.0%" in res.output
    assert "q02" in res.output
    assert "Missing.md" in res.output


def test_ask_and_eval_pass_is_query_true(monkeypatch, tmp_path: Path) -> None:
    from prep_buddy.embeddings import Embedder

    docs_dir = tmp_path / "docs"
    docs_dir.mkdir()
    (docs_dir / "AG Pairs.md").write_text(
        "# AG\n\n## Constraints\nUse long to avoid overflow.\n",
        encoding="utf-8",
    )
    golden_path = tmp_path / "golden.jsonl"
    golden_path.write_text(
        '{"id": "q01", "kind": "basic", "question": "Why long?", '
        '"expect": "found", "cite": "AG Pairs.md", "include_all": ["long"], '
        '"include_any": [], "exclude": []}\n',
        encoding="utf-8",
    )

    monkeypatch.setenv("PREP_BUDDY_FAKE", "1")
    monkeypatch.setenv("PREP_BUDDY_DOCS_DIR", str(docs_dir))
    monkeypatch.setenv("PREP_BUDDY_INDEX_PATH", str(tmp_path / "index.json"))
    monkeypatch.setenv("PREP_BUDDY_CACHE_PATH", str(tmp_path / "embed_cache.json"))
    monkeypatch.setenv("PREP_BUDDY_EVAL_PATH", str(golden_path))

    assert runner.invoke(app, ["index"]).exit_code == 0

    calls: list[bool] = []
    orig_embed_texts = Embedder.embed_texts

    def spy_embed_texts(self, texts: list[str], is_query: bool = False):
        calls.append(is_query)
        return orig_embed_texts(self, texts, is_query=is_query)

    monkeypatch.setattr(Embedder, "embed_texts", spy_embed_texts)

    assert runner.invoke(app, ["ask", "Why long?"]).exit_code == 0
    assert runner.invoke(app, ["eval"]).exit_code == 0
    assert calls == [True, True]


def test_prep_quiz_interactive_and_error_cases(monkeypatch, tmp_path: Path) -> None:
    docs_dir = tmp_path / "docs"
    strings_dir = docs_dir / "01. Intermediate Module" / "04. Strings"
    strings_dir.mkdir(parents=True)
    (strings_dir / "Concept - Strings & Immutability.md").write_text(
        "# Strings\n\n## String Immutability\n"
        "Java String objects are immutable; use StringBuilder or char[] inside loops.\n",
        encoding="utf-8",
    )
    index_path = tmp_path / "index.json"
    cache_path = tmp_path / "embed_cache.json"

    monkeypatch.setenv("PREP_BUDDY_FAKE", "1")
    monkeypatch.setenv("PREP_BUDDY_DOCS_DIR", str(docs_dir))
    monkeypatch.setenv("PREP_BUDDY_INDEX_PATH", str(index_path))
    monkeypatch.setenv("PREP_BUDDY_CACHE_PATH", str(cache_path))

    # 1. Missing index -> non-zero exit
    res_missing = runner.invoke(app, ["quiz"])
    assert res_missing.exit_code == 1
    assert "prep index" in res_missing.output.lower()

    # 2. Invalid --questions -> non-zero exit
    assert runner.invoke(app, ["index"]).exit_code == 0
    res_bad_q = runner.invoke(app, ["quiz", "--questions", "0"])
    assert res_bad_q.exit_code == 1

    # 3. Zero-match --topic -> non-zero exit
    res_no_topic = runner.invoke(app, ["quiz", "--topic", "NonExistent"])
    assert res_no_topic.exit_code == 1

    # 4. Grounded interactive answer -> exit 0 with verdict + citation
    res_ok = runner.invoke(
        app,
        ["quiz", "--topic", "04. Strings", "--questions", "1", "--seed", "42"],
        input="Java String objects are immutable so use StringBuilder or char[] inside loops.\n",
    )
    assert res_ok.exit_code == 0, res_ok.output
    assert "Correct" in res_ok.output
    assert "Concept - Strings & Immutability.md" in res_ok.output
    assert "## String Immutability" in res_ok.output

    # 5. Early quit -> exit 0 without grading 'quit'
    res_quit = runner.invoke(
        app,
        ["quiz", "--questions", "2", "--seed", "42"],
        input="quit\n",
    )
    assert res_quit.exit_code == 0, res_quit.output
    assert "Verdict:" not in res_quit.output


def test_prep_web_help_and_server_invocation(monkeypatch) -> None:
    from unittest.mock import MagicMock

    res_help = runner.invoke(app, ["web", "--help"])
    assert res_help.exit_code == 0
    assert "--host" in res_help.output
    assert "--port" in res_help.output
    assert "--open" in res_help.output

    mock_server = MagicMock()
    mock_server.serve_forever.side_effect = KeyboardInterrupt()
    called: dict[str, object] = {}

    def fake_create_server(service, host: str, port: int):
        called["host"] = host
        called["port"] = port
        return mock_server

    opened: list[str] = []
    monkeypatch.setattr("prep_buddy.cli.create_server", fake_create_server)
    monkeypatch.setattr("prep_buddy.cli.webbrowser.open", lambda url: opened.append(url))

    res_run = runner.invoke(app, ["web", "--host", "127.0.0.1", "--port", "8123", "--open"])
    assert res_run.exit_code == 0, res_run.output
    assert called == {"host": "127.0.0.1", "port": 8123}
    assert opened == ["http://127.0.0.1:8123"]
    mock_server.server_close.assert_called_once()


def test_prep_index_changed_prints_diff_summary(monkeypatch, tmp_path: Path) -> None:
    docs_dir = tmp_path / "docs"
    docs_dir.mkdir()
    (docs_dir / "a.md").write_text("# A\n## H1\nAlpha.\n", encoding="utf-8")

    monkeypatch.setenv("PREP_BUDDY_FAKE", "1")
    monkeypatch.setenv("PREP_BUDDY_DOCS_DIR", str(docs_dir))
    monkeypatch.setenv("PREP_BUDDY_INDEX_PATH", str(tmp_path / "index.json"))
    monkeypatch.setenv("PREP_BUDDY_CACHE_PATH", str(tmp_path / "embed_cache.json"))

    assert runner.invoke(app, ["index"]).exit_code == 0

    (docs_dir / "b.md").write_text("# B\n## H2\nBeta.\n", encoding="utf-8")
    res = runner.invoke(app, ["index", "--changed"])
    assert res.exit_code == 0, res.output
    assert "added=1" in res.output
    assert "modified=0" in res.output
    assert "removed=0" in res.output
    assert "unchanged=1" in res.output


def test_prep_chat_repl_commands_and_missing_index(monkeypatch, tmp_path: Path) -> None:
    docs_dir = tmp_path / "docs"
    strings_dir = docs_dir / "01. Intermediate Module" / "04. Strings"
    strings_dir.mkdir(parents=True)
    (strings_dir / "Concept - Strings & Immutability.md").write_text(
        "# Strings\n\n## String Immutability\n"
        "Java String objects are immutable; use StringBuilder or char[] inside loops.\n",
        encoding="utf-8",
    )

    monkeypatch.setenv("PREP_BUDDY_FAKE", "1")
    monkeypatch.setenv("PREP_BUDDY_DOCS_DIR", str(docs_dir))
    monkeypatch.setenv("PREP_BUDDY_INDEX_PATH", str(tmp_path / "index.json"))
    monkeypatch.setenv("PREP_BUDDY_CACHE_PATH", str(tmp_path / "embed_cache.json"))

    # Missing index -> exit 1
    res_missing = runner.invoke(app, ["chat"])
    assert res_missing.exit_code == 1
    assert "prep index" in res_missing.output.lower()

    assert runner.invoke(app, ["index"]).exit_code == 0

    res = runner.invoke(
        app,
        ["chat"],
        input="Why use StringBuilder?\n/topic Strings\n/clear\n/topic\nquit\n",
    )
    assert res.exit_code == 0, res.output
    assert "Concept - Strings & Immutability.md" in res.output
    assert "Topic filter set to 'Strings'" in res.output
    assert "Conversation history cleared" in res.output
    assert "Topic filter cleared" in res.output


def test_prep_review_and_stats_persist_and_prioritize(monkeypatch, tmp_path: Path) -> None:
    docs_dir = tmp_path / "docs"
    mod1 = docs_dir / "01. Intermediate Module"
    mod1.mkdir(parents=True)
    (mod1 / "AG Pairs.md").write_text(
        "# AG Pairs\n\n## Optimal\nCarry forward countG in O(N) time.\n",
        encoding="utf-8",
    )
    (mod1 / "Strings.md").write_text(
        "# Strings\n\n## Immutability\nString is immutable; use StringBuilder.\n",
        encoding="utf-8",
    )

    history_path = tmp_path / "study_history.json"
    monkeypatch.setenv("PREP_BUDDY_FAKE", "1")
    monkeypatch.setenv("PREP_BUDDY_DOCS_DIR", str(docs_dir))
    monkeypatch.setenv("PREP_BUDDY_INDEX_PATH", str(tmp_path / "index.json"))
    monkeypatch.setenv("PREP_BUDDY_CACHE_PATH", str(tmp_path / "embed_cache.json"))
    monkeypatch.setenv("PREP_BUDDY_HISTORY_PATH", str(history_path))

    assert runner.invoke(app, ["index"]).exit_code == 0

    # Empty stats -> 0 attempts
    res_empty_stats = runner.invoke(app, ["stats"])
    assert res_empty_stats.exit_code == 0, res_empty_stats.output
    assert "0" in res_empty_stats.output

    # Answer AG Pairs incorrectly via prep quiz (records Incorrect)
    res_quiz = runner.invoke(
        app,
        ["quiz", "--topic", "AG Pairs", "--questions", "1", "--seed", "1"],
        input="wrong answer\n",
    )
    assert res_quiz.exit_code == 0, res_quiz.output
    assert history_path.exists()

    # prep review should prioritize AG Pairs (Incorrect) first
    res_review = runner.invoke(
        app,
        ["review", "--questions", "1"],
        input="Carry forward countG in O(N) time.\n",
    )
    assert res_review.exit_code == 0, res_review.output
    assert "AG Pairs.md" in res_review.output

    # prep stats displays module table
    res_stats = runner.invoke(app, ["stats"])
    assert res_stats.exit_code == 0, res_stats.output
    assert "01. Intermediate Module" in res_stats.output
    assert "50.0%" in res_stats.output








