"""Web-research courier: ChatGPT (web) does the broad reading, a human carries the packet both ways.

  rh web build --mode survey --topic "..."   → research/lit/web/WR-001-survey-<slug>/
        PROMPT.md       short prompt to paste into ChatGPT (web search / Deep research on)
        PACKET.md       the attachment: project brief, constraints, task, output contract
        FULL_PROMPT.md  PROMPT + PACKET in one piece (when uploading a file is inconvenient)
        README.md       the three steps for the human courier
  (human runs it in ChatGPT, copies the whole reply back)
  rh web save-reply WR-001 --file reply.md   (or paste it in the dashboard)
  rh web ingest WR-001                        → papers.jsonl, verified method cards, SUSPECTS.md,
                                                research/lit/READING_LIST.md, atlas enrichment
  rh web followup WR-001                      → a new packet for gaps (unverified ids, abstract-only reads)

The heavy reading happens on the web side; our agents read the structured extraction (cards,
reading list) instead of re-reading every PDF. Nothing from the reply is trusted until verified.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from . import cards, notes, records
from .util import (RHError, as_list, atomic_write, file_lock, find_project, next_id, now_iso, read_doc, read_json,
                   rel, slugify, write_json)

from .lit import library
MAX_REPLY = 4 * 1024 * 1024

MODES: Dict[str, Dict[str, str]] = {
    "survey": {"label": "方向摸底（广泛阅读）", "n": "20–35"},
    "baselines": {"label": "强 Baseline 候选", "n": "8–15"},
    "crossdomain": {"label": "跨领域可借鉴机制", "n": "12–25"},
    "deepread": {"label": "指定论文精读提炼", "n": "按清单"},
    "novelty": {"label": "撞车检查（等价工作排查）", "n": "10–25"},
    "honors": {"label": "顶会荣誉论文清单（补全资产库）", "n": "尽量全"},
    "digest": {"label": "资产库论文去术语化摘要", "n": "按清单"},
}

PAPER_FIELDS: List[Tuple[str, str]] = [
    ("title", "论文完整英文标题（必须与原文一致）"),
    ("year", "年份"),
    ("venue", "会议/期刊 + 年份，如 CVPR 2024；预印本写 arXiv"),
    ("honor", "best paper / best paper candidate / oral / spotlight / highlight / poster / unknown（只写你在官方页面或 OpenReview 上看到的）"),
    ("arxiv", "arXiv 号，如 2404.09556；不确定就留空，绝不猜"),
    ("doi", "DOI；不确定就留空"),
    ("url", "论文页面链接（官方/OpenReview/CVF/arXiv）"),
    ("code", "官方代码链接；没有写 none"),
    ("venue_type","conference-main / workshop / journal / preprint；卫星会在 venue 中明确写 Workshop"),
    ("journal_if_est","期刊 IF 区间，注明来源年份；未知填 unknown，仅供参考"),
    ("paper_category","general-algo 通用算法 / med-algo 医学算法 / med-domain 临床或数据贡献"),
    ("read_depth","full-text+code / full-text / abstract-only，按实际阅读记录"),
    ("evidence_loc","原文章节、表号、附录、代码仓 README/配置/权重定位"),
    ("problem_and_setting","具体任务、输入输出、域内/跨中心直测/适应/目标微调协议"),
    ("method_summary","架构、训练机制及实现细节，列出开放的权重与脚本"),
    ("key_findings","引用原表号、数据集、指标及数值，说明实验发现"),
    ("data_and_splits","公开或私有、样本和病人数、划分单位与同源风险"),
    ("compute","GPU 型号、数量、训练及推理耗时，未报告写 unknown"),
    ("limitations","作者承认或实验直接揭示的局限"),
    ("takeaway_algo","客观提取一个可复用机制；常规应用写 none（常规方法应用，无特殊算法机制价值）"),
    ("takeaway_med_data","可复用的形态结论、公开资源或评测事实，纯通用算法写 none"),
    ("exception_note","非首选来源仍入选的独有数据或同设定证据；其他留空"),
]


def web_root(project: Path) -> Path:
    return Path(project) / "research" / "lit" / "web"


def find_packet(project: Path, pid: str) -> Path:
    d = web_root(project)
    for p in sorted(d.iterdir()) if d.is_dir() else []:
        if p.is_dir() and (p.name == pid or p.name.startswith(pid + "-")):
            return p
    raise RHError("web packet %s not found (rh web list)" % pid)


# ─── packet building ───────────────────────────────────────────────────────

def _pmeta(project: Path) -> Dict[str, Any]:
    pm = Path(project) / "research" / "project.md"
    try:
        return read_doc(pm)[0] if pm.is_file() else {}
    except Exception:
        return {}


def _brief(project: Path) -> List[str]:
    m = _pmeta(project)
    s = lambda k: str(m.get(k) or "").strip()  # noqa: E731
    lst = lambda k: ", ".join(str(x) for x in as_list(m.get(k)))  # noqa: E731
    L = ["## 1. 课题与研究者", ""]
    rows = [("课题名", s("title")), ("所处阶段", "探索期（方向还在收敛）" if s("stage_mode") == "exploring" else "已收敛"),
            ("当前方向", s("current_direction") or s("task")), ("模糊想法/怀疑的痛点", s("rough_idea")),
            ("个人兴趣", lst("interests")), ("领域", s("domain")), ("任务", s("task")),
            ("目标会议", lst("target_venues")), ("底线会议", s("floor_venue")),
            ("贡献类型", s("contribution_type")), ("研究问题", "；".join(str(x) for x in as_list(m.get("research_questions"))))]
    L += ["- **%s**：%s" % (k, v) for k, v in rows if v]
    L += ["", "## 2. 硬约束（推荐的论文/方法必须在这些约束下可行）", ""]
    cons = [("导师要求", s("advisor_requirements")), ("毕业要求", s("graduation_requirements")), ("算力", s("compute")),
            ("截止时间", s("deadline")), ("数据", s("data_access") or lst("datasets")), ("指标", lst("metrics")),
            ("领域约束", lst("constraints"))]
    L += ["- **%s**：%s" % (k, v) for k, v in cons if v] or ["- （未填写约束：请按“单卡/双卡 24G 可复现”假设）"]
    dirs = notes.directions(project)
    if len(dirs) > 1:
        L += ["", "## 3. 方向是怎么演化到现在的（最近 3 次）", ""]
        for n in dirs[-3:]:
            L.append("- %s：%s%s" % (str(n.get("created"))[:10], n["text"].splitlines()[0],
                                     ("（原因：%s）" % n["why"]) if n.get("why") else ""))
    human = [n for n in notes.list_notes(project) if n["type"] in ("insight", "idea", "question") or n["pinned"]][:8]
    if human:
        L += ["", "## 4. 研究者自己的判断与疑问（请认真对待）", ""]
        L += ["- [%s] %s" % (notes.TYPES[n["type"]], n["text"].replace("\n", " ")[:300]) for n in human]
    obs = [o for o in records.list_records(project, "obs") if o.get("status") != "dismissed"][:8]
    if obs:
        L += ["", "## 5. 我们自己实验中观察到的现象", ""]
        for o in obs:
            L.append("- %s %s（切片=%s，指标=%s，幅度=%s%s）" % (o["id"], o.get("title"), o.get("slice") or "-",
                                                        o.get("metric") or "-", o.get("effect") or "-",
                                                        "，多个 Baseline 同向失效" if o.get("systematic") else ""))
    hyps = [h for h in records.list_records(project, "hyp") if h.get("status") in ("open", "testing", "supported")][:6]
    if hyps:
        L += ["", "## 6. 当前假设", ""]
        L += ["- %s（%s）：%s" % (h["id"], h.get("status"), h.get("statement") or h.get("title")) for h in hyps]
    return L


def _known(project: Path, limit: int = 60) -> List[str]:
    out: List[str] = []
    for row in read_json(library.root(project)/"library.json", []) or []:
        out.append("%s (%s)" % (row.get("title"), row.get("venue") or row.get("year") or ""))
    for c in read_json(Path(project) / "research" / "lit" / "cards.json", []) or []:
        out.append(str(c.get("title")))
    from .lit.sources import norm_title

    seen, uniq = set(), []
    for x in out:
        k = norm_title(x.split(" (")[0])
        if k and k not in seen:
            seen.add(k)
            uniq.append(x)
    return uniq[:limit]


def _task(mode: str, topic: str, papers: List[str], idea: Optional[Dict[str, Any]], venues: List[str],
          years: str) -> List[str]:
    tasks = {
        "survey":"绘制客观事实版图。按技术路线整理已发表的任务设定、公开评测现象、局限与尚无证据的空白。",
        "baselines":"对比原论文与官方代码的协议、数据、模型、公开权重、实测成本、报告指标及复现差异。",
        "crossdomain":"按数学或统计结构检索其他领域，列出同构变量、原方法的适用前提与实证边界。",
        "deepread":"通读指定论文的正文、核心表格、附录及官方代码说明，逐条提取复现所需信息和相互矛盾的证据。",
        "novelty":"检索可能等价的已发表工作，逐项列出问题设定、机制、数据、评价协议的相同点和差异。",
    }
    if mode in tasks:
        result = ["调研主题："+topic,tasks[mode]]
        result += ["- "+p for p in papers]
        if idea:
            result += [str(idea.get(k) or "") for k in ("title","mechanism","abstraction")]
        return result
    if mode == "honors":
        return [
            "请帮我整理 **%s** 在 **%s** 的荣誉论文清单：Best Paper / Best Paper Candidate(Award Candidate) / "
            "Honorable Mention / Oral / Spotlight / Highlight。" % ("、".join(venues) or "目标会议", years),
            "1. 只使用官方来源：会议官网的 awards / program / accepted papers 页面、OpenReview、CVF Open Access、"
            "官方 proceedings。每个 venue-year 都写出你使用的来源 URL；找不到官方来源的 venue-year 明确写“未找到”。",
            "2. 主题不限（这是全量资产库），尽量完整；如果一次回复放不下，先给 Best/Award 与 Oral，再在结尾写“未完成：…”。",
            "3. 输出用 ```csv 代码块，表头固定为：venue,year,tier,title,url（tier 只能是 award / oral / spotlight / highlight）。",
            "4. 绝不凭记忆补全；不确定的条目不要写。",
        ]
    if mode == "digest":
        return [
            "下面是一批顶会论文（附件或下方 ```jsonl 块，含 atlas_id、标题、摘要）。请逐篇写**去术语化摘要**，"
            "让一个其他领域的研究者也能看懂并判断能否借用：",
            *["   - %s" % p for p in papers[:400]],
            "输出 ```jsonl，每行一个对象：{\"atlas_id\": …, \"problem\": 大白话问题, \"mechanism\": 去术语化机制, "
            "\"transferable\": 可以借给哪些其他领域/问题, \"assumption\": 隐含假设, \"domain\": 原领域}。",
            "只根据标题与摘要（或你能读到的全文）写；不知道的字段写 null，不要编。",
        ]
    raise RHError("unknown mode %r" % mode)


def _contract(mode: str) -> List[str]:
    if mode in ("honors", "digest"):
        return []
    L = ["## 输出格式（必须遵守，否则无法自动入库）", "",
         "先用中文写分析（按上面的任务组织）。然后**对每一篇论文**输出一个 ```paper 代码块，块内每行 `字段: 值`，"
         "不知道就写 unknown，不要省略字段名。字段说明：", ""]
    L += ["- `%s`：%s" % (k, v) for k, v in PAPER_FIELDS]
    L += ["", "示例：", "", "```paper"]
    L += ["%s: …" % k for k, _ in PAPER_FIELDS]
    L += ["```", ""]
    return L


RULES = [
    "## 全文精读与检索契约","",
    "绝不编造论文、荣誉、实验或引用。你只负责文献检索与客观全文提取。严禁替研究者决定选题、提出主观 Idea 或撰写指挥实验的建议。",
    "凡有公开全文必须通读方法、实验设置、核心表格、局限和附录。交叉查 arXiv、PMC、CVF OpenAccess、OpenReview、papers.miccai.org、出版社与作者主页。"
    "有官方代码须查 README、实现配置、权重与许可，注明实际定位。只有确认硬付费墙且无公开预印本时才允许 abstract-only，只记录读到的事实。",
    "开头给出《检索覆盖说明》，列出领域任务词与临床同义词、去术语化的方法/统计词、3–5 篇代表工作或数据集作为锚点。"
    "滚雪球检索须覆盖近 2–3 年前向引用与后向参考文献，列出检索范围、日期与缺口。",
    "优先通用 AI/CV/ML 核心主会（CVPR/ICCV/ECCV/NeurIPS/ICLR/ICML/AAAI/IJCAI/ACM MM/ACL/EMNLP/KDD）、MICCAI 主会、IPMI 和旗舰期刊"
    "（Nature/Science/Cell/Lancet/NEJM 研究系列、TPAMI/IJCV/TMI/TIP/MedIA/JMLR/Radiology/Blood/Leukemia）。其次检索 MIDL/ISBI/WACV/BMVC/BIBM/ICASSP 和专业期刊。",
    "宁缺毋滥，严禁用 MDPI、PLOS ONE、Scientific Reports、Frontiers、Hindawi、Cureus、地方小刊或短摘要凑数。"
    "非优先来源仅当首发关键公开基准或提供无顶会替代的完全同设定证据时单列，填写 exception_note。高质量工作只有 12 篇就只列 12 篇。",
    "旧字段 read_priority 仅兼容历史档案，本次无需提供。阅读优先级与研究决策由研究者判断。","",
]


def build(project: Path, mode: str, topic: str, papers: Optional[List[str]] = None, idea_id: Optional[str] = None,
          venues: Optional[List[str]] = None, years: str = "2021–2025", extra: str = "") -> Dict[str, Any]:
    project = Path(project)
    if mode not in MODES:
        raise RHError("mode must be one of: %s" % ", ".join(MODES))
    idea = None
    if idea_id:
        meta, _, _ = records.load(project, idea_id)
        idea = meta
    pm = _pmeta(project)
    venues = venues or [str(v) for v in as_list(pm.get("target_venues"))]
    L = ["# 网页版 GPT 调研任务包：%s（%s）" % (topic, MODES[mode]["label"]), "",
         "> 你是一位严谨、读过大量论文的研究助理，正在帮一位研究者做文献工作。"
         "请开启联网搜索（有“深度研究 / Deep research”就用它），按契约核查全文与代码。", ""]
    if mode not in ("honors", "digest"):
        L += _brief(project) + [""]
        known = _known(project)
        if known:
            L += ["## 7. 我们已经掌握的论文（不要重复推荐；如发现我们误读了，请指出）", ""] + ["- %s" % k for k in known] + [""]
        rejected = read_json(library.root(project)/"rejected.json", []) or []
        L += ["## 已排除清单（切勿再次推荐）",""] + ["- "+r["title"] for r in rejected] + [""]
    L += ["## 任务", ""] + _task(mode, topic, list(papers or []), idea, venues, years) + [""]
    if extra:
        L += ["## 研究者的补充要求", "", extra.strip(), ""]
    if mode not in ("honors","digest"):
        L += RULES + _contract(mode)
    packet = "\n".join(L).rstrip() + "\n"
    prompt = ("请阅读我上传的附件 PACKET.md（研究课题、约束和任务说明都在里面），按其中“任务”和“输出格式”完成这次%s。"
              "务必联网检索并按任务契约精读原文；不确定的信息留空，绝不编造。所有分析用中文，论文标题保持英文原文。\n" % MODES[mode]["label"])
    d = web_root(project)
    d.mkdir(parents=True, exist_ok=True)
    with file_lock(project / ".research" / "locks" / "web.lock"):
        pid = next_id(d, "WR", 3, "-")
        pd = d / ("%s-%s-%s" % (pid, mode, slugify(topic, 28)))
        pd.mkdir()
    atomic_write(pd / "PACKET.md", packet)
    atomic_write(pd / "PROMPT.md", prompt)
    atomic_write(pd / "FULL_PROMPT.md", prompt + "\n---\n\n" + packet)
    readme = ["# %s：怎么用（人类信使三步走）" % pid, "",
              "1. 打开 ChatGPT 网页版，新建对话；如果有“深度研究（Deep research）”就选它，否则至少打开“搜索”。",
              "2. 上传本目录的 `PACKET.md` 作为附件，再把 `PROMPT.md` 的内容粘贴进去发送。"
              "（不方便上传文件时，直接粘贴 `FULL_PROMPT.md` 的全部内容。看板里有一键复制按钮。）",
              "   - 精读模式（deepread）可以把论文 PDF 一起上传，效果更好。",
              "3. 等它写完，点回复下方的“复制”，把**整段回复**带回来：粘贴到看板「网页调研」页的回复框，"
              "或直接发给 Agent 说“这是 %s 的回复”。" % pid, "",
              "然后对 Agent 说：“把 %s 入库”。它会核验每篇论文是否真实存在、生成方法卡片和必读清单。" % pid, ""]
    atomic_write(pd / "README.md", "\n".join(readme))
    meta = {"id": pid, "mode": mode, "title": topic, "created": now_iso(), "status": "ready", "idea": idea_id,
            "papers": list(papers or []), "venues": venues, "years": years, "by": notes._who()}
    write_json(pd / "packet.json", meta)
    return {"id": pid, "dir": rel(pd, project), "prompt": rel(pd / "PROMPT.md", project),
            "packet": rel(pd / "PACKET.md", project), "full": rel(pd / "FULL_PROMPT.md", project)}


# ─── reply parsing ─────────────────────────────────────────────────────────

_KEY = re.compile(r"^\s*[-*]?\s*`?([A-Za-z_][A-Za-z0-9_ ]{0,30})`?\s*[:：]\s*(.*)$")
ALIASES = {"arxiv_id": "arxiv", "honour": "honor", "award": "honor", "status": "honor", "code_url": "code",
           "github": "code", "priority": "read_priority", "metrics": "metrics_numbers", "numbers": "metrics_numbers",
           "why": "why_for_us", "why_relevant": "why_for_us", "mechanism_abstraction": "mechanism",
           "assumption_challenged": "assumption", "limitation": "limitations"}
KNOWN = {k for k, _ in PAPER_FIELDS} | {"atlas_id", "domain", "tier", "authors","role","route","relevance","read_priority","problem","assumption","mechanism","transferable","datasets","metrics_numbers","why_for_us","evidence","abstract","code_inspection"}


def _norm_key(k: str) -> str:
    k = k.strip().lower().replace(" ", "_")
    return ALIASES.get(k, k)


def parse_paper_block(block: str) -> List[Dict[str, Any]]:
    out: List[Dict[str, Any]] = []
    cur: Dict[str, Any] = {}
    last: Optional[str] = None
    for raw in block.splitlines():
        line = raw.rstrip()
        if line.strip() in ("---", "***"):
            if cur:
                out.append(cur)
            cur, last = {}, None
            continue
        m = _KEY.match(line)
        if m and _norm_key(m.group(1)) in KNOWN:
            key = _norm_key(m.group(1))
            if key == "title" and "title" in cur:  # a second paper without a separator
                out.append(cur)
                cur = {}
            cur[key] = m.group(2).strip()
            last = key
        elif last and line.strip():
            cur[last] = (cur[last] + "\n" + line.strip()).strip()
    if cur:
        out.append(cur)
    return [library.normalize(p) for p in out]


def _clean(p: Dict[str, Any]) -> Dict[str, Any]:
    q: Dict[str, Any] = {}
    for k, v in p.items():
        # Admission, card links and source-review stamps are local state.
        if k not in KNOWN:
            continue
        if isinstance(v, str):
            v = v.strip().strip("`").strip()
            if v.lower() in ("", "unknown", "null", "none", "n/a", "na", "-", "无", "未知") and k not in ("code", "takeaway_algo", "takeaway_med_data", "compute", "journal_if_est", "honor"):
                continue
        q[k] = v
    if "year" in q:
        m = re.search(r"(19|20)\d{2}", str(q["year"]))
        q["year"] = int(m.group(0)) if m else None
    elif q.get("venue"):
        m = re.search(r"(19|20)\d{2}", str(q["venue"]))
        if m:
            q["year"] = int(m.group(0))
    if q.get("arxiv"):
        m = re.search(r"\d{4}\.\d{4,5}", str(q["arxiv"]))
        q["arxiv_id"] = m.group(0) if m else None
    if q.get("doi"):
        q["doi"] = str(q["doi"]).replace("https://doi.org/", "").strip()
    for k in ("relevance", "read_priority", "honor", "role", "route"):
        if q.get(k):
            q[k] = str(q[k]).strip().lower()
    return library.normalize(q)


def parse_reply(text: str) -> Dict[str, List[Dict[str, Any]]]:
    """Paper blocks (```paper), JSON lines (```jsonl) and honor tables (```csv/```tsv)."""
    papers: List[Dict[str, Any]] = []
    tables: List[Dict[str, Any]] = []
    for lang, body in re.findall(r"```[ \t]*([A-Za-z]*)[ \t]*\n(.*?)```", text, re.S):
        lang = lang.lower()
        if lang == "paper" or (not lang and re.search(r"^\s*title\s*[:：]", body, re.M | re.I)):
            papers += parse_paper_block(body)
        elif lang in ("jsonl", "json", "ndjson"):
            from .drpack import extract_papers

            for obj in extract_papers("```jsonl\n%s\n```" % body.strip()):
                papers.append({_norm_key(k): v for k, v in obj.items()})
            if lang == "jsonl":
                for line in body.splitlines():  # digest rows have no title
                    line = line.strip().rstrip(",")
                    if line.startswith("{") and '"atlas_id"' in line:
                        try:
                            tables.append(json.loads(line))
                        except ValueError:
                            pass
        elif lang in ("csv", "tsv"):
            rd = csv.DictReader(io.StringIO(body.strip()), delimiter="\t" if lang == "tsv" else ",")
            for row in rd:
                row = {str(k).strip().lower(): (v or "").strip() for k, v in row.items() if k}
                if row.get("title"):
                    tables.append(row)
    papers = [_clean(p) for p in papers if str(p.get("title") or "").strip() and "…" not in str(p.get("title"))]
    return {"papers": papers, "rows": tables}


# ─── reply / ingest ────────────────────────────────────────────────────────

def save_reply(project: Path, pid: str, text: str, via: str = "cli") -> Dict[str, Any]:
    if not text or not text.strip():
        raise RHError("reply is empty")
    if len(text.encode("utf-8")) > MAX_REPLY:
        raise RHError("reply too large (> 4 MB)")
    pd = find_packet(project, pid)
    target = pd / "reply.md"
    if target.is_file():  # keep every version: a second paste never destroys the first
        k = 2
        while (pd / ("reply.v%d.md" % k)).exists():
            k += 1
        (pd / ("reply.v%d.md" % k)).write_text(target.read_text(encoding="utf-8"), encoding="utf-8")
    atomic_write(target, text if text.endswith("\n") else text + "\n")
    meta = read_json(pd / "packet.json", {}) or {}
    parsed = parse_reply(text)
    meta.update({"status": "replied", "replied": now_iso(), "reply_via": via,
                 "parsed_papers": len(parsed["papers"]), "parsed_rows": len(parsed["rows"])})
    write_json(pd / "packet.json", meta)
    return meta


def ingest(project: Path, pid: str, make_cards: bool = True) -> Dict[str, Any]:
    from .lit.verify import verify_many

    project = Path(project)
    pd = find_packet(project, pid)
    if not (pd / "reply.md").is_file():
        raise RHError("%s 还没有回复：先把 ChatGPT 的回复存为 %s/reply.md（或在看板粘贴）" % (pid, rel(pd, project)))
    meta = read_json(pd / "packet.json", {}) or {}
    parsed = parse_reply((pd / "reply.md").read_text(encoding="utf-8"))
    stats: Dict[str, Any] = {"atlas": None}
    if meta.get("mode") in ("honors", "digest"):
        if not parsed["rows"]:
            raise RHError("回复里没有 ```csv（荣誉清单）或 ```jsonl（摘要）代码块：请让 ChatGPT 按任务包格式补上")
        from .atlas import store as AS

        if meta["mode"] == "honors":
            src = "gpt-web:%s" % meta.get("id", pid)
            tri = AS.triage_honors(parsed["rows"], src)
            added, suspects = 0, list(tri["unmatched"])
            if tri["to_verify"]:  # venue-year without a base list: the title itself must check out
                rep = verify_many([{"title": r.get("title"), "year": r.get("year"), "venue": r.get("venue")}
                                   for r in tri["to_verify"]])
                for r, v in zip(tri["to_verify"], rep["papers"]):
                    if v["status"] == "verified" and not v.get("warnings"):
                        added += AS.import_rows([r], source=src)["added"]
                    else:
                        suspects.append(dict(r, reason="核验%s：%s" % (
                            "未通过" if v["status"] == "unverified" else "未完成（稍后重跑 ingest）",
                            v.get("reason") or "; ".join(v.get("warnings") or []))))
            stats["atlas"] = {"matched": tri["matched"], "added": added, "suspects": len(suspects)}
            sus = ["# %s 可疑的荣誉条目（未写入资产库）" % meta.get("id", pid), "",
                   "> 先到官方获奖/口头报告页面核对；确认无误后用 `rh atlas import <整理好的.csv> --source official` 导入。", ""]
            sus += ["- %s %s [%s] %s —— %s" % (r.get("venue"), r.get("year"), r.get("tier"), r.get("title"), r.get("reason"))
                    for r in suspects] or ["（无）"]
            atomic_write(pd / "SUSPECTS.md", "\n".join(sus) + "\n")
        else:
            stats["atlas"] = AS.import_digests(parsed["rows"], by="gpt-web:%s" % meta.get("id", pid))
        meta.update({"status": "ingested", "ingested": now_iso(), "atlas": stats["atlas"]})
        write_json(pd / "packet.json", meta)
        return dict(meta, dir=rel(pd, project), verdict="PASS")
    papers = parsed["papers"]
    if not papers:
        raise RHError("回复里没有 ```paper 代码块：请在 ChatGPT 里追问“请按 PACKET.md 的输出格式，为每篇论文补上 ```paper 代码块”")
    rep = verify_many([{"title": p.get("title"), "year": p.get("year"), "venue": p.get("venue"),
                        "doi": p.get("doi"), "arxiv_id": p.get("arxiv_id")} for p in papers])
    rows = []
    made: List[str] = []
    for p, r in zip(papers, rep["papers"]):
        m = r.get("matched") or {}
        row = dict(p, verify=r["status"], verify_reason=r.get("reason"), warnings=r.get("warnings") or [],
                   matched_title=m.get("title"), matched_venue=m.get("venue"), packet=meta.get("id", pid))
        for field in ("authors","abstract","arxiv_id","doi","listed_in"):
            if m.get(field):
                row[field]=m[field]
        from .lit.verify import _ratio
        if r["status"]=="verified" and _ratio(p["title"],m.get("title"))<0.90:
            row.update(verify="unverified",verify_reason="identifier_title_mismatch")
        if m.get("venue"):
            row["verified_url"]=m.get("url")
        rows.append(row)
    # Retain prior independent bibliographic checks for the same citation.
    previous = {}
    if (pd/"papers.jsonl").exists():
        previous = {p["title"]:p for p in _packet_rows(pd)}
    for row in rows:
        old = previous.get(row["title"],{})
        review = old.get("source_review")
        if review and all(old.get(k)==row.get(k) for k in ("year","venue","url")) and all(
                not pval or str(old.get(k) or "").casefold()==str(pval).casefold() for k,pval in (("doi",row.get("doi")),("arxiv_id",row.get("arxiv_id")))):
            row.update({k:old[k] for k in ("doi","arxiv_id","paper_category","takeaway_algo","takeaway_med_data","exception_note") if old.get(k)})
            row.update(source_review=review, matched_venue=review["venue"], verify="verified", warnings=[],verify_reason=None)
        if old.get("card"):
            row["card"]=old["card"]
    made = _route_rows(project,pd,rows,make_cards)
    counts = {k:sum(r["verify"]==k for r in rows) for k in ("verified","unverified","verify_pending")}
    rep.update(counts)
    rate=counts["unverified"]/max(1,len(rows))
    rep["verdict"]=("BLOCKED" if rate>=0.2 else "WARN" if rate or counts["verify_pending"] or any(r["warnings"] for r in rows) else "PASS")
    _suspects(pd, rows)
    # an honor claim enters the shared atlas only if the paper exists AND its venue was confirmed
    honored = [r for r in rows if r["verify"] == "verified" and r.get("gate")=="auto_accept" and not r.get("warnings") and r.get("honor")
               and r.get("year") and r.get("honor") not in ("poster", "unknown")]
    if honored:
        try:
            from .atlas import store as AS

            stats["atlas"] = AS.import_rows([{"venue": r.get("venue") or r.get("matched_venue"), "year": r.get("year"),
                                              "tier": r.get("honor"), "title": r.get("matched_title") or r["title"],
                                              "url": r.get("url"), "abstract": None} for r in honored],
                                            source="gpt-web:%s" % meta.get("id", pid), require_known_venue=True)
        except Exception as exc:  # the atlas is an optional enrichment
            stats["atlas"] = {"error": str(exc)}
    reading = write_reading_list(project)
    meta.update({"status": "ingested", "ingested": now_iso(), "n_papers": rep["total"], "verified": rep["verified"],
                 "unverified": rep["unverified"], "verify_pending": rep["verify_pending"], "cards_created": made,
                 "atlas": stats["atlas"]})
    meta["active_cards"] = sum(bool(row.get("card")) for row in rows)
    write_json(pd / "packet.json", meta)
    return dict(meta, verdict=rep["verdict"], dir=rel(pd, project), reading_list=reading)


def _packet_rows(pd):
    return [json.loads(line) for line in (pd/"papers.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]


def _route_rows(project,pd,rows,make_cards=True):
    before = {path.stem for path in cards.cards_dir().glob("*.md")}
    store = library.route(project,rows,make_cards)
    for row in rows:
        key = library.locate(store,library.normalize(row))
        p = store.get(key,{})
        row.pop("card",None)
        if p:
            row.update(library.select(p,library.EXTRACTION+("key","gate","badge","badge_label","reason",
                       "paper_category","read_depth","evidence_loc","card","retention_tier","keep_focus","depth_gap")))
    atomic_write(pd/"papers.jsonl","".join(json.dumps(r,ensure_ascii=False,sort_keys=True)+"\n" for r in rows))
    return sorted({r["card"][5:] for r in rows if r.get("card")} - before)


def retriage(project,pid):
    pd=find_packet(project,pid)
    meta=read_json(pd/"packet.json",{})
    if not (pd/"papers.jsonl").is_file() or meta.get("mode") in ("digest","honors"):
        raise RHError("需要已经核验入库的文献调研包")
    rows=_packet_rows(pd)
    _route_rows(project,pd,rows)
    counts={tier:sum(p.get("retention_tier")==tier for p in rows) for tier in ("full","partial","shallow","inbox","reject")}
    meta.update(triage_counts=counts,active_cards=sum(bool(p.get("card")) for p in rows))
    write_json(pd/"packet.json",meta)
    return counts


def _suspects(pd: Path, rows: List[Dict[str, Any]]) -> None:
    sus = [r for r in rows if r["verify"] != "verified" or r.get("warnings")]
    L = ["# 可疑引用（%s）" % pd.name, "",
         "- ❌ unverified：查无此文 → 极可能是幻觉，**不得引用、不得复现**。",
         "- ⏳ verify_pending：网络问题未核验 → `rh web ingest` 重跑或人工核对。",
         "- ⚠️ warnings：论文存在，但年份/会议与回复声称不一致。", ""]
    for r in sus:
        icon = {"unverified": "❌", "verify_pending": "⏳"}.get(r["verify"], "⚠️")
        L.append("- %s %s（声称 %s %s）%s" % (icon, r.get("title"), r.get("venue") or "-", r.get("year") or "-",
                                         "；".join(r.get("warnings") or []) or (r.get("verify_reason") or "")))
    if not sus:
        L.append("（无）")
    atomic_write(pd / "SUSPECTS.md", "\n".join(L) + "\n")


# ─── reading list ──────────────────────────────────────────────────────────

def _all_papers(project: Path) -> List[Dict[str, Any]]:
    out: List[Dict[str, Any]] = []
    d = web_root(project)
    for pd in sorted(d.iterdir()) if d.is_dir() else []:
        f = pd / "papers.jsonl"
        if f.is_file():
            for line in f.read_text(encoding="utf-8").splitlines():
                try:
                    out.append(json.loads(line))
                except ValueError:
                    pass
    return out


def _state_path(project: Path) -> Path:
    return Path(project) / "research" / "lit" / "reading_state.json"


def paper_key(p: Dict[str, Any]) -> str:
    from .lit.sources import norm_title

    return norm_title(p.get("matched_title") or p.get("title"))[:80]


def mark(project: Path, key_or_title: str, state: str, note: str = "") -> Dict[str, Any]:
    if state not in ("unread", "reading", "read", "reproducing", "skip"):
        raise RHError("state must be unread/reading/read/reproducing/skip")
    from .lit.sources import norm_title

    want = norm_title(key_or_title)
    available = (read_json(library.root(project)/"library.json",[]) if (library.root(project)/"library.json").exists() else _all_papers(project))
    hits = [p for p in available if want and (paper_key(p) == want[:80] or want in paper_key(p))]
    if not hits:
        raise RHError("reading list has no paper matching %r" % key_or_title)
    key = paper_key(hits[0])
    with file_lock(Path(project) / ".research" / "locks" / "web.lock"):
        st = read_json(_state_path(project), {}) or {}
        st[key] = {"state": state, "at": now_iso(), "by": notes._who(), "note": note}
        write_json(_state_path(project), st)
    write_reading_list(project)
    return {"key": key, "title": hits[0].get("title"), "state": state}


def reading_list(project: Path) -> Dict[str, List[Dict[str, Any]]]:
    st = read_json(_state_path(project), {}) or {}
    best: Dict[str, Dict[str, Any]] = {}
    rank = {"must-read": 0, "skim": 1, "later": 2}
    active = library.root(project)/"library.json"
    for p in (read_json(active,[]) if active.exists() else _all_papers(project)):
        k = paper_key(p)
        if not k:
            continue
        old = best.get(k)
        if old is None or rank.get(p.get("read_priority"), 3) < rank.get(old.get("read_priority"), 3):
            p = dict(p)
            p["packets"] = sorted(set((old or {}).get("packets", [])) | {p.get("packet")})
            best[k] = p
        else:
            old["packets"] = sorted(set(old.get("packets", [])) | {p.get("packet")})
    groups: Dict[str, List[Dict[str, Any]]] = {"baselines": [], "must": [], "cross": [], "skim": [], "suspect": []}
    for k, p in best.items():
        p["key"] = k
        p["read_state"] = (st.get(k) or {}).get("state", "unread")
        if p.get("verify") == "unverified":
            groups["suspect"].append(p)
        elif p.get("retention_tier", "full") == "full" and p.get("role") in ("baseline", "sota") and p.get("read_priority") == "must-read":
            groups["baselines"].append(p)
        elif p.get("route") == "cross-domain" or p.get("role") == "cross-domain":
            groups["cross"].append(p)
        elif p.get("read_priority") == "must-read":
            groups["must"].append(p)
        else:
            groups["skim"].append(p)
    return groups


def write_reading_list(project: Path) -> str:
    active = library.root(project)/"library.json"
    if active.exists():
        with file_lock(Path(project)/".research/locks/literature.lock"):
            library.render(project,read_json(active,[]))
        return rel(library.root(project)/"READING_LIST.md",project)
    g = reading_list(project)
    icon = {"unread": "⬜", "reading": "📖", "read": "✅", "reproducing": "🔁", "skip": "⏭"}
    L = ["# 阅读清单（自动生成；来自网页 GPT 调研 + 核验）", "",
         "> 状态：⬜未读 📖在读 ✅读完 🔁复现中 ⏭跳过。改状态：对 Agent 说“XX 那篇我读完了”，或在看板点选。",
         "> 历史档案，可用 rh web retriage 按新协议分流。", ""]
    sections = [("baselines", "🎯 必读 · Baseline 候选（人要亲自读，然后复现）"), ("must", "📌 必读 · 理解方向"),
                ("cross", "🌉 跨领域灵感"), ("skim", "👀 略读 / 备查"), ("suspect", "❌ 查无此文（不得引用）")]
    for key, title in sections:
        rows = g[key]
        if not rows:
            continue
        L += ["## %s" % title, ""]
        for p in rows:
            venue = " · ".join(str(x) for x in [p.get("matched_venue") or p.get("venue"), p.get("honor")] if x)
            L.append("- %s **%s**（%s）%s" % (icon.get(p["read_state"], "⬜"), p.get("matched_title") or p.get("title"),
                                            venue or p.get("year") or "-", (" [%s]" % p["card"]) if p.get("card") else ""))
            for k, lab in (("why_for_us", "为什么读"), ("problem", "解决什么"), ("code", "代码"), ("compute", "算力")):
                if p.get(k):
                    L.append("  - %s：%s" % (lab, str(p[k]).replace("\n", " ")[:240]))
            if p.get("verify") == "verify_pending":
                L.append("  - ⏳ 尚未核验真实性")
        L.append("")
    out = Path(project) / "research" / "lit" / "READING_LIST.md"
    atomic_write(out, "\n".join(L).rstrip() + "\n")
    return rel(out, project)


# ─── follow-up ─────────────────────────────────────────────────────────────

def followup(project: Path, pid: str) -> Dict[str, Any]:
    pd = find_packet(project, pid)
    rows = []
    f = pd / "papers.jsonl"
    if f.is_file():
        rows = [json.loads(x) for x in f.read_text(encoding="utf-8").splitlines() if x.strip()]
    if not rows:
        raise RHError("%s 尚未入库（rh web ingest %s）" % (pid, pid))
    rejected={r["key"] for r in library.hub(project)["rejected"]}
    rows=[r for r in rows if r.get("key") not in rejected]
    bad = [r for r in rows if r.get("verify") != "verified"]
    shallow = [r for r in rows if r.get("verify") == "verified" and r.get("retention_tier") in ("partial","full") and r.get("read_priority") == "must-read"
               and "full" not in str(r.get("evidence") or "").lower()]
    if not bad and not shallow:
        raise RHError("%s 没有需要追问的条目（全部已核验，必读论文均为全文阅读）" % pid)
    titles = ["%s（核验失败：请给出正确的 arXiv/DOI，或承认不存在）" % r.get("title") for r in bad]
    titles += ["%s（之前只读了摘要：请读全文后重填所有字段）" % (r.get("matched_title") or r.get("title")) for r in shallow]
    meta = read_json(pd / "packet.json", {}) or {}
    return build(project, "deepread", "追问 %s：%s" % (pid, meta.get("title", "")), titles,
                 extra="这是对上一轮（%s）回复的追问。对核验失败的条目，如果你确认论文不存在，请直接说明，不要换一篇凑数。" % pid)


# ─── CLI ───────────────────────────────────────────────────────────────────

def list_packets(project: Path) -> List[Dict[str, Any]]:
    d = web_root(project)
    out = []
    for pd in sorted(d.iterdir()) if d.is_dir() else []:
        m = read_json(pd / "packet.json", {}) or {}
        if m:
            m["dir"] = rel(pd, project)
            out.append(m)
    return out


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="rh web", description="网页版 GPT 调研：生成任务包 → 人类带回回复 → 核验入库")
    s = p.add_subparsers(dest="cmd", required=True)
    b = s.add_parser("build", help="生成任务包")
    b.add_argument("--mode", required=True, choices=list(MODES))
    b.add_argument("--topic", required=True)
    b.add_argument("--paper", action="append", default=[], help="deepread/digest：论文标题或 arXiv 号（可多次）")
    b.add_argument("--idea", help="novelty：候选 Idea 编号（I00x）")
    b.add_argument("--venue", action="append", default=[], help="honors：会议（可多次）")
    b.add_argument("--years", default="2021–2025")
    b.add_argument("--extra", default="", help="补充要求（大白话）")
    sr = s.add_parser("save-reply", help="保存 ChatGPT 回复")
    sr.add_argument("id")
    g = sr.add_mutually_exclusive_group(required=True)
    g.add_argument("--file")
    g.add_argument("--stdin", action="store_true")
    i = s.add_parser("ingest", help="核验并入库")
    i.add_argument("id")
    i.add_argument("--no-cards", action="store_true")
    s.add_parser("retriage",help="按当前准入规则重分流存量档案").add_argument("id")
    s.add_parser("followup", help="对核验失败/只读摘要的条目生成追问包").add_argument("id")
    s.add_parser("list")
    sh = s.add_parser("show", help="打印要粘贴的提示词与步骤")
    sh.add_argument("id")
    s.add_parser("reading", help="重新生成并打印阅读清单")
    mk = s.add_parser("mark", help="标记阅读状态")
    mk.add_argument("title")
    mk.add_argument("--state", required=True, choices=["unread", "reading", "read", "reproducing", "skip"])
    mk.add_argument("--note", default="")
    return p


def main(argv: Optional[List[str]] = None) -> int:
    a = build_parser().parse_args(argv)
    try:
        project = find_project()
        if a.cmd == "build":
            r = build(project, a.mode, a.topic, a.paper, a.idea, a.venue or None, a.years, a.extra)
            print("%s 已生成 → %s\n  给人类：上传 %s，粘贴 %s（或整段粘贴 %s）\n  回复带回后：rh web save-reply %s --file <回复.md> && rh web ingest %s"
                  % (r["id"], r["dir"], r["packet"], r["prompt"], r["full"], r["id"], r["id"]))
        elif a.cmd == "save-reply":
            text = sys.stdin.read() if a.stdin else Path(a.file).read_text(encoding="utf-8")
            m = save_reply(project, a.id, text)
            print("%s 回复已保存：识别到 %d 个论文块、%d 行表格" % (a.id, m["parsed_papers"], m["parsed_rows"]))
        elif a.cmd == "ingest":
            r = ingest(project, a.id, not a.no_cards)
            if r.get("mode") in ("honors", "digest"):
                print("%s 已写入资产库：%s" % (a.id, json.dumps(r.get("atlas"), ensure_ascii=False)))
            else:
                print("%s：%d 篇，已核验 %d，查无此文 %d，待核验 %d → %s；新卡片 %d 张\n阅读清单：%s" % (
                    a.id, r["n_papers"], r["verified"], r["unverified"], r["verify_pending"], r["verdict"],
                    len(r["cards_created"]), r["reading_list"]))
                return 1 if r["verdict"] == "BLOCKED" else 0
        elif a.cmd == "retriage":
            print(json.dumps(retriage(project,a.id),ensure_ascii=False))
        elif a.cmd == "followup":
            r = followup(project, a.id)
            print("追问包 %s → %s" % (r["id"], r["full"]))
        elif a.cmd == "list":
            for m in list_packets(project):
                print("%s [%s] %-10s %s" % (m["id"], m.get("status"), m.get("mode"), m.get("title")))
        elif a.cmd == "show":
            pd = find_packet(project, a.id)
            print((pd / "README.md").read_text(encoding="utf-8"))
            print("---- PROMPT.md ----")
            print((pd / "PROMPT.md").read_text(encoding="utf-8"))
        elif a.cmd == "reading":
            out = write_reading_list(project)
            print((Path(project) / out).read_text(encoding="utf-8"))
        elif a.cmd == "mark":
            r = mark(project, a.title, a.state, a.note)
            print("%s → %s" % (r["title"], r["state"]))
    except RHError as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 2
    return 0
