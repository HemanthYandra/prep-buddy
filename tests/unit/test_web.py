"""Unit and API dispatch tests for prep_buddy.web."""

from __future__ import annotations

import json
import urllib.parse
from pathlib import Path

from prep_buddy.chunker import DocChunk
from prep_buddy.config import Settings
from prep_buddy.embeddings import Embedder
from prep_buddy.search import IndexStore
from prep_buddy.web import WebService, dispatch_request


def _build_test_settings(tmp_path: Path) -> Settings:
    docs_dir = tmp_path / "docs"
    strings_dir = docs_dir / "01. Intermediate Module" / "04. Strings"
    strings_dir.mkdir(parents=True)
    (strings_dir / "Concept - Strings & Immutability.md").write_text(
        "# Strings\n\n## String Immutability & `StringBuilder`\n"
        "Java String objects are immutable; use StringBuilder or char[] in loops.\n",
        encoding="utf-8",
    )
    patterns_dir = docs_dir / "Patterns"
    patterns_dir.mkdir(parents=True)
    (patterns_dir / "Pattern - Sliding Window.md").write_text(
        "# Sliding Window\n\n## Complexity\nTime Complexity: O(N), Space Complexity: O(1).\n",
        encoding="utf-8",
    )

    settings = Settings(
        gemini_api_key=None,
        fake_mode=True,
        embed_provider="fastembed",
        embed_model="BAAI/bge-small-en-v1.5",
        gen_model="gemini-3.5-flash-lite",
        docs_dir=docs_dir,
        index_path=tmp_path / "index.json",
        cache_path=tmp_path / "embed_cache.json",
        history_path=tmp_path / "study_history.json",
        similarity_threshold=0.22,
    )
    chunks = [
        DocChunk(
            doc_file="Concept - Strings & Immutability.md",
            rel_path="01. Intermediate Module/04. Strings/Concept - Strings & Immutability.md",
            heading="## String Immutability & `StringBuilder`",
            text="Java String objects are immutable; use StringBuilder or char[] in loops.",
            content_hash="h_strings",
        ),
        DocChunk(
            doc_file="Pattern - Sliding Window.md",
            rel_path="Patterns/Pattern - Sliding Window.md",
            heading="## Complexity",
            text="Time Complexity: O(N), Space Complexity: O(1).",
            content_hash="h_window",
        ),
    ]
    embedder = Embedder(settings)
    vecs = embedder.embed_texts([f"{c.doc_file}\n{c.heading}\n{c.text}" for c in chunks])
    IndexStore(embed_model="fake", chunks=chunks, vectors=vecs).save(settings.index_path)
    return settings


def _call(service: WebService, method: str, path: str, payload: dict | None = None):
    raw = json.dumps(payload).encode("utf-8") if payload is not None else b""
    status, _ctype, out = dispatch_request(service, method, path, raw)
    return int(status), out.decode("utf-8")


