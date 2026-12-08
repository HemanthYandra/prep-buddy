"""Local HTTP server and JSON API for the Prep Buddy web UI."""

from __future__ import annotations

import json
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from prep_buddy.chat import ChatEngine, ChatTurn
from prep_buddy.config import Settings
from prep_buddy.embeddings import Embedder
from prep_buddy.generator import AnswerGenerator
from prep_buddy.history import (
    QuizAttempt,
    StudyHistoryStore,
    compute_module_stats,
    prioritize_review_chunks,
    utc_now_iso,
)
from prep_buddy.indexer import index_vault
from prep_buddy.quiz import QuizEngine, QuizQuestion, filter_chunks_by_topic, select_quiz_chunks
from prep_buddy.retriever import filter_store_by_source_file, hybrid_search
from prep_buddy.search import IndexStore

_UI_HTML_PATH = Path(__file__).parent / "web_ui.html"


class WebServiceError(Exception):
    """HTTP-mapped service error."""

    def __init__(self, status_code: int, error_type: str, message: str) -> None:
        super().__init__(message)
        self.status_code = status_code
        self.error_type = error_type
        self.message = message


class WebService:
    """Stateless-per-request service backing the Prep Buddy web UI."""

    def __init__(self, settings: Settings) -> None:
        self.settings = settings

    def _load_store(self) -> IndexStore:
        try:
            return IndexStore.load(self.settings.index_path)
        except FileNotFoundError as exc:
            raise WebServiceError(HTTPStatus.SERVICE_UNAVAILABLE, "IndexNotFound", str(exc)) from exc

    def health(self) -> dict[str, object]:
        try:
            store = IndexStore.load(self.settings.index_path)
            return {"status": "ok", "index_loaded": True, "chunk_count": len(store.chunks)}
        except FileNotFoundError:
            return {"status": "ok", "index_loaded": False, "chunk_count": 0}

    def vault_tree(self) -> dict[str, object]:
        store = self._load_store()
        grouped: dict[str, dict[str, object]] = {}
        for chunk in store.chunks:
            rel_path = chunk.rel_path or chunk.doc_file
            folder = Path(rel_path).parent.as_posix()
            if folder == ".":
                folder = "(root)"
            if rel_path not in grouped:
                grouped[rel_path] = {
                    "doc_file": chunk.doc_file,
                    "rel_path": rel_path,
                    "folder": folder,
                    "chunk_count": 0,
                }
            grouped[rel_path]["chunk_count"] = int(grouped[rel_path]["chunk_count"]) + 1

        notes = sorted(grouped.values(), key=lambda n: str(n["rel_path"]).lower())
        return {"notes": notes}

    def vault_file(self, rel_path: str) -> dict[str, object]:
        if not rel_path.strip():
            raise WebServiceError(HTTPStatus.BAD_REQUEST, "ValidationError", "rel_path is required.")
        store = self._load_store()
        matches = [c for c in store.chunks if (c.rel_path or c.doc_file) == rel_path]
        if not matches:
            raise WebServiceError(
                HTTPStatus.NOT_FOUND, "NotFound", f"Note not found in index: {rel_path}"
            )
        raw_markdown: str | None = None
        docs_root = self.settings.docs_dir.resolve()
        candidate = (docs_root / rel_path).resolve()
        if candidate.is_relative_to(docs_root) and candidate.is_file():
            raw_text = candidate.read_text(encoding="utf-8")
            if raw_text.startswith("---\n"):
                end_fm = raw_text.find("\n---\n", 4)
                if end_fm != -1:
                    raw_text = raw_text[end_fm + 5 :].lstrip("\n")
            raw_markdown = raw_text

        payload: dict[str, object] = {
            "doc_file": matches[0].doc_file,
            "rel_path": matches[0].rel_path or matches[0].doc_file,
            "chunks": [
                {"heading": c.heading, "text": c.text, "content_hash": c.content_hash}
                for c in matches
            ],
        }
        if raw_markdown is not None:
            payload["raw_markdown"] = raw_markdown
        return payload

    def ask(
        self,
        question: str,
        topic: str | None = None,
        source_file: str | None = None,
    ) -> dict[str, object]:
        if not question or not question.strip():
            raise WebServiceError(
                HTTPStatus.BAD_REQUEST, "ValidationError", "Question must not be empty."
            )
        store = self._load_store()
        search_store = store
        if topic and topic.strip():
            filtered = filter_chunks_by_topic(store.chunks, topic)
            if not filtered:
                raise WebServiceError(
                    HTTPStatus.NOT_FOUND,
                    "TopicNotFound",
                    f"No indexed chunks found matching topic '{topic}'.",
                )
            keep_hashes = {c.content_hash for c in filtered}
            filtered_chunks = []
            filtered_vectors = []
            for c, v in zip(store.chunks, store.vectors, strict=True):
                if c.content_hash in keep_hashes:
                    filtered_chunks.append(c)
                    filtered_vectors.append(v)
            search_store = IndexStore(
                embed_model=store.embed_model, chunks=filtered_chunks, vectors=filtered_vectors
            )
        if source_file and source_file.strip():
            search_store = filter_store_by_source_file(search_store, source_file)

        try:
            embedder = Embedder(self.settings)
            if (
                self.settings.fake_mode
                and search_store.vectors
                and len(search_store.vectors[0]) != 384
            ):
                query_vec = embedder.embed_texts(
                    [question], is_query=True, dim=len(search_store.vectors[0])
                )[0]
            else:
                query_vec = embedder.embed_texts([question], is_query=True)[0]
            hits = hybrid_search(
                search_store,
                query_vec,
                query_text=question,
                top_k=self.settings.top_k,
                threshold=self.settings.similarity_threshold,
            )
        except Exception as exc:
            raise WebServiceError(
                HTTPStatus.BAD_GATEWAY, type(exc).__name__, str(exc)
            ) from exc

        resp = AnswerGenerator(self.settings).generate(question, hits)
        if resp.status == "error":
            err = resp.error or {"type": "GenerationError", "message": "Generation failed."}
            raise WebServiceError(HTTPStatus.BAD_GATEWAY, err["type"], err["message"])

        rel_lookup = {
            (h.chunk.doc_file, h.chunk.heading): (h.chunk.rel_path or h.chunk.doc_file)
            for h in hits
        }
        citations = [
            {
                "doc_file": c["doc_file"],
                "heading": c["heading"],
                "rel_path": rel_lookup.get((c["doc_file"], c["heading"]), c["doc_file"]),
            }
            for c in resp.citations
        ]
        chunk_previews = [
            {
                "doc_file": h.chunk.doc_file,
                "heading": h.chunk.heading,
                "rel_path": h.chunk.rel_path or h.chunk.doc_file,
                "text": h.chunk.text,
                "score": round(h.score, 4),
            }
            for h in hits
        ]
        return {
            "status": resp.status,
            "answer": resp.answer,
            "citations": citations,
            "chunks": chunk_previews,
        }

    def quiz_question(
        self,
        topic: str | None = None,
        seed: int | None = None,
        mode: str = "random",
        include_all: bool = False,
    ) -> dict[str, object]:
        store = self._load_store()
        filtered = filter_chunks_by_topic(store.chunks, topic)
        if not filtered:
            raise WebServiceError(
                HTTPStatus.NOT_FOUND,
                "TopicNotFound",
                f"No indexed chunks found matching topic '{topic}'.",
            )
        if mode == "review":
            history = StudyHistoryStore.load(self.settings.history_path)
            prioritized = prioritize_review_chunks(filtered, history, include_all=include_all)
            if not prioritized:
                raise WebServiceError(
                    HTTPStatus.NOT_FOUND,
                    "AllMastered",
                    "All matching chunks are already mastered.",
                )
            chunk = prioritized[0]
        else:
            chunk = select_quiz_chunks(filtered, questions=1, seed=seed)[0]
        try:
            q = QuizEngine(self.settings).generate_question(chunk)
        except Exception as exc:
            raise WebServiceError(HTTPStatus.BAD_GATEWAY, type(exc).__name__, str(exc)) from exc
        return {
            "chunk_hash": chunk.content_hash,
            "question": q.question,
            "doc_file": chunk.doc_file,
            "heading": chunk.heading,
            "rel_path": chunk.rel_path or chunk.doc_file,
        }

    def quiz_evaluate(
        self, chunk_hash: str, question: str, user_answer: str
    ) -> dict[str, object]:
        store = self._load_store()
        chunk = next((c for c in store.chunks if c.content_hash == chunk_hash), None)
        if chunk is None:
            raise WebServiceError(
                HTTPStatus.NOT_FOUND, "NotFound", f"Unknown chunk_hash: {chunk_hash}"
            )
        try:
            ev = QuizEngine(self.settings).evaluate_answer(
                QuizQuestion(question=question, chunk=chunk), user_answer
            )
        except Exception as exc:
            raise WebServiceError(HTTPStatus.BAD_GATEWAY, type(exc).__name__, str(exc)) from exc

        history = StudyHistoryStore.load(self.settings.history_path)
        history.record(
            QuizAttempt(
                doc_file=chunk.doc_file,
                rel_path=chunk.rel_path or chunk.doc_file,
                heading=chunk.heading,
                content_hash=chunk.content_hash,
                verdict=ev.verdict,
                missed_points=ev.missed_points,
                timestamp=utc_now_iso(),
            )
        )
        history.save(self.settings.history_path)

        return {
            "verdict": ev.verdict,
            "covered_points": ev.covered_points,
            "missed_points": ev.missed_points,
            "reference_answer": ev.reference_answer,
            "doc_file": ev.doc_file,
            "heading": ev.heading,
            "rel_path": chunk.rel_path or chunk.doc_file,
        }

    def stats(self) -> dict[str, object]:
        history = StudyHistoryStore.load(self.settings.history_path)
        return compute_module_stats(history)

    def vault_upload(
        self, filename: str, content: str, folder: str | None = None
    ) -> dict[str, object]:
        clean_name = Path(filename.strip()).name
        if not filename.strip() or ".." in filename or "/" in filename or "\\" in filename:
            raise WebServiceError(
                HTTPStatus.BAD_REQUEST,
                "ValidationError",
                "Filename must be a plain .md filename without path separators.",
            )
        if not clean_name.lower().endswith(".md"):
            raise WebServiceError(
                HTTPStatus.BAD_REQUEST,
                "ValidationError",
                "Only Markdown (.md) files can be uploaded.",
            )

        docs_root = self.settings.docs_dir.resolve()
        docs_root.mkdir(parents=True, exist_ok=True)
        rel_dir = Path(folder.strip()) if folder and folder.strip() else Path(".")
        if rel_dir.is_absolute() or ".." in rel_dir.parts:
            raise WebServiceError(
                HTTPStatus.BAD_REQUEST,
                "ValidationError",
                "Invalid target folder.",
            )
        target = (docs_root / rel_dir / clean_name).resolve()
        if not target.is_relative_to(docs_root):
            raise WebServiceError(
                HTTPStatus.BAD_REQUEST,
                "ValidationError",
                "Target path escapes docs directory.",
            )
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
        rel_path = target.relative_to(docs_root).as_posix()
        return {"status": "ok", "doc_file": target.name, "rel_path": rel_path}

    def reindex(self, changed_only: bool = True) -> dict[str, object]:
        try:
            summary = index_vault(self.settings, changed_only=changed_only)
        except Exception as exc:
            raise WebServiceError(HTTPStatus.BAD_GATEWAY, type(exc).__name__, str(exc)) from exc
        return {"status": "ok", **summary.to_dict()}

    def chat(
        self,
        message: str,
        history: list[dict[str, object]] | None = None,
        topic: str | None = None,
        source_file: str | None = None,
    ) -> dict[str, object]:
        turns = [ChatTurn.from_dict(t) for t in (history or []) if isinstance(t, dict)]
        resp = ChatEngine(self.settings).reply(
            message, history=turns, topic=topic, source_file=source_file
        )
        if resp.status == "error":
            err = resp.error or {"type": "ChatError", "message": "Chat request failed."}
            etype = err["type"]
            code = (
                HTTPStatus.BAD_REQUEST
                if etype == "ValidationError"
                else (
                    HTTPStatus.NOT_FOUND
                    if etype == "TopicNotFound"
                    else (
                        HTTPStatus.SERVICE_UNAVAILABLE
                        if etype == "FileNotFoundError"
                        else HTTPStatus.BAD_GATEWAY
                    )
                )
            )
            raise WebServiceError(code, etype, err["message"])
        return resp.to_dict()


