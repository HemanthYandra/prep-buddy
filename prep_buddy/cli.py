"""Typer CLI entry point for Prep Buddy."""

from __future__ import annotations

import json

import typer
from rich.console import Console

from prep_buddy.chunker import chunk_directory
from prep_buddy.config import Settings, load_settings
from prep_buddy.embeddings import Embedder
from prep_buddy.evaluator import load_golden_cases, run_evaluation
from prep_buddy.generator import AnswerGenerator, AskResponse
from prep_buddy.retriever import hybrid_search
from prep_buddy.search import IndexStore

app = typer.Typer(help="Prep Buddy: Grounded DSA interview Q&A CLI.")
console = Console()


def answer_question(question: str, settings: Settings) -> AskResponse:
    """Run the full embed -> search -> generate pipeline for a single question."""
    if not question or not question.strip():
        return AskResponse(
            status="error",
            answer="",
            citations=[],
            error={"type": "ValidationError", "message": "Question must not be empty."},
        )

    try:
        store = IndexStore.load(settings.index_path)
        embedder = Embedder(settings)
        query_vec = embedder.embed_texts([question], is_query=True)[0]
        hits = hybrid_search(
            store,
            query_vec,
            query_text=question,
            top_k=settings.top_k,
            threshold=settings.similarity_threshold,
        )
    except Exception as exc:
        return AskResponse(
            status="error",
            answer="",
            citations=[],
            error={"type": type(exc).__name__, "message": str(exc)},
        )

    generator = AnswerGenerator(settings)
    return generator.generate(question, hits)


@app.command("index")
def index_cmd() -> None:
    """Build or update the search index from docs/."""
    settings = load_settings()
    try:
        chunks, chunk_stats = chunk_directory(settings.docs_dir)
        embedder = Embedder(settings)
        embed_inputs = [f"{c.doc_file}\n{c.heading}\n{c.text}" for c in chunks]
        hashes = [c.content_hash for c in chunks]
        vectors, cache_stats = embedder.embed_with_cache(embed_inputs, hashes)

        model_tag = (
            "fake"
            if settings.fake_mode
            else f"{settings.embed_provider}:{settings.embed_model}"
        )
        store = IndexStore(embed_model=model_tag, chunks=chunks, vectors=vectors)
        store.save(settings.index_path)

        skipped = chunk_stats["skipped_files"]
        console.print(
            f"[green]Indexed {chunk_stats['indexed_files']} files "
            f"({chunk_stats['total_chunks']} chunks).[/green] "
            f"Skipped {len(skipped)} deprecated file(s). "
            f"Cache: {cache_stats['hits']} hits, {cache_stats['misses']} misses."
        )
    except Exception as exc:
        console.print(f"[red]Index failed: {type(exc).__name__}: {exc}[/red]")
        raise typer.Exit(code=1) from exc


@app.command("ask")
def ask_cmd(question: str = typer.Argument(..., help="Question in plain English.")) -> None:
    """Answer a DSA question strictly from indexed docs/."""
    settings = load_settings()
    resp = answer_question(question, settings)
    typer.echo(json.dumps(resp.to_dict()))
    if resp.status == "error":
        raise typer.Exit(code=1)


@app.command("eval")
def eval_cmd(debug: bool = typer.Option(False, "--debug", help="Show exact failure reasons.")) -> None:
    """Run golden evaluation against evals/golden.jsonl."""
    settings = load_settings()
    try:
        cases = load_golden_cases(settings.eval_path)
        IndexStore.load(settings.index_path)
    except Exception as exc:
        console.print(f"[red]Eval failed: {type(exc).__name__}: {exc}[/red]")
        raise typer.Exit(code=1) from exc

    results = run_evaluation(cases, lambda q: answer_question(q, settings))
    total = len(results)
    passed = sum(1 for r in results if r.passed)
    rate = (passed / total * 100.0) if total else 0.0

    console.print(f"Passed: {passed}/{total} ({rate:.1f}%)")

    if debug:
        failures = [r for r in results if not r.passed]
        for res in failures:
            console.print(f"[red]FAIL {res.case.id}[/red]: {res.case.question}")
            for reason in res.reasons:
                console.print(f"  - {reason}")