def test_web_routes_serve_ui_and_all_api_endpoints(tmp_path: Path) -> None:
    settings = _build_test_settings(tmp_path)
    service = WebService(settings)

    # 1. GET / serves dark-mode HTML UI
    status, html = _call(service, "GET", "/")
    assert status == 200
    assert "Prep Buddy" in html
    assert "Vault Browser" in html

    # 2. GET /api/health
    status, body = _call(service, "GET", "/api/health")
    assert status == 200
    health = json.loads(body)
    assert health["status"] == "ok"
    assert health["index_loaded"] is True
    assert health["chunk_count"] == 2

    # 3. GET /api/vault/tree
    status, body = _call(service, "GET", "/api/vault/tree")
    assert status == 200
    tree = json.loads(body)
    rel_paths = {n["rel_path"] for n in tree["notes"]}
    assert "01. Intermediate Module/04. Strings/Concept - Strings & Immutability.md" in rel_paths
    assert "Patterns/Pattern - Sliding Window.md" in rel_paths

    # 4. GET /api/vault/file
    q_path = urllib.parse.quote(
        "01. Intermediate Module/04. Strings/Concept - Strings & Immutability.md"
    )
    status, body = _call(service, "GET", f"/api/vault/file?rel_path={q_path}")
    assert status == 200
    note = json.loads(body)
    assert note["doc_file"] == "Concept - Strings & Immutability.md"
    assert len(note["chunks"]) == 1

    # 5. POST /api/ask (grounded)
    status, body = _call(
        service,
        "POST",
        "/api/ask",
        {"question": "Why use StringBuilder when String is immutable?", "topic": "Strings"},
    )
    assert status == 200
    ask_ok = json.loads(body)
    assert ask_ok["status"] == "answered"
    assert ask_ok["citations"][0]["doc_file"] == "Concept - Strings & Immutability.md"
    assert ask_ok["citations"][0]["rel_path"].startswith("01. Intermediate Module/")
    assert len(ask_ok["chunks"]) >= 1

    # 6. POST /api/ask (not_found)
    status, body = _call(
        service,
        "POST",
        "/api/ask",
        {"question": "How does Dijkstra shortest path priority queue work?"},
    )
    assert status == 200
    ask_nf = json.loads(body)
    assert ask_nf["status"] == "not_found"
    assert ask_nf["citations"] == []

    # 7. POST /api/quiz/question & /api/quiz/evaluate
    status, body = _call(
        service,
        "POST",
        "/api/quiz/question",
        {"topic": "Strings", "seed": 42},
    )
    assert status == 200
    q_payload = json.loads(body)
    assert q_payload["doc_file"] == "Concept - Strings & Immutability.md"

    status, body = _call(
        service,
        "POST",
        "/api/quiz/evaluate",
        {
            "chunk_hash": q_payload["chunk_hash"],
            "question": q_payload["question"],
            "user_answer": "Java String objects are immutable so use StringBuilder or char[] in loops.",
        },
    )
    assert status == 200
    ev = json.loads(body)
    assert ev["verdict"] == "Correct"
    assert ev["doc_file"] == "Concept - Strings & Immutability.md"

    # 8. Error cases: empty question -> 400, unknown file -> 404, unknown topic -> 404
    status, _ = _call(service, "POST", "/api/ask", {"question": "  "})
    assert status == 400

    status, _ = _call(service, "GET", "/api/vault/file?rel_path=missing.md")
    assert status == 404

    status, _ = _call(service, "POST", "/api/quiz/question", {"topic": "NoSuchTopic"})
    assert status == 404


def test_web_service_reports_missing_index_cleanly(tmp_path: Path) -> None:
    settings = Settings(
        gemini_api_key=None,
        fake_mode=True,
        embed_provider="fastembed",
        embed_model="BAAI/bge-small-en-v1.5",
        gen_model="gemini-3.5-flash-lite",
        docs_dir=tmp_path / "docs",
        index_path=tmp_path / "missing_index.json",
        cache_path=tmp_path / "embed_cache.json",
    )
    service = WebService(settings)
    health = service.health()
    assert health["index_loaded"] is False
    assert health["chunk_count"] == 0

    status, body = _call(service, "GET", "/api/vault/tree")
    assert status == 503
    assert json.loads(body)["error"]["type"] == "IndexNotFound"


def test_web_reindex_endpoint_and_ui_button(tmp_path: Path) -> None:
    settings = _build_test_settings(tmp_path)
    service = WebService(settings)

    # UI contains Re-index button
    status, html = _call(service, "GET", "/")
    assert status == 200
    assert "Re-index" in html
    assert "/api/index/reindex" in html

    # Initial full reindex to populate file_meta
    status, body = _call(service, "POST", "/api/index/reindex", {"changed_only": False})
    assert status == 200
    res_full = json.loads(body)
    assert res_full["status"] == "ok"
    assert res_full["total_chunks"] == 2

    # Add a new note in docs/ and call incremental reindex (default changed_only: True)
    new_note = settings.docs_dir / "Patterns" / "Pattern - Two Pointers.md"
    new_note.write_text("# Two Pointers\n\n## Idea\nLeft and right pointers.\n", encoding="utf-8")

    status, body = _call(service, "POST", "/api/index/reindex", {})
    assert status == 200
    res_inc = json.loads(body)
    assert res_inc["changed_only"] is True
    assert res_inc["added"] == 1
    assert res_inc["unchanged"] == 2
    assert res_inc["total_chunks"] == 3

    # Health and Vault Tree reflect updated index without restarting server
    status, health_body = _call(service, "GET", "/api/health")
    assert status == 200
    assert json.loads(health_body)["chunk_count"] == 3

    status, tree_body = _call(service, "GET", "/api/vault/tree")
    assert status == 200
    rel_paths = {n["rel_path"] for n in json.loads(tree_body)["notes"]}
    assert "Patterns/Pattern - Two Pointers.md" in rel_paths


