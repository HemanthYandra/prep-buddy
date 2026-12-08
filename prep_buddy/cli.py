"""Typer CLI entry point for Prep Buddy."""

from __future__ import annotations

import json
import webbrowser

import typer
from rich.console import Console

from prep_buddy.chunker import chunk_directory
from prep_buddy.config import Settings, load_settings
from prep_buddy.embeddings import Embedder
from prep_buddy.evaluator import load_golden_cases, run_evaluation
from prep_buddy.generator import AnswerGenerator, AskResponse
from prep_buddy.quiz import QuizEngine, filter_chunks_by_topic, select_quiz_chunks
from prep_buddy.retriever import hybrid_search
from prep_buddy.search import IndexStore
from prep_buddy.web import WebService, create_server

app = typer.Typer(help="Prep Buddy: Grounded DSA interview Q&A CLI.")
console = Console()
status_console = Console(stderr=True)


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
    with status_console.status("[cyan]Searching notes and generating answer...[/cyan]"):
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


@app.command("quiz")
def quiz_cmd(
    topic: str | None = typer.Option(
        None, "--topic", help="Filter chunks by topic (filename, path, or heading)."
    ),
    questions: int = typer.Option(1, "--questions", help="Number of quiz questions to ask."),
    seed: int | None = typer.Option(
        None, "--seed", help="Random seed for reproducible chunk selection."
    ),
) -> None:
    """Run an interactive active-recall quiz grounded in indexed docs/."""
    if questions < 1:
        console.print("[red]Invalid --questions value: must be at least 1.[/red]")
        raise typer.Exit(code=1)

    settings = load_settings()
    try:
        store = IndexStore.load(settings.index_path)
    except Exception as exc:
        console.print(f"[red]Quiz failed: {type(exc).__name__}: {exc}[/red]")
        raise typer.Exit(code=1) from exc

    filtered = filter_chunks_by_topic(store.chunks, topic)
    if not filtered:
        label = f" matching topic '{topic}'" if topic else ""
        console.print(f"[red]No indexed chunks found{label}.[/red]")
        raise typer.Exit(code=1)

    selected = select_quiz_chunks(filtered, questions=questions, seed=seed)
    engine = QuizEngine(settings)

    for idx, chunk in enumerate(selected, start=1):
        try:
            with status_console.status(f"[cyan]Generating question {idx}/{len(selected)}...[/cyan]"):
                quiz_q = engine.generate_question(chunk)
        except Exception as exc:
            console.print(f"[red]Quiz generation failed: {type(exc).__name__}: {exc}[/red]")
            raise typer.Exit(code=1) from exc

        console.print(f"\n[bold cyan]Question {idx}/{len(selected)}:[/bold cyan] {quiz_q.question}")
        user_answer = typer.prompt(
            "Your answer (or 'quit'/'exit' to stop)", default="", show_default=False
        )
        if user_answer.strip().lower() in {"quit", "exit"}:
            console.print("[yellow]Quiz ended early.[/yellow]")
            return

        try:
            with status_console.status("[cyan]Evaluating your answer...[/cyan]"):
                ev = engine.evaluate_answer(quiz_q, user_answer)
        except Exception as exc:
            console.print(f"[red]Quiz evaluation failed: {type(exc).__name__}: {exc}[/red]")
            raise typer.Exit(code=1) from exc

        verdict_color = (
            "green"
            if ev.verdict == "Correct"
            else ("yellow" if ev.verdict == "Partially Correct" else "red")
        )
        console.print(f"[{verdict_color}]Verdict: {ev.verdict}[/{verdict_color}]")
        console.print(
            f"[green]Covered:[/green] {', '.join(ev.covered_points) if ev.covered_points else 'None'}"
        )
        console.print(
            f"[red]Missed:[/red] {', '.join(ev.missed_points) if ev.missed_points else 'None'}"
        )
        console.print(f"[bold]Reference Answer:[/bold] {ev.reference_answer}")
        console.print(f"[dim]Citation: {ev.doc_file} ({ev.heading})[/dim]")


@app.command("web")
def web_cmd(
    host: str = typer.Option("127.0.0.1", "--host", help="Host interface to bind."),
    port: int = typer.Option(8000, "--port", help="Port to listen on."),
    open_browser: bool = typer.Option(
        False, "--open", help="Open the local web UI in the default browser."
    ),
) -> None:
    """Start the local Prep Buddy web UI server."""
    settings = load_settings()
    service = WebService(settings)
    server = create_server(service, host=host, port=port)
    url = f"http://{host}:{port}"
    console.print(f"[green]Prep Buddy Web UI running at {url}[/green] (Ctrl+C to stop)")
    if open_browser:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        console.print("\n[yellow]Shutting down Prep Buddy Web UI.[/yellow]")
    finally:
        server.server_close()
