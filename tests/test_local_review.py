"""Regression checks for the 0.3 handover, using disposable projects only."""
import json
from concurrent.futures import ThreadPoolExecutor
from tests._util import ProjectCase
from rh import collection, constraints, findings, gates, ledger, playbook, records, status, webresearch
from rh.lit import library, venues
from rh.util import RHError, read_doc, write_doc, write_json


class ActiveEvidence(ProjectCase):
    def test_only_inactive_sources_leave_the_working_set(self):
        e = ledger.new(self.project, "试验", "diagnosis", "检查轻量切片差异")["id"]
        oid = records.create(self.project, "obs", "只来自此记录", {"source_exps": [e], "systematic": True})[0]
        fid = findings.new_finding(self.project, "跨组的分数分布有差异", {"exps": [e]})
        keep = findings.new_finding(self.project, "独立文献中的可检验现象", {"origin": "lit"})
        collection.change_experiments(self.project, [e], "archive")
        self.assertEqual([r["id"] for r in findings.board(self.project)["findings"]], [keep])
        self.assertFalse(records.list_records(self.project, "obs"))
        self.assertEqual(records.load(self.project, oid)[0]["id"], oid)
        collection.change_experiments(self.project, [e], "restore", source="bin")
        self.assertIn(fid, [r["id"] for r in findings.board(self.project)["findings"]])
        self.assertTrue(records.list_records(self.project, "obs"))


class Guardrails(ProjectCase):
    def test_invalid_constraints_survive(self):
        path = constraints.path(self.project)
        for raw in ["[", "null", "[0]", '[{"id":"A8"}]', '[{"id":"C1"},{"id":"C1"}]']:
            path.write_text(raw)
            with self.assertRaises(RHError):
                constraints.add(self.project, "不要覆盖原有记录")
            self.assertEqual(path.read_text(), raw)

    def test_import_does_not_reactivate_or_publish(self):
        write_doc(self.project/"research/project.md", {"compute": "两张共享显卡，路径 /local/cache"}, "")
        c = constraints.import_project_fields(self.project)[0]
        self.assertFalse(c["public"])
        constraints.retire(self.project, c["id"], "预算变更", via="dashboard")
        constraints.import_project_fields(self.project)
        self.assertEqual(constraints.active(self.project), [])

    def test_invalid_types_fail_before_writing(self):
        for txt in [12345, ["invalid"], {"a":1}]:
            with self.assertRaises(RHError):
                constraints.add(self.project, txt)
        with self.assertRaises(RHError):
            constraints.add(self.project,"请勿向外发材料",public="false")

    def test_posthoc_text_cannot_replace_expectation(self):
        for expected in ["原来登记的实际预期", None]:
            e = ledger.new(self.project, "对照", "diagnosis", "比较不同组之间的读取误差", expectation=expected)
            f = findings.new_finding(self.project, "观察不同来源的分布", {"exps":[e["id"]], "expected":"改口了"})
            got = records.load(self.project,f)[0]["expected"]
            self.assertIn(expected or "事后补写", got)

    def test_protected_fields_normalize(self):
        pid = records.create(self.project, "pain", "候选")[0]
        for field in (" Verdict ", "TOdo", "next step", " 建议 ", "下一步"):
            with self.assertRaises(RHError):
                records.update(self.project, pid, add={field:["bogus"]})
            with self.assertRaises(RHError):
                records.create(self.project, "pain", "候选", {field:"bogus"})

    def test_evidence_is_real_and_distinct(self):
        fake = {"fix": "处理一", "result":"不显著", "exp":"EXP-900"}
        self.assertNotEqual(findings.criteria(self.project, {"naive_fixes":[fake,fake]})[2]["state"], "ok")
        pid = records.create(self.project, "pain", "候选")[0]
        with self.assertRaises(RHError):
            findings.curate(self.project,pid,"judge","standing",via="dashboard")

    def test_concurrent_evidence(self):
        pid = records.create(self.project, "pain", "候选")[0]
        with ThreadPoolExecutor(5) as pool:
            list(pool.map(lambda i: findings.add_item(self.project, pid, "prior_work", {"ref":str(i),"gap":"未测"}),range(12)))
        self.assertEqual(len(records.load(self.project,pid)[0]["prior_work"]),12)

    def test_dismissed_cannot_be_promoted(self):
        f = findings.new_finding(self.project, "来自实验的分布差异", {})
        findings.curate(self.project, f, "dismiss", via="dashboard")
        with self.assertRaises(RHError):
            findings.curate(self.project, f, "promote", via="dashboard")

class ResearchIntake(ProjectCase):
    def test_hidden_titles_also_removed_from_exclusions_and_instructions(self):
        title = "The Hidden Benchmark of Robustness"
        p = library.root(self.project)
        p.mkdir(exist_ok=True, parents=True)
        write_json(p/"rejected.json", [{"title":title}])
        packet = webresearch.build(self.project, "baselines", "对照", known_items=[title])
        for md in webresearch.find_packet(self.project,packet["id"]).glob("*.md"):
            self.assertNotIn(title,md.read_text())
        with self.assertRaises(RHError):
            webresearch.build(self.project,"baselines","对照",known_items=[title],extra=title.lower())
        constraints.add(self.project, "本领域的专有条件", "topic")
        cross = webresearch.build(self.project,"crossdomain","比较近邻一致性")
        self.assertNotIn("本领域的专有条件", (self.project/cross["full"]).read_text())

    def test_ambiguous_triage_is_not_an_instruction(self):
        rows = [dict(title=title,venue="A",year=2025,verify="verified") for title in ["New paper one", "New paper two"]]
        keys = list(library.route(self.project, rows, human_review=True))
        d = dict(key=keys[0], title=rows[1]["title"], tier="reject", reason="仅作为背景且无关当前问题",role="map")
        self.assertEqual(library.ai_triage(self.project,[d])["count"],0)
        d["key"]="unknown"
        self.assertEqual(library.ai_triage(self.project,[d])["count"],0)
        with library.transaction(self.project) as store:
            store[keys[0]]["title"]=rows[1]["title"]
        d.pop("key")
        self.assertEqual(library.ai_triage(self.project,[d])["count"],0)

    def test_domain_compatibility(self):
        p = library.normalize({"title":"Example", "takeaway_med_data":"旧记录"})
        self.assertEqual(p["takeaway_domain_data"], "旧记录")
        self.assertNotIn("takeaway_med_data", p)
        self.assertEqual(library.normalize(dict(p,takeaway_domain_data="新记录",takeaway_med_data="旧记录"))["takeaway_domain_data"], "新记录")
        self.assertIn("疑点", str(library.doubts([{"untested_premise":"疑点","claims":123}])))

    def test_venue_policy(self):
        for s in ("Proc. ICML", "CVPR 2024 (Highlight)", "NeurIPS 2024 (Spotlight)"):
            self.assertTrue(venues.borrow_check(s)["ok"], s)
        for s in ("Scientific Reports","CVPR Workshop","NeurIPS Datasets and Benchmarks"):
            self.assertFalse(venues.borrow_check(s, lab="DeepMind")["ok"], s)

    def test_repeat_pack_application_preserves_history(self):
        name=next(m["name"] for m in playbook.pack_manifests() if m.get("depends_on"))
        playbook.apply_pack(self.project,name)
        state=playbook.applied(self.project)
        playbook.apply_pack(self.project,name)
        self.assertEqual(state,playbook.applied(self.project))
