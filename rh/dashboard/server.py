"""Read-only research dashboard: stdlib http.server + one static HTML file.

Serves JSON views of experiments/, research/ and .research/handoffs/ only. It never writes to
the project (status is computed with refresh=False), binds to 127.0.0.1 by default, and refuses
every method except GET/HEAD. On a remote server use:  ssh -L 8765:127.0.0.1:8765 <server>
"""
from __future__ import annotations

import argparse
import json
import mimetypes
import os
import re
import sys
import urllib.parse
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from .. import __version__, ledger, records, status
from ..util import RHError, find_project, read_doc, read_json

STATIC = Path(__file__).resolve().parent / "static"
READABLE_ROOTS = ("experiments", "research", ".research/handoffs")
MAX_FILE = 2 * 1024 * 1024
LOWER_BETTER = re.compile(r"loss|err|error|hd95|hd\b|assd|asd|ece|fpr|fnr|time|latency|mae|mse|rmse|nll|perplexity|fid\b|lpips|wer|cer|brier", re.I)


def _tail(path: Path, n: int = 200, cap: int = 256 * 1024) -> str:
    if not path.is_file():
        return ""
    size = path.stat().st_size
    with open(path, "rb") as fh:
        if size > cap:
            fh.seek(size - cap)
        data = fh.read().decode("utf-8", errors="replace")
    return "\n".join(data.splitlines()[-n:])


def _pid_state(meta: Dict[str, Any], project: Path) -> Optional[str]:
    """Read-only view of a 'running' experiment whose process is gone (no refresh/write here)."""
    if meta.get("status") == "running" and not ledger._pid_alive(meta.get("pid")):
        d = meta.get("_dir")
        return "finished-unrefreshed" if d and (Path(project) / d / "exit_code").is_file() else "probably-lost"
    return None


def metric_direction(name: str, overrides: Dict[str, str]) -> str:
    if name in overrides:
        return overrides[name]
    return "lower" if LOWER_BETTER.search(name) else "higher"