def test_web_chat_multi_turn_endpoint_and_ui_clear_thread(tmp_path: Path) -> None:
    settings = _build_test_settings(tmp_path)
    service = WebService(settings)

    status, html = _call(service, "GET", "/")
    assert status == 200
    assert "Clear Thread" in html
    assert "/api/chat" in html

    # Turn 1 via /api/chat
    status, body = _call(
        service,
        "POST",
        "/api/chat",
        {"message": "Why use StringBuilder when String is immutable?", "history": [], "topic": "Strings"},
    )
    assert status == 200
    r1 = json.loads(body)
    assert r1["status"] == "answered"
    assert len(r1["history"]) == 2
    assert r1["citations"][0]["doc_file"] == "Concept - Strings & Immutability.md"

    # Turn 2 follow-up via /api/chat passing history
    status, body = _call(
        service,
        "POST",
        "/api/chat",
        {"message": "What about char[] in it?", "history": r1["history"], "topic": "Strings"},
    )
    assert status == 200
    r2 = json.loads(body)
    assert r2["status"] == "answered"
    assert len(r2["history"]) == 4

    # Empty message -> 400
    status, _ = _call(service, "POST", "/api/chat", {"message": "  ", "history": []})
    assert status == 400

    # Existing /api/ask remains intact
    status, body = _call(
        service,
        "POST",
        "/api/ask",
        {"question": "Why use StringBuilder when String is immutable?"},
    )
    assert status == 200
    assert json.loads(body)["status"] == "answered"


def test_web_stats_and_review_mode_persist_and_prioritize(tmp_path: Path) -> None:
    settings = _build_test_settings(tmp_path)
    service = WebService(settings)

    status, html = _call(service, "GET", "/")
    assert status == 200
    assert "Review Weak Spots" in html
    assert "/api/stats" in html

    # Empty stats
    status, body = _call(service, "GET", "/api/stats")
    assert status == 200
    assert json.loads(body)["total_attempts"] == 0

    # Evaluate Pattern - Sliding Window as Incorrect -> automatically persisted
    status, body = _call(
        service,
        "POST",
        "/api/quiz/evaluate",
        {
            "chunk_hash": "h_window",
            "question": "What is complexity?",
            "user_answer": "no idea",
        },
    )
    assert status == 200
    assert json.loads(body)["verdict"] == "Incorrect"
    assert settings.history_path.exists()

    # Stats reflect recorded attempt
    status, body = _call(service, "GET", "/api/stats")
    assert status == 200
    stats = json.loads(body)
    assert stats["total_attempts"] == 1
    assert stats["needs_review_total"] == 1

    # mode="review" prioritizes Incorrect chunk (h_window)
    status, body = _call(
        service,
        "POST",
        "/api/quiz/question",
        {"mode": "review"},
    )
    assert status == 200
    assert json.loads(body)["chunk_hash"] == "h_window"


def test_web_vault_upload_and_split_pane_ui(tmp_path: Path) -> None:
    settings = _build_test_settings(tmp_path)
    service = WebService(settings)

    status, html = _call(service, "GET", "/")
    assert status == 200
    for marker in (
        "Index Content",
        "Clear Memory",
        "DSA Study Assistant",
        "/api/vault/upload",
        "Sources (",
        "New chat",
        "localStorage",
        "#141413",
        "#d97757",
        "980px",
        "prep_buddy_theme",
        "data-theme",
        "theme-toggle",
    ):
        assert marker in html

    # Valid upload into docs/Patterns/
    status, body = _call(
        service,
        "POST",
        "/api/vault/upload",
        {
            "filename": "Pattern - Binary Search.md",
            "folder": "Patterns",
            "content": "# Binary Search\n\n## Complexity\nO(log N) time.\n",
        },
    )
    assert status == 200
    res = json.loads(body)
    assert res["status"] == "ok"
    assert res["rel_path"] == "Patterns/Pattern - Binary Search.md"
    assert (settings.docs_dir / "Patterns" / "Pattern - Binary Search.md").exists()

    # Reject non-markdown and path traversal
    status, _ = _call(
        service,
        "POST",
        "/api/vault/upload",
        {"filename": "notes.txt", "content": "hello"},
    )
    assert status == 400

    status, _ = _call(
        service,
        "POST",
        "/api/vault/upload",
        {"filename": "../escape.md", "content": "evil"},
    )
    assert status == 400