def dispatch_request(
    service: WebService,
    method: str,
    target: str,
    body: bytes = b"",
) -> tuple[int, str, bytes]:
    """Route an HTTP method + path (+ optional JSON body) and return (status, content_type, bytes)."""
    parsed = urlparse(target)
    try:
        if method == "GET":
            if parsed.path == "/":
                html = _UI_HTML_PATH.read_text(encoding="utf-8")
                return HTTPStatus.OK, "text/html; charset=utf-8", html.encode("utf-8")
            if parsed.path == "/api/health":
                return (
                    HTTPStatus.OK,
                    "application/json; charset=utf-8",
                    json.dumps(service.health()).encode("utf-8"),
                )
            if parsed.path == "/api/stats":
                return (
                    HTTPStatus.OK,
                    "application/json; charset=utf-8",
                    json.dumps(service.stats()).encode("utf-8"),
                )
            if parsed.path in {"/api/vault/tree", "/api/vault"}:
                return (
                    HTTPStatus.OK,
                    "application/json; charset=utf-8",
                    json.dumps(service.vault_tree()).encode("utf-8"),
                )
            if parsed.path in {"/api/vault/file", "/api/vault/note"}:
                params = parse_qs(parsed.query)
                rel_path = (params.get("rel_path") or params.get("path") or [""])[0]
                return (
                    HTTPStatus.OK,
                    "application/json; charset=utf-8",
                    json.dumps(service.vault_file(rel_path)).encode("utf-8"),
                )
            return (
                HTTPStatus.NOT_FOUND,
                "application/json; charset=utf-8",
                json.dumps(
                    {"error": {"type": "NotFound", "message": f"Unknown route: {parsed.path}"}}
                ).encode("utf-8"),
            )

        if method == "POST":
            raw = body if body else b"{}"
            try:
                data = json.loads(raw.decode("utf-8"))
                if not isinstance(data, dict):
                    raise ValueError("JSON body must be an object.")
            except Exception as exc:
                raise WebServiceError(
                    HTTPStatus.BAD_REQUEST, "InvalidJSON", f"Invalid request JSON: {exc}"
                ) from exc

            if parsed.path == "/api/ask":
                res = service.ask(
                    question=str(data.get("question", "")),
                    topic=str(data["topic"]) if data.get("topic") else None,
                    source_file=str(data["source_file"]) if data.get("source_file") else None,
                )
                return (
                    HTTPStatus.OK,
                    "application/json; charset=utf-8",
                    json.dumps(res).encode("utf-8"),
                )
            if parsed.path == "/api/quiz/question":
                seed_val = data.get("seed")
                seed = int(seed_val) if seed_val is not None else None
                res = service.quiz_question(
                    topic=str(data["topic"]) if data.get("topic") else None,
                    seed=seed,
                    mode=str(data.get("mode", "random")),
                    include_all=bool(data.get("include_all", False)),
                )
                return (
                    HTTPStatus.OK,
                    "application/json; charset=utf-8",
                    json.dumps(res).encode("utf-8"),
                )
            if parsed.path == "/api/quiz/evaluate":
                res = service.quiz_evaluate(
                    chunk_hash=str(data.get("chunk_hash", "")),
                    question=str(data.get("question", "")),
                    user_answer=str(data.get("user_answer", "")),
                )
                return (
                    HTTPStatus.OK,
                    "application/json; charset=utf-8",
                    json.dumps(res).encode("utf-8"),
                )
            if parsed.path == "/api/index/reindex":
                changed_only = bool(data.get("changed_only", True))
                res = service.reindex(changed_only=changed_only)
                return (
                    HTTPStatus.OK,
                    "application/json; charset=utf-8",
                    json.dumps(res).encode("utf-8"),
                )
            if parsed.path == "/api/chat":
                raw_hist = data.get("history")
                hist = raw_hist if isinstance(raw_hist, list) else []
                res = service.chat(
                    message=str(data.get("message", "")),
                    history=hist,
                    topic=str(data["topic"]) if data.get("topic") else None,
                    source_file=str(data["source_file"]) if data.get("source_file") else None,
                )
                return (
                    HTTPStatus.OK,
                    "application/json; charset=utf-8",
                    json.dumps(res).encode("utf-8"),
                )
            if parsed.path == "/api/vault/upload":
                res = service.vault_upload(
                    filename=str(data.get("filename", "")),
                    content=str(data.get("content", "")),
                    folder=str(data["folder"]) if data.get("folder") else None,
                )
                return (
                    HTTPStatus.OK,
                    "application/json; charset=utf-8",
                    json.dumps(res).encode("utf-8"),
                )
            return (
                HTTPStatus.NOT_FOUND,
                "application/json; charset=utf-8",
                json.dumps(
                    {"error": {"type": "NotFound", "message": f"Unknown route: {parsed.path}"}}
                ).encode("utf-8"),
            )

        return (
            HTTPStatus.METHOD_NOT_ALLOWED,
            "application/json; charset=utf-8",
            json.dumps({"error": {"type": "MethodNotAllowed", "message": method}}).encode("utf-8"),
        )
    except WebServiceError as exc:
        return (
            exc.status_code,
            "application/json; charset=utf-8",
            json.dumps(
                {"status": "error", "error": {"type": exc.error_type, "message": exc.message}}
            ).encode("utf-8"),
        )


def create_server(
    service: WebService, host: str = "127.0.0.1", port: int = 8000
) -> ThreadingHTTPServer:
    """Create a ThreadingHTTPServer bound to `(host, port)` backed by `service`."""

    class PrepBuddyHandler(BaseHTTPRequestHandler):
        def log_message(self, format: str, *args) -> None:  # noqa: A002
            return

        def _write(self, status_code: int, content_type: str, payload: bytes) -> None:
            self.send_response(status_code)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)

        def do_GET(self) -> None:  # noqa: N802
            status, ctype, payload = dispatch_request(service, "GET", self.path)
            self._write(status, ctype, payload)

        def do_POST(self) -> None:  # noqa: N802
            length = int(self.headers.get("Content-Length", "0"))
            raw = self.rfile.read(length) if length > 0 else b""
            status, ctype, payload = dispatch_request(service, "POST", self.path, raw)
            self._write(status, ctype, payload)

    return ThreadingHTTPServer((host, port), PrepBuddyHandler)