class Views:
    def __init__(self, project: Path):
        self.project = Path(project).resolve()

    # -- helpers -----------------------------------------------------------
    def _project_meta(self) -> Dict[str, Any]:
        pm = self.project / "research" / "project.md"
        try:
            return read_doc(pm)[0] if pm.is_file() else {}
        except Exception:
            return {}

    def _exps(self) -> List[Dict[str, Any]]:
        out = []
        for m in ledger.list_exps(self.project):
            m["pid_state"] = _pid_state(m, self.project)
            out.append(m)
        return out

    # -- endpoints ---------------------------------------------------------
    def summary(self) -> Dict[str, Any]:
        st = status.compute(self.project, refresh=False)
        exps = self._exps()
        handoffs = self.handoffs(limit=200)
        attention: List[Dict[str, Any]] = []
        for d in st["open_decisions"]:
            attention.append({"kind": "decision", "level": "critical" if d.get("blocking") else "warning", "id": d["id"],
                              "title": d.get("question") or d.get("title"), "action": "rh decide show %s" % d["id"]})
        for t in st["tasks"]:
            if t.get("status") == "todo" and t.get("owner", "").startswith(("codex", "agy")) and t.get("write_scope"):
                attention.append({"kind": "approval", "level": "warning", "id": t["id"], "title": t.get("title"),
                                  "action": "rh task show %s  →  rh task approve %s" % (t["id"], t["id"])})
            if t.get("status") == "review":
                attention.append({"kind": "review", "level": "warning", "id": t["id"], "title": t.get("title"),
                                  "action": "检查改动后 rh task set %s --status done" % t["id"]})
        for h in handoffs:
            if h.get("scope_violations"):
                attention.append({"kind": "violation", "level": "critical", "id": h["id"],
                                  "title": "%s 越界改动：%s" % (h.get("tier"), ", ".join(h["scope_violations"][:5])),
                                  "action": "git diff 检查；必要时 git checkout -- <文件>"})
        for e in exps:
            if e.get("pid_state") == "probably-lost":
                attention.append({"kind": "lost", "level": "serious", "id": e["id"], "title": e.get("title"),
                                  "action": "rh exp refresh %s" % e["id"]})
        for d in st["review_debt"]:
            attention.append({"kind": "debt", "level": "serious", "id": d["id"],
                              "title": "%s（结束 %sh 未复盘）" % (d.get("title"), d["age_hours"]),
                              "action": "rh exp close %s --verdict … --conclusion …" % d["id"]})
        order = {"critical": 0, "serious": 1, "warning": 2}
        attention.sort(key=lambda a: order.get(a["level"], 3))
        by_status: Dict[str, int] = {}
        for e in exps:
            by_status[e.get("status", "?")] = by_status.get(e.get("status", "?"), 0) + 1
        pm = self._project_meta()
        return {"version": __version__, "project": str(self.project), "title": st["title"],
                "meta": {k: pm.get(k) for k in ("task", "domain", "target_venues", "research_questions", "metrics", "datasets")},
                "stages": st["stages"], "next": st["next"], "attention": attention, "baselines": st["baselines"],
                "counts": dict(st["counts"], **{"exp_" + k: v for k, v in by_status.items()}),
                "running": [{"id": e["id"], "title": e.get("title"), "started": e.get("started"),
                             "pid_state": e.get("pid_state")} for e in exps if e.get("status") == "running"]}

    def experiments(self) -> Dict[str, Any]:
        exps = self._exps()
        overrides = {str(k): str(v) for k, v in (self._project_meta().get("metric_directions") or {}).items()}
        metrics, slices = [], []
        rows = []
        for e in exps:
            m = e.get("metrics") or {}
            for k in (m.get("overall") or {}):
                if k not in metrics:
                    metrics.append(k)
            for s in (m.get("slices") or {}):
                if s not in slices:
                    slices.append(s)
            concl = e.get("conclusion") if isinstance(e.get("conclusion"), dict) else {}
            row = {k: e.get(k) for k in ("id", "title", "kind", "status", "hypothesis", "baseline", "compare_to",
                                         "created", "started", "ended", "owner", "tags", "pid_state", "purpose",
                                         "legacy_path")}
            row.update({"metrics": m, "verdict": concl.get("verdict"), "conclusion_text": concl.get("text")})
            rows.append(row)
        return {"metrics": metrics, "slices": slices,
                "directions": {k: metric_direction(k, overrides) for k in metrics}, "rows": rows}

    def experiment(self, exp_id: str) -> Dict[str, Any]:
        meta = ledger.load_meta(self.project, exp_id)
        d = self.project / meta["_dir"]
        files = []
        for p in sorted(d.rglob("*")):
            if p.is_file() and len(files) < 300:
                files.append({"path": str(p.relative_to(self.project)), "size": p.stat().st_size})
        summary = (d / "summary.md").read_text(encoding="utf-8", errors="replace") if (d / "summary.md").is_file() else ""
        meta["pid_state"] = _pid_state(meta, self.project)
        return {"meta": meta, "log_tail": _tail(d / "run.log"), "summary_md": summary, "files": files}

    def research(self) -> Dict[str, Any]:
        out: Dict[str, Any] = {}
        for kind in ("obs", "hyp", "idea", "decision", "task"):
            rows = []
            for r in records.list_records(self.project, kind):
                rows.append({k: v for k, v in r.items() if not str(k).startswith("_") or k == "_path"})
            out[kind] = rows
        lit = []
        try:
            from ..lit import search as SR

            for l in SR.list_logs(self.project):
                lit.append({k: l.get(k) for k in ("id", "title", "route", "abstraction", "n_results", "picked",
                                                   "screened", "created", "_dir")})
            cov = SR.coverage(self.project).as_dict()
        except Exception as exc:  # literature is optional for the dashboard
            cov = {"passed": False, "items": [{"level": "WARN", "msg": str(exc)}]}
        out["lit"] = lit
        out["lit_coverage"] = cov
        out["cards"] = read_json(self.project / "research" / "lit" / "cards.json", []) or []
        return out

    def trail(self, rid: str) -> Dict[str, Any]:
        return status.trail(self.project, rid)

    def handoffs(self, limit: int = 100) -> List[Dict[str, Any]]:
        d = self.project / ".research" / "handoffs"
        out = []
        if d.is_dir():
            for h in sorted(d.iterdir(), reverse=True)[:limit]:
                meta = read_json(h / "meta.json", {}) or {}
                out.append({k: meta.get(k) for k in ("tier", "persona", "model", "effort", "access", "purpose", "task",
                                                     "caller", "status", "started", "duration_sec", "error",
                                                     "scope_violations", "changed_files", "thread_id")})
                out[-1]["id"] = h.name
        return out

    def file(self, relpath: str) -> Tuple[bytes, str]:
        if not relpath or "\x00" in relpath:
            raise PermissionError("bad path")
        target = (self.project / relpath).resolve()
        allowed = False
        for root in READABLE_ROOTS:
            base = (self.project / root).resolve()
            try:
                target.relative_to(base)
                allowed = True
                break
            except ValueError:
                continue
        if not allowed or not target.is_file():
            raise PermissionError("not readable: %s" % relpath)
        if target.stat().st_size > MAX_FILE:
            raise PermissionError("file too large (> %d MB)" % (MAX_FILE // 1024 // 1024))
        ctype = mimetypes.guess_type(str(target))[0] or "text/plain"
        if ctype.startswith("text/") or ctype in ("application/json", "application/x-yaml") or target.suffix in (
                ".md", ".log", ".yaml", ".yml", ".jsonl", ".txt", ".py", ".sh", ".mmd", ".csv", ".toml", ".cfg"):
            ctype = "text/plain; charset=utf-8"
        elif not ctype.startswith("image/"):
            ctype = "application/octet-stream"
        return target.read_bytes(), ctype


def make_handler(views: Views):
    class Handler(BaseHTTPRequestHandler):
        server_version = "rh-dashboard/%s" % __version__

        def log_message(self, fmt: str, *args: Any) -> None:  # keep the terminal quiet
            if os.environ.get("RH_DASH_VERBOSE"):
                sys.stderr.write("[dash] " + fmt % args + "\n")

        def _send(self, code: int, body: bytes, ctype: str) -> None:
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Content-Security-Policy", "default-src 'self'; img-src 'self' data:; style-src 'self' 'unsafe-inline'; script-src 'self' 'unsafe-inline'")
            self.end_headers()
            if self.command != "HEAD":
                self.wfile.write(body)

        def _json(self, data: Any, code: int = 200) -> None:
            self._send(code, json.dumps(data, ensure_ascii=False, default=str).encode("utf-8"), "application/json; charset=utf-8")

        def do_HEAD(self) -> None:
            self.do_GET()

        def do_GET(self) -> None:
            u = urllib.parse.urlparse(self.path)
            path = urllib.parse.unquote(u.path)
            q = urllib.parse.parse_qs(u.query)
            try:
                if path in ("/", "/index.html"):
                    self._send(200, (STATIC / "index.html").read_bytes(), "text/html; charset=utf-8")
                elif path == "/api/summary":
                    self._json(views.summary())
                elif path == "/api/experiments":
                    self._json(views.experiments())
                elif path.startswith("/api/experiments/"):
                    self._json(views.experiment(path.rsplit("/", 1)[-1]))
                elif path == "/api/research":
                    self._json(views.research())
                elif path.startswith("/api/trail/"):
                    self._json(views.trail(path.rsplit("/", 1)[-1]))
                elif path == "/api/handoffs":
                    self._json(views.handoffs())
                elif path == "/api/file":
                    body, ctype = views.file((q.get("path") or [""])[0])
                    self._send(200, body, ctype)
                elif path == "/api/health":
                    self._json({"ok": True, "version": __version__})
                else:
                    self._json({"error": "not found"}, 404)
            except PermissionError as exc:
                self._json({"error": str(exc)}, 403)
            except RHError as exc:
                self._json({"error": str(exc)}, 404)
            except Exception as exc:  # never crash the server on one bad record
                self._json({"error": "%s: %s" % (type(exc).__name__, exc)}, 500)

        def _refuse(self) -> None:
            self._json({"error": "dashboard is read-only"}, HTTPStatus.METHOD_NOT_ALLOWED)

        do_POST = do_PUT = do_DELETE = do_PATCH = _refuse

    return Handler


def serve(project: Path, host: str = "127.0.0.1", port: int = 8765) -> ThreadingHTTPServer:
    httpd = ThreadingHTTPServer((host, port), make_handler(Views(project)))
    httpd.daemon_threads = True
    return httpd


def main(argv: Optional[List[str]] = None) -> int:
    p = argparse.ArgumentParser(prog="rh dash", description="只读研究看板（stdlib，无需 Node/Docker/数据库）")
    p.add_argument("--project")
    p.add_argument("--host", default="127.0.0.1", help="默认只监听本机；远程服务器请用 ssh -L 端口转发")
    p.add_argument("--port", type=int, default=int(os.environ.get("RH_DASH_PORT", "8765")))
    p.add_argument("--check", action="store_true", help="启动、自检一次 API 后退出（doctor 用）")
    args = p.parse_args(argv)
    try:
        project = find_project(Path(args.project) if args.project else None)
    except RHError as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 2
    try:
        httpd = serve(project, args.host, args.port)
    except OSError as exc:
        print("error: cannot bind %s:%d (%s)；换一个端口：rh dash --port 8766" % (args.host, args.port, exc), file=sys.stderr)
        return 3
    if args.check:
        import threading
        import urllib.request

        t = threading.Thread(target=httpd.serve_forever, daemon=True)
        t.start()
        try:
            port = httpd.server_address[1]
            with urllib.request.build_opener(urllib.request.ProxyHandler({})).open(
                    "http://127.0.0.1:%d/api/summary" % port, timeout=10) as r:
                ok = r.status == 200 and "stages" in json.loads(r.read().decode("utf-8"))
        except Exception as exc:
            print("dashboard self-test failed: %s" % exc, file=sys.stderr)
            ok = False
        httpd.shutdown()
        httpd.server_close()
        print("dashboard self-test: %s (port %d)" % ("ok" if ok else "FAILED", port))
        return 0 if ok else 1
    print("看板：http://%s:%d  （只读；Ctrl-C 退出）" % (args.host, httpd.server_address[1]))
    if args.host in ("127.0.0.1", "localhost"):
        print("远程服务器上运行时，在本机执行：ssh -L %d:127.0.0.1:%d <服务器>  然后浏览器打开上面的地址" % (args.port, args.port))
    else:
        print("⚠️ 已监听 %s：看板无鉴权，请只在可信网络中使用" % args.host)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        httpd.server_close()
    return 0
