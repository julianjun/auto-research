import io
import json
import os
from concurrent.futures import ThreadPoolExecutor
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

from rh import cards, webresearch
from rh.lit import cli, intake, library, venues
from rh.util import RHError, read_doc, write_json
from ._util import ProjectCase


class LiteratureLibraryTest(ProjectCase):
    def setUp(self):
        super().setUp()
        os.environ["RH_CARDS_HOME"] = str(self.tmp/"shared-cards")
        self.folder = library.root(self.project)

    def row(self, title, venue, category="med-algo", **extra):
        return dict(title=title, venue=venue, matched_venue=venue, year=2025, verify="verified",
                    paper_category=category, packet="WR-001", method_summary="segmentation model",
                    takeaway_algo="isolated mechanism", takeaway_med_data="patient cohort",
                    problem_and_setting="cross-center evaluation", key_findings="Table 3",
                    data_and_splits="patient split", evidence_loc="§3, table 3",
                    read_depth="full-text", **extra)

    def pick(self,p,tier,focus="med_data"):
        # Simulate the authenticated human channel only inside the isolated project.
        return library.decide(self.project,p["key"],tier,focus,via="dashboard")

    def test_venue_admission_and_precedence(self):
        cases=[
            ("MICCAI 2026",None,None,"tier_a"),("CVPRW 2024",None,None,"uncertain"),
            ("MICCAI",None,"https://papers.miccai.org/miccai-2026-sat/x","uncertain"),
            ("Nature Methods","10.3390/a",None,"warn_low_rep"),
            ("unknown",None,"https://www.mdpi.com/sample","warn_low_rep"),
            ("Nature","10.1038/s41598-xxx",None,"warn_low_rep"),
            ("Scientific Reports",None,None,"warn_low_rep"),("Sci. Rep.",None,None,"warn_low_rep"),
            ("PLOS Biology","10.1371/journal.pbio.1",None,"solid_venue"),
            ("PLOS Digital Health","10.1371/journal.pdig.1",None,"warn_low_rep"),
            ("Frontiers in Imaging",None,None,"warn_low_rep"),
            ("ISBI",None,None,"solid_venue"),("IEEE BIBM",None,None,"solid_venue"),
            ("Scientific Data",None,None,"solid_venue"),("Blood Advances",None,None,"solid_venue"),
            ("Blood",None,None,"tier_a"),("IEEE TMI",None,None,"tier_a"),
            ("Nature Methods",None,None,"tier_a"),("medRxiv","10.64898/test",None,"uncertain"),
            ("ICML withdrawn",None,None,"warn_low_rep"),("Image and Vision Computing",None,None,"uncertain"),
            ("MICCAI HemaRAI Workshop",None,None,"uncertain")]
        for venue,doi,url,badge in cases:
            with self.subTest(venue=venue,doi=doi):
                r=venues.evaluate_venue(venue,doi,url,project=self.project)
                self.assertEqual(r["badge"],badge)
                self.assertEqual(r["gate"]=="auto_accept",badge=="tier_a")
        write_json(self.folder/"venue_policy.json",{"whitelist":["Custom"],"blacklist":["CVPR"],
                                                    "journal_if":{"High IF Journal":12}})
        for name,badge in (("Custom","tier_a"),("High IF Journal","tier_a"),("CVPR","warn_low_rep")):
            self.assertEqual(venues.evaluate_venue(name,project=self.project)["badge"],badge)
        self.assertEqual(venues.evaluate_venue("unknown",journal_if="IF>10")["badge"],"uncertain")

    def test_tiers_retriage_reject_restore_and_card_isolation(self):
        a=self.row("Core source model","CVPR",code="https://github.com/test/model")
        b=self.row("Domain cohort","Blood","med-domain")
        c=self.row("Warning-only study","Diagnostics")
        store=library.route(self.project,[a,b,c])
        pa,pb,pc=store.values()
        self.assertEqual(pa["depth_gap"],"needs_code_check")
        self.assertEqual(pb["keep_focus"],"med_data")
        self.assertNotIn("method_summary",library.hub(self.project)["library"]["partial"][0])
        self.assertEqual(len(cards.all_cards()),1)
        self.assertFalse(cards.search("Warning-only"))
        self.assertTrue(cards.search("segmentation"))
        self.assertIn("Domain cohort",(self.folder/"DOMAIN_TAKEAWAYS.md").read_text())
        self.pick(pc,"partial","algo_idea")
        scoped=library.hub(self.project)["library"]["partial"]
        pc=next(p for p in scoped if p["key"]==pc["key"])
        self.assertIn("isolated mechanism",cards.card_path(pc["card"]).read_text())
        self.assertNotIn("patient cohort",cards.card_path(pc["card"]).read_text())
        self.pick(pc,"shallow")
        small=library.hub(self.project)["library"]["shallow"][0]
        self.assertNotIn("method_summary",small)
        self.assertFalse(cards.search("Warning-only"))
        self.assertTrue(list((cards.home()/"quarantine").glob("*.md")))
        # The old packet carries a stale tier; newer human decisions take precedence.
        library.route(self.project,[dict(c,retention_tier="inbox")])
        self.assertTrue(library.hub(self.project)["library"]["shallow"])
        self.pick(pc,"reject")
        library.route(self.project,[c])
        self.assertEqual(library.hub(self.project)["rejected_count"],1)
        self.assertNotIn(c["title"],(self.folder/"READING_LIST.md").read_text())
        self.assertNotIn(c["title"],str(library.takeaways(self.project)))
        r=webresearch.build(self.project,"survey","evaluation")
        packet=(self.project/r["packet"]).read_text()
        for term in ("已排除清单",c["title"],"滚雪球","前向引用","后向参考","宁缺毋滥","evidence_loc"):
            self.assertIn(term,packet)
        for term in ("值得深挖的具体问题","推荐的复现顺序"):
            self.assertNotIn(term,packet)
        library.decide(self.project,key=pc["key"],op="restore",via="dashboard")
        self.assertEqual(library.hub(self.project)["inbox"][0]["method_summary"],c["method_summary"])

    def test_survey_is_neutral_and_requires_review(self):
        from rh import status
        for kw in ({"idea_id":"I001"}, {"extra":"/public/home/me/private"}, {"tracks":["xxx=bad"]}):
            with self.assertRaises(RHError):
                webresearch.build(self.project, "survey", "topic", **kw)
        pack = webresearch.build(self.project, "survey", "tracking", tracks=["general=temporal consistency"])
        prompt = (self.project / pack["full"]).read_text()
        self.assertIn("temporal consistency", prompt)
        self.assertNotIn("临床同义词", prompt)
        reply = "\x60\x60\x60paper\ntitle: Independent title\nyear: 2025\nvenue: CVPR\ntrack: general\npractice: P\n" \
                "counterevidence: exception\nevidence_loc: Table 3\nrelevance: CPU constraint\nhonor: oral\n\x60\x60\x60"
        webresearch.save_reply(self.project, pack["id"], reply)
        rep = {"total": 1, "papers": [{"matched":{"title":"Independent title", "venue":"CVPR"}, "status":"verified"}]}
        with mock.patch("rh.lit.verify.verify_many", return_value=rep):
            result = webresearch.ingest(self.project, pack["id"])
        self.assertEqual(result["inbox_at_ingest"], 1)
        self.assertEqual(sum(t["verified"] for t in result["coverage"]), 1)
        self.assertFalse(result["atlas"])
        self.assertFalse(status._reading_done(self.project))
        webresearch.retriage(self.project, pack["id"])
        library.route(self.project, [self.row("Independent title", "CVPR")])
        self.assertEqual(cards.all_cards(), [])
        p = library.hub(self.project)["inbox"][0]
        self.assertEqual(p["relevance"], "CPU constraint")
        self.pick(p, "full")
        self.assertTrue(status._reading_done(self.project))
        self.assertIn("exception", (self.folder / "PRACTICES.md").read_text())
        library.route(self.project, [dict(p, practice="overwritten")], human_review=True)
        self.assertNotIn("overwritten", (self.folder / "PRACTICES.md").read_text())
        self.pick(p, "reject")
        self.assertNotIn("exception", (self.folder / "PRACTICES.md").read_text())

    def test_interrupted_projection_replay_and_concurrent_updates(self):
        a=self.row("Independent title","MICCAI")
        with mock.patch.object(library,"render",side_effect=OSError("disk busy")):
            with self.assertRaises(OSError):
                library.route(self.project,[a])
        self.assertEqual(len(library.hub(self.project)["library"]["full"]),1)
        with ThreadPoolExecutor(max_workers=3) as pool:
            list(pool.map(lambda i: library.route(self.project,[self.row("Separate work "+str(i),"Sensors")]),range(3)))
        data=library.hub(self.project)
        self.assertEqual([len(data["inbox"]),len(data["library"]["full"]),len(cards.all_cards())],[3,1,1])
        self.assertFalse((self.project/".research/lit-catalog.pending.json").exists())

    def test_intake_targets_deepen_and_human_guard(self):
        result={"status":"verified","matched":{"title":"New Example","venue":"Medical Image Analysis","year":2026,
                "doi":"10.1234/example","url":"https://doi.org/10.1234/example","abstract":"An official abstract."}}
        self.assertEqual(intake.resolve_target("https://arxiv.org/pdf/2404.09556v2.pdf",False)["arxiv_id"],"2404.09556")
        page=self.tmp/"paper.md"
        page.write_text("# New Example\n")
        self.assertEqual(intake.resolve_target(str(page),True)["title"],"New Example")
        pdf=self.tmp/"New Example.pdf"
        pdf.write_bytes(b"%PDF-1.4\n/Title (New Example)")
        self.assertEqual(intake.resolve_target(str(pdf),True)["title"],"New Example")
        with mock.patch.object(intake.V,"verify_one",return_value=result),redirect_stdout(io.StringIO()):
            self.assertEqual(cli.main(["add","https://doi.org/10.1234/example","--code","https://github.com/x/y"]),0)
            queued=library.hub(self.project)["inbox"][0]
            self.assertEqual(cli.main(["triage","decide",queued["key"],"--tier","full"]),2)
            self.assertEqual(cli.main(["add","10.1234/example","--tier","full"]),2)
            self.assertEqual(cli.main(["triage","list","--json"]),0)
            self.pick(queued,"full")
        row=library.hub(self.project)["library"]["full"][0]
        self.assertEqual(row["depth_gap"],"needs_fulltext")
        data=self.tmp/"notes.json"
        write_json(data,dict(evidence_loc="§3, Table 4, README",method_summary="the new method",
                             code_inspection="README, configs/train.py, license"))
        enriched=intake.deepen(self.project,row["key"],data,"full-text+code")
        self.assertIsNone(enriched.get("depth_gap"))
        self.assertIn("configs/train.py",cards.card_path(enriched["card"]).read_text())
        packet=intake.deepen(self.project,row["key"],None,None)
        self.assertIn("New Example",(self.project/packet["packet"]).read_text())

    def test_new_and_legacy_parser(self):
        for fields in ("problem_and_setting: detection\nmethod_summary: encoder\nevidence_loc: table 4",
                       "problem: detection\nmechanism: encoder\nevidence: full-text table 4"):
            row=webresearch.parse_reply("```paper\ntitle: Example\n"+fields+"\n```")["papers"][0]
            self.assertEqual(row["method_summary"],"encoder")
            self.assertEqual(row["problem_and_setting"],"detection")
            self.assertIn("table 4",row["evidence_loc"])

    def test_project_specific_card_scope(self):
        from rh import workspace
        other = self.tmp / "other"
        workspace.init(other)
        row = self.row("Scoped mechanism", "CVPR", code="https://example.org/onlyfull")
        original = next(iter(library.route(other, [row]).values()))
        current = next(iter(library.route(self.project, [row]).values()))
        self.assertEqual(current["card"], original["card"])
        self.pick(current, "partial", "algo_idea")
        partial = library.hub(self.project)["library"]["partial"][0]
        self.assertNotEqual(partial["card"], original["card"])
        self.assertNotIn("源码可复现性评分", cards.card_path(partial["card"]).read_text())
        self.assertIn("onlyfull", cards.card_path(original["card"]).read_text())
        self.assertEqual([hit["id"] for hit in cards.search("Scoped")], [partial["card"]])
        self.pick(current, "shallow")
        self.assertFalse(cards.search("Scoped"))
        self.assertTrue(cards.card_path(original["card"]).is_file())
        self.assertEqual(cards.main(["add", "--title", row["title"]]), 2)
        with mock.patch.dict(os.environ, {"RH_PROJECT": str(other)}):
            self.assertEqual([hit["id"] for hit in cards.search("Scoped")], [original["card"]])

    def test_reference_file_aliases_and_published_identifier(self):
        from rh.lit import verify
        page = self.tmp / "ref.md"
        page.write_text("https://arxiv.org/abs/2404.09556v2?view=1\n")
        self.assertEqual(intake.resolve_target(str(page), True), {"arxiv_id": "2404.09556"})
        self.assertEqual(webresearch.parse_paper_block("title: Example\nmechanism: encoder")[0]["method_summary"], "encoder")
        record = {"title": "Published Work", "doi": "10.1234/pub", "arxiv_id": "2404.09556"}
        resolved = {"status": "verified", "matched": dict(record, venue="Nature Methods")}
        with mock.patch.object(verify, "_by_doi", return_value=resolved), mock.patch.object(verify, "_by_arxiv") as preprint:
            self.assertEqual(verify.verify_one(record)["matched"]["venue"], "Nature Methods")
            preprint.assert_not_called()

    def test_packet_evidence_cannot_supply_local_decisions(self):
        record = {"title": "Example", "method_summary": "recorded method", "source_review": {"venue": "CVPR"},
                  "retention_tier": "full", "card": "historical card link", "listed_in": ["ccf-a"]}
        row = webresearch.parse_reply("```jsonl\n" + json.dumps(record) + "\n```")["papers"][0]
        self.assertEqual(row["method_summary"], record["method_summary"])
        for field in ("source_review", "retention_tier", "card", "listed_in"):
            self.assertNotIn(field, row)
