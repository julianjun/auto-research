"""Dashboard: JSON views, read-only guarantees, file whitelist, static page."""
import json
import threading
import urllib.error
import urllib.request

from tests._util import ProjectCase

from rh import ledger, records
from rh.dashboard import server
from rh.util import write_json

OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))


class DashboardTest(ProjectCase):
    def setUp(self):
        super().setUp()
        e1 = ledger.new(self.project, "基线", "repro", "复现官方基线的结果")
        ledger.set_metrics(self.project, e1["id"], sets={"dice": 0.8, "hd95": 8.0}, slices=["small:dice=0.4"])
        e2 = ledger.new(self.project, "探针", "probe", "验证分辨率假设是否成立", compare_to=e1["id"])
        ledger.set_metrics(self.project, e2["id"], sets={"dice": 0.82, "hd95": 7.0})
        meta = ledger.load_meta(self.project, e2["id"])
        meta.update({"status": "running", "pid": 999999999})  # a process that does not exist
        ledger.save_meta(self.project, meta)
        records.create(self.project, "decision", "是否换主线", {"blocking": True, "question": "接受显存翻倍吗？"})
        records.create(self.project, "task", "写解码头", {"owner": "codex_coder", "write_scope": ["src/"]})
        h = self.project / ".research" / "handoffs" / "20261210-000000-codex_coder-abcd"
        h.mkdir(parents=True)
        write_json(h / "meta.json", {"tier": "codex_coder", "status": "scope_violation",
                                      "scope_violations": ["configs/base.yaml"]})
        (h / "response.md").write_text("done", encoding="utf-8")
        (self.project / "secret.txt").write_text("top secret", encoding="utf-8")
        self.httpd = server.serve(self.project, "127.0.0.1", 0)
        self.port = self.httpd.server_address[1]
        threading.Thread(target=self.httpd.serve_forever, daemon=True).start()

    def tearDown(self):
        self.httpd.shutdown()
        self.httpd.server_close()
        super().tearDown()

    def get(self, path, method="GET"):
        req = urllib.request.Request("http://127.0.0.1:%d%s" % (self.port, path), method=method)
        try:
            with OPENER.open(req, timeout=10) as r:
                return r.status, r.read(), r.headers.get("Content-Type")
        except urllib.error.HTTPError as e:
            return e.code, e.read(), e.headers.get("Content-Type")

    def test_static_and_health(self):
        code, body, ctype = self.get("/")
        self.assertEqual(code, 200)
        self.assertIn("text/html", ctype)
        self.assertIn(b"/api/summary", body)
        self.assertEqual(json.loads(self.get("/api/health")[1])["ok"], True)

    def test_summary_pins_human_attention_without_writing(self):
        before = ledger.load_meta(self.project, "EXP-002")
        code, body, _ = self.get("/api/summary")
        self.assertEqual(code, 200)
        s = json.loads(body)
        kinds = [a["kind"] for a in s["attention"]]
        self.assertEqual(kinds[0] in ("decision", "violation"), True)
        for k in ("decision", "approval", "violation", "lost"):
            self.assertIn(k, kinds)
        self.assertEqual(len(s["stages"]), 7)
        self.assertEqual(ledger.load_meta(self.project, "EXP-002")["status"], before["status"])  # still "running"

    def test_experiment_matrix_and_detail(self):
        d = json.loads(self.get("/api/experiments")[1])
        self.assertEqual(d["metrics"], ["dice", "hd95"])
        self.assertEqual(d["directions"], {"dice": "higher", "hd95": "lower"})
        self.assertEqual(d["slices"], ["small"])
        row = next(r for r in d["rows"] if r["id"] == "EXP-002")
        self.assertEqual(row["compare_to"], "EXP-001")
        self.assertEqual(row["pid_state"], "probably-lost")
        det = json.loads(self.get("/api/experiments/EXP-001")[1])
        self.assertEqual(det["meta"]["metrics"]["slices"]["small"]["dice"], 0.4)
        self.assertEqual(self.get("/api/experiments/EXP-999")[0], 404)

    def test_research_trail_handoffs(self):
        r = json.loads(self.get("/api/research")[1])
        self.assertEqual(r["decision"][0]["id"], "D001")
        self.assertIn("lit_coverage", r)
        t = json.loads(self.get("/api/trail/D001")[1])
        self.assertEqual(t["root"], "D001")
        ho = json.loads(self.get("/api/handoffs")[1])
        self.assertEqual(ho[0]["scope_violations"], ["configs/base.yaml"])

    def test_file_whitelist_and_traversal(self):
        code, body, ctype = self.get("/api/file?path=.research/handoffs/20261210-000000-codex_coder-abcd/response.md")
        self.assertEqual((code, body), (200, b"done"))
        self.assertIn("text/plain", ctype)
        for bad in ("secret.txt", "research/../secret.txt", "/etc/passwd", "experiments/../../etc/passwd",
                    ".research/approvals.jsonl", ""):
            self.assertEqual(self.get("/api/file?path=" + urllib.request.quote(bad))[0], 403, bad)

    def test_read_only_methods(self):
        for m in ("POST", "PUT", "DELETE"):
            self.assertEqual(self.get("/api/summary", m)[0], 405)

    def test_check_mode(self):
        self.assertEqual(server.main(["--project", str(self.project), "--port", "0", "--check"]), 0)