def test_web_katex_math_and_vault_search_ui(tmp_path: Path) -> None:
    settings = _build_test_settings(tmp_path)
    service = WebService(settings)

    status, html = _call(service, "GET", "/")
    assert status == 200
    for marker in (
        "katex.min.css",
        "katex.min.js",
        "renderMathSafe",
        "window.katex",
        "math-fallback",
        'id="vault-search"',
        'id="vault-match-count"',
        'id="vault-search-clear"',
        "renderVaultTree",
        "vault-hl",
        "Escape",
    ):
        assert marker in html

    # Inline code masking must happen before math delimiter extraction inside renderMarkdown
    render_md_start = html.index("function renderMarkdown(")
    render_md_body = html[render_md_start : render_md_start + 1500]
    assert "`([^`]+)`" in render_md_body or "`([^`\\n]+)`" in render_md_body
    code_mask_pos = render_md_body.index("CODE_")
    math_mask_pos = render_md_body.index("MATH_")
    assert code_mask_pos < math_mask_pos
    assert "md-h${level}" in html
    assert "raw_markdown" in html
    assert "src.matchAll(tokenRe)" in html

    # Full markdown note on disk preserves empty parent headings like ## Brute Force and ## Optimal
    note_rel = "01. Intermediate Module/04. Strings/Length of the Longest Palindromic Substring.md"
    note_path = settings.docs_dir / note_rel
    note_path.parent.mkdir(parents=True, exist_ok=True)
    note_path.write_text(
        "---\ntopic: Strings\n---\n\n# Length of the Longest Palindromic Substring\n\n"
        "## Brute Force\n### Intuition\nCheck every substring.\n\n"
        "## Optimal\n### Intuition\nExpand around center.\n",
        encoding="utf-8",
    )
    from prep_buddy.chunker import DocChunk
    from prep_buddy.embeddings import Embedder
    from prep_buddy.search import IndexStore

    store = IndexStore.load(settings.index_path)
    extra_chunk = DocChunk(
        doc_file="Length of the Longest Palindromic Substring.md",
        rel_path=note_rel,
        heading="### Intuition",
        text="Check every substring.",
        content_hash="h_lps_brute",
    )
    store.chunks.append(extra_chunk)
    store.vectors.append(Embedder(settings).embed_texts([extra_chunk.text])[0])
    store.save(settings.index_path)

    status, body = _call(service, "GET", f"/api/vault/file?rel_path={note_rel}")
    assert status == 200
    note_data = json.loads(body)
    assert "## Brute Force" in note_data["raw_markdown"]
    assert "## Optimal" in note_data["raw_markdown"]
    assert "topic: Strings" not in note_data["raw_markdown"]


