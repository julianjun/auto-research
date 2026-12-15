"""The cell-imaging pack exporter publishes aggregate charts and tables without a manual allow-list and
keeps per-case images and per-sample tables on the server."""
import sys
import tempfile
import unittest
from pathlib import Path

PACK = Path(__file__).resolve().parents[1] / "packs/hematology-cell-fm/project"


class PackExportPolicyTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        sys.path.insert(0, str(PACK))
        from portable import snapshot
        cls.snapshot = snapshot

    @classmethod
    def tearDownClass(cls):
        sys.path.remove(str(PACK))

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp()).resolve()

    def write(self, name, text="", size=0):
        path = self.tmp / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.encode() if text else b"\0" * size)
        return path

    def test_aggregates_go_out_and_case_level_files_stay(self):
        ok = self.snapshot.aggregate
        self.assertIsNone(ok(self.write("gaps-DINOv2.png", size=1000)))
        self.assertIsNone(ok(self.write("scores.csv", "model,dataset,auroc\nA,B,0.8\n")))
        self.assertIn("病例图", ok(self.write("badcase-montage.png", size=1000)))
        self.assertIn("逐样本", ok(self.write("preds.csv", "image_path,label,score\nx.png,1,0.3\n")))
        self.assertIn("逐样本", ok(self.write("per_slide.tsv", "Slide_ID\tscore\nS1\t0.3\n")))
        self.assertIn("5000 行", ok(self.write("long.csv", "a,b\n" + "1,2\n" * 5001)))
        self.assertIn("MB", ok(self.write("big.png", size=6 << 20)))
        self.assertIn("不是汇总", ok(self.write("cell.jpg", size=10)))

    def test_plans_bring_the_notes_they_cite(self):
        self.write("scratch/plan/notes.md", "# 记录\n")
        self.write("scratch/plan/huge.json", size=300 << 10)
        body = "见 scratch/plan/notes.md 和 `scratch/plan/huge.json`，以及 scratch/../secret.md、scratch/missing.md"
        self.assertEqual(self.snapshot.mentioned(self.tmp, body), ["plan/notes.md"])

    def test_retained_questions_survive_without_plans_or_result_links(self):
        s = self.snapshot
        task = {"id": "T001", "title": "研究问题", "status": "review", "_withdrawn": True,
                "dispatch": {"is_dispatch": True, "prompt": "最初的委托", "selected": ["旧操作"]}}
        branch = {"key": "size", "question": "大小有影响吗？", "scope": "now",
                  "contrast": "旧对照", "runs": [{"title": "旧操作"}]}
        s.write_json(self.tmp / "research/requests.json", {
            "T001": {"outline": {"goal": "识别变化", "branches": [branch]}, "links": {"EXP-001": ["size"]}}
        })
        out = self.tmp / "snapshot"
        s.write_records(self.tmp, out, [task])
        requests = s.read_json(out / "research/requests.json")
        self.assertEqual(set(requests["T001"]), {"outline"})
        spec = s.outline._check(requests["T001"]["outline"])
        self.assertEqual(spec["goal"], "识别变化")
        self.assertEqual(spec["branches"][0]["question"], branch["question"])
        self.assertEqual(spec["branches"][0]["scope"], "open")
        self.assertNotIn("runs", spec["branches"][0])
        self.assertNotIn("旧对照", str(requests))
        self.assertNotIn("旧操作", (out / "research/tasks/T001.md").read_text())


if __name__ == "__main__":
    unittest.main()