def test_web_ask_about_note_action(tmp_path: Path) -> None:
    settings = _build_test_settings(tmp_path)
    service = WebService(settings)

    status, html = _call(service, "GET", "/")
    assert status == 200
    for marker in (
        "Ask about this note",
        'id="ask-about-note-btn"',
        "askAboutVaultNote",
        "vault-reader-bar",
        'id="chat-scope-bar"',
        'id="chat-scope-clear"',
        "Scoped to:",
        "Summarize intuition",
        "Walk through dry run",
        "Quiz me on edge cases",
        'switchTab("ask")',
    ):
        assert marker in html

    fn_start = html.index("function askAboutVaultNote(")
    fn_end = html.index("function renderVaultTree(")
    fn_body = html[fn_start:fn_end]
    assert "newThreadObj(" in fn_body
    assert "threads.unshift(" in fn_body
    assert "renderActiveThread()" in fn_body
    assert 'switchTab("ask")' in fn_body
    assert "ask-question" in fn_body
    assert ".focus()" in fn_body
    assert "/api/chat" not in fn_body

    load_start = html.index("function loadThreads(")
    load_end = html.index("function saveThreads(")
    load_body = html[load_start:load_end]
    assert "const fresh = newThreadObj()" in load_body
    assert "activeThreadId = fresh.id" in load_body

    # Backend source_file scoping on /api/ask and /api/chat restricts citations to that exact file
    status, body = _call(
        service,
        "POST",
        "/api/ask",
        {
            "question": "Explain window and StringBuilder",
            "source_file": "Patterns/Pattern - Sliding Window.md",
        },
    )
    assert status == 200
    ask_res = json.loads(body)
    assert ask_res["status"] == "answered"
    assert all(c["doc_file"] == "Pattern - Sliding Window.md" for c in ask_res["citations"])

    status, body = _call(
        service,
        "POST",
        "/api/chat",
        {
            "message": "Summarize the core intuition and mental model.",
            "history": [],
            "source_file": "01. Intermediate Module/04. Strings/Concept - Strings & Immutability.md",
        },
    )
    assert status == 200
    chat_res = json.loads(body)
    assert chat_res["status"] == "answered"
    assert all(
        c["doc_file"] == "Concept - Strings & Immutability.md" for c in chat_res["citations"]
    )

    # Interactive quiz chip instruction asks questions without dumping raw answers
    assert "WITHOUT revealing the answers yet" in html
    status, body = _call(
        service,
        "POST",
        "/api/chat",
        {
            "message": (
                "Quiz me on the edge cases and constraints of this problem. "
                "Ask me 2-3 short, specific questions based strictly on the notes "
                "WITHOUT revealing the answers yet, and wait for my response to grade me."
            ),
            "history": [],
            "source_file": "01. Intermediate Module/04. Strings/Concept - Strings & Immutability.md",
        },
    )
    assert status == 200
    quiz_res = json.loads(body)
    assert quiz_res["status"] == "answered"
    assert "?" in quiz_res["answer"]
    assert "WITHOUT revealing" not in quiz_res["answer"]


def test_web_vault_section_jump_pills(tmp_path: Path) -> None:
    settings = _build_test_settings(tmp_path)
    service = WebService(settings)

    status, html = _call(service, "GET", "/")
    assert status == 200
    for marker in (
        'id="vault-jump-pills"',
        "vault-jump-pills",
        "jump-pill",
        "buildVaultJumpPills",
        "detail.scrollTo",
        "scroll-margin-top",
    ):
        assert marker in html

    fn_start = html.index("function buildVaultJumpPills(")
    fn_end = html.index("function renderVaultTree(")
    fn_body = html[fn_start:fn_end]
    assert 'querySelectorAll("h2")' in fn_body
    assert "brute force|better|optimal" in fn_body
    assert ".slice(0, 5)" in fn_body
    assert "headings.length < 2" in fn_body
    assert "detail.scrollTo" in fn_body
    assert "scrollIntoView" not in fn_body
    assert "resetVaultOuterScroll()" in fn_body
    assert '.classList.add("active")' in fn_body
    assert "overflow-y: auto" in html
    assert "min-height: 0" in html
    assert "document.documentElement" in html
    assert "vaultListEl.scrollHeight - vaultListEl.clientHeight" in html


def test_web_claude_chat_ux(tmp_path: Path) -> None:
    settings = _build_test_settings(tmp_path)
    service = WebService(settings)

    status, html = _call(service, "GET", "/")
    assert status == 200
    for marker in (
        "getTimeGreeting",
        'id="chat-greeting"',
        "is-empty",
        '<textarea id="ask-question"',
        "autoResizeComposer",
        "composer-card",
        "composer-toolbar",
        'id="slash-menu"',
        "/quiz",
        "/dryrun",
        "/intuition",
        "/scope",
        'id="scope-picker-btn"',
        'id="scope-picker"',
        'id="chat-search"',
        "Pinned",
        "chat-menu-btn",
        "msg-actions",
        "Regenerate",
        'id="chat-menu-portal"',
        "z-index: 999",
        'id="chat-header"',
        'id="chat-header-title"',
        "chats-section",
    ):
        assert marker in html

    sidebar_start = html.index('<aside class="sidebar">')
    sidebar_end = html.index("</aside>")
    sidebar_html = html[sidebar_start:sidebar_end]
    assert (
        sidebar_html.index("Knowledge Base")
        < sidebar_html.index("Workspace")
        < sidebar_html.index('id="new-chat-btn"')
        < sidebar_html.index('id="chats-list"')
        < sidebar_html.index("Module Filter")
    )
    assert 'data-tab="ask"' not in sidebar_html

