"""Who holds the baton now, and the exact words the researcher forwards.

The researcher is the only messenger between assistants. For every relay packet this module says
which step it is at, who acts next, what the researcher must do in one sentence, the message to
forward (ready to copy) and what to tell the local assistant once the reply is back. Nothing here
calls another model or writes research records, except the default author setting.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict, List, Optional

from . import consult, hub, records
from .util import RHError, find_project, rel

PLAN_STEPS = ["执笔方出方案", "Codex 审稿", "执笔方回应（仅有分歧时）", "Codex 终审", "你拍板分歧", "你批准方案", "Codex 执行"]
HARVEST_STEPS = ["执笔方收获与小结", "Codex 核对事实", "执笔方更正（仅读错时）", "完成"]
LOCAL = "Codex（本地助手）"


def _packet_path(project: Path, c: Dict[str, Any], name: str) -> str:
    return rel(consult.find(project, c["id"]) / name, project)


def _to_author(project: Path, c: Dict[str, Any], name: str, text: str) -> Dict[str, str]:
    """The message for the author, by channel. name is PROMPT.md or RETURN-n.md."""
    cfg = hub.load(project)
    cid, ch = c["id"], c.get("channel") or "gemini"
    repo_file = "%s/research/consult/%s/%s" % (cfg["mirror"], cid, name) if cfg else ""
    if ch == "agy":
        reply = "%s/inbox/agy-%d.md" % (_packet_path(project, c, "").rstrip("/"), len(c.get("replies") or []) + 1)
        message = ("你在服务器上，工作目录就是本课题。请读 `%s` 并照做：你可以读课题里的任何文件（例如运行 `rh status`、"
                   "`rh task story %s`、打开 experiments/ 下的记录），也可以联网检索。只写一个文件：把完整回复原样写到 `%s`。"
                   "不要改其他文件，不要运行会写记录的 rh 命令。写完告诉我。" % (_packet_path(project, c, name), c["line"], reply))
        return {"message": message, "short": "", "then": "agy 写好了 %s 的回复，请导入并处理：rh consult save %s --inbox" % (cid, cid)}
    if ch == "claude":
        if cfg:
            message = ("请在仓库 %s 的 %s 分支读 `%s` 并照做（可以浏览整个仓库作为背景，只读）。把你的完整回复原样写成 `%s/%s-%d.md`，"
                       "提交并推送到你自己的工作分支，不要改仓库里的其他文件，也不要开 PR。最后告诉我分支名。" %
                       (cfg["repo"], cfg["branch"], repo_file, cfg["inbox"], cid, len(c.get("replies") or []) + 1))
            then = "Claude 把 %s 的回复推到了分支 <分支名>。请导入并处理：rh consult save %s --from-branch <分支名>" % (cid, cid)
        else:
            message = "请按下面的要求完成，直接把完整回复发给我。\n\n" + text
            then = "这是 Claude 对 %s 的回复，请保存并处理：\n<把 Claude 的完整回复粘贴在这里>" % cid
        return {"message": message, "short": "", "then": then}
    short = ""
    if cfg:
        short = ("请先导入 GitHub 仓库 %s（%s 分支），然后打开 `%s`，严格按其中的要求和回复格式完成。"
                 "需要背景时随时读仓库里的其他文件。" % (cfg["repo"], cfg["branch"], repo_file))
    message = ("（建议新开对话，打开联网检索；能导入 GitHub 仓库时先导入 %s）\n\n" % cfg["repo"] if cfg else "") + text
    return {"message": message, "short": short,
            "then": "这是 Gemini 对 %s 的回复，请保存并处理：\n<把 Gemini 的完整回复粘贴在这里>" % cid}


def _open_decisions(project: Path, c: Dict[str, Any]) -> List[str]:
    out = []
    for did in (c.get("decisions") or {}).values():
        try:
            if records.load(project, did)[0].get("status") == "open":
                out.append(did)
        except RHError:
            continue
    return out


class _Texts:
    """The packet's prompt and latest return letter, read only when a message needs them."""

    def __init__(self, project: Path, cid: str):
        self.project, self.pd = project, consult.find(project, cid)

    @property
    def prompt(self) -> str:
        return consult._for_web(self.project, (self.pd / "PROMPT.md").read_text(encoding="utf-8"))

    @property
    def return_text(self) -> str:
        files = sorted(self.pd.glob("RETURN-*.md"), key=lambda p: int(p.stem.split("-")[1]))
        return files[-1].read_text(encoding="utf-8") if files else ""


def baton(project: Path, cid: str, rows: Optional[List[Dict[str, Any]]] = None) -> Dict[str, Any]:
    project = Path(project)
    rows = consult.list_consults(project) if rows is None else rows
    c = next((x for x in rows if x["id"] == cid), None)
    if not c:
        raise RHError("找不到活动的接力包 %s（rh relay 查看全部）" % cid)
    d = _Texts(project, cid)
    author = c["advisor"]
    out: Dict[str, Any] = {"id": cid, "task": c["task"], "line": c["line"], "mode": c.get("mode") or "plan",
                           "channel": c.get("channel") or "gemini", "author": author, "send_to": "", "message": "",
                           "short": "", "then": "", "decisions": []}
    if out["mode"] == "results":
        out["steps"] = HARVEST_STEPS
        if c["status"] == "built":
            out.update(step=0, holder="研究员", send_to=author, **_to_author(project, c, "PROMPT.md", d.prompt),
                       todo="把收获提示词转给 %s，拿回它的 JSON 回复" % author)
        elif c["status"] == "returned":
            out.update(step=2, holder="研究员", send_to=author, **_to_author(project, c, _last(project, c, "RETURN"), d.return_text),
                       todo="把 Codex 的事实核对转给 %s，请它更正后整份重发" % author)
        elif c["status"] == "imported" and c.get("first_analysis") is None and not c.get("checks"):
            out.update(step=1, holder=LOCAL, send_to=LOCAL, todo="对 Codex 说一句，让它核对事实",
                       message="请核对收获 %s：对照账本里的数值、方向、对照和编号。小处读错的用 fix 就地改，摘原文片段，"
                               "按它的口吻改正，不换成你的术语；整段建立在错误读数上才记 fact 退回；解读不同记 note 并排保留。"
                               "夸张的语气不算错。按 research-copilot/references/relay.md 写核对 JSON 后运行 rh consult check %s。"
                               % (cid, cid))
        elif c["status"] == "imported":
            out.update(step=1, holder=LOCAL, send_to=LOCAL, todo="更正稿已导入，让 Codex 最后核对一次",
                       message="收获 %s 的更正稿已导入，请最后核对一次（rh consult check %s）。小处仍用 fix 就地改，其余只记录，不再退回。" % (cid, cid))
        else:
            out.update(step=3, holder="", todo="收获与小结已完成。可在看板「实验与结果」读本轮小结和线索")
        return out
    out["steps"] = PLAN_STEPS
    task = records.load(project, c["task"])[0]
    disp = task.get("dispatch") or {}
    if c["status"] == "built":
        out.update(step=0, holder="研究员", send_to=author, **_to_author(project, c, "PROMPT.md", d.prompt),
                   todo="把方案提示词转给 %s，拿回它的方案" % author)
    elif c["status"] == "replied" and not c.get("returns"):
        issues = c.get("issues") or []
        if issues:
            out.update(step=0, holder="研究员", send_to=author, todo="回复有缺项，把补做要求转给 %s（或直接让 Codex 先审）" % author,
                       message=consult.followup(project, cid, write=False),
                       then="补做回复带回后同样保存到 %s" % cid, issues=issues)
        else:
            out.update(step=1, holder=LOCAL, send_to=LOCAL, todo="对 Codex 说一句，让它审稿",
                       message="请审阅接力包 %s（%s 写的方案）：按 research-copilot/references/relay.md，先核实引用和事实，"
                               "先写值得做的地方，再逐条表态。分歧最多 3 条且要写类型，理想条件做不到不算分歧。"
                               "有分歧就生成退回意见给我转发；没有就直接起草方案送审。" % (cid, author))
    elif c["status"] == "returned":
        out.update(step=2, holder="研究员", send_to=author, **_to_author(project, c, _last(project, c, "RETURN"), d.return_text),
                   todo="把 Codex 的审稿意见转给 %s，请它回应一次（接受或反驳都行）" % author)
    elif c["status"] == "replied":
        out.update(step=3, holder=LOCAL, send_to=LOCAL, todo="修改稿已保存，让 Codex 终审",
                   message="%s 对 %s 的修改稿已保存。请终审：逐条表态，仍有分歧的交我拍板，不再退回。" % (author, cid))
    else:
        opened = _open_decisions(project, c)
        stage = disp.get("stage")
        if opened:
            out.update(step=4, holder="研究员", decisions=opened,
                       todo="到看板「待我处理」拍板 %s：%s和 Codex 的说法并排，选一个" % ("、".join(opened), author))
        elif stage in ("awaiting_plan", "changes_requested") or (disp.get("mode") == "mainline"):
            out.update(step=4, holder=LOCAL, send_to=LOCAL, todo="对 Codex 说一句，让它把终审后的方案整理送审",
                       message="%s 已终审。请用 rh consult draft %s 起草方案，保留%s的原话，补齐技术细节和取证后用 rh task plan 送审，"
                               "然后告诉我去看板批准。" % (cid, cid, author))
        elif stage == "plan_ready":
            out.update(step=5, holder="研究员", todo="到看板审阅 %s 的方案，勾选要做的实验后批准" % c["task"])
        elif stage == "approved" and task.get("status") not in ("review", "done"):
            out.update(step=6, holder=LOCAL, todo="Codex 按批准的实验执行。跑完后说“收获 %s”" % c["task"],
                       message="按 %s 已批准的实验执行，逐项登记、运行和复盘。全部结束后告诉我，并生成收获提示词（rh consult build %s --results）。"
                               % (c["task"], c["task"]))
        else:
            out.update(step=6, holder="", todo="本轮已结束。需要复盘时说“收获 %s”" % c["task"])
    return out


def _last(project: Path, c: Dict[str, Any], prefix: str) -> str:
    pd = consult.find(project, c["id"])
    files = sorted(pd.glob(prefix + "-*.md"), key=lambda p: int(p.stem.split("-")[1]))
    return files[-1].name if files else "PROMPT.md"


def all_batons(project: Path, rows: Optional[List[Dict[str, Any]]] = None) -> Dict[str, Dict[str, Any]]:
    rows = consult.list_consults(project) if rows is None else rows
    out = {}
    for c in rows:
        try:
            out[c["id"]] = baton(project, c["id"], rows)
        except (RHError, OSError):
            continue
    return out


def active(project: Path, rows: Optional[List[Dict[str, Any]]] = None) -> List[Dict[str, Any]]:
    return [b for b in all_batons(project, rows).values() if b.get("holder")]


def render(b: Dict[str, Any], full: bool = True) -> str:
    steps = " → ".join(("【%s】" % s) if i == b.get("step") else s for i, s in enumerate(b["steps"]))
    L = ["%s　%s　执笔：%s" % (b["id"], "收获与小结" if b["mode"] == "results" else "出方案", b["author"]), "  " + steps,
         "  现在：" + b["todo"]]
    if b.get("send_to") and b.get("message"):
        if full:
            L += ["", "──── 复制下面这段，发给 %s ────" % b["send_to"], b["message"], "──── 到此为止 ────"]
            if b.get("short"):
                L += ["", "（%s 已导入过仓库时，也可以只发这句）" % b["send_to"], b["short"]]
        else:
            L.append("  要转发的完整内容：rh relay %s" % b["id"])
    if b.get("then"):
        L += ["", "拿到回复后，对 Codex 说：", b["then"]]
    if b.get("send_to") == b["author"] and full:
        others = [k for k in consult.CHANNELS if k != b["channel"]]
        L += ["", "想换人执笔（例如 Agy 额度用完）：rh relay %s --to %s" % (b["id"], "|".join(others))]
    return "\n".join(L)


class _Parser(argparse.ArgumentParser):
    """rh relay [ID] [--to …] [--json] | rh relay author gemini|claude|agy"""

    def parse_args(self, args=None, namespace=None):  # type: ignore[override]
        args = list(args or [])
        if args[:1] == ["author"]:
            a = argparse.ArgumentParser(prog="rh relay author",
                                        description="默认执笔方：gemini（网页版，默认）、claude（云端）或 agy（本机，额度有限）")
            a.add_argument("channel", choices=sorted(consult.CHANNELS))
            ns = a.parse_args(args[1:])
            ns.action = "author"
            return ns
        ns = super().parse_args(args, namespace)
        ns.action = "show"
        return ns


def build_parser() -> argparse.ArgumentParser:
    p = _Parser(prog="rh relay", description="接力进度：现在轮到谁、研究员要转发的原话。"
                "设定默认执笔方：rh relay author gemini|claude|agy")
    p.add_argument("id", nargs="?", default="", help="接力包编号，如 C003；不写则列出所有进行中的")
    p.add_argument("--to", choices=sorted(consult.CHANNELS), help="把这个包改交给另一位执笔方（只在等执笔方时可用）")
    p.add_argument("--json", action="store_true")
    return p


def main(argv: Optional[List[str]] = None) -> int:
    args = build_parser().parse_args(list(argv or []))
    project = find_project()
    if args.action == "author":
        consult.set_default_channel(project, args.channel)
        print("以后默认由 %s 执笔。单次可用 rh consult build T… --to gemini|claude|agy 改，"
              "已发出的包用 rh relay C… --to … 换人。" % consult.CHANNELS[args.channel])
        return 0
    if args.to and not args.id:
        raise RHError("--to 要跟接力包编号，例如 rh relay C003 --to gemini；改默认执笔方用 rh relay author")
    if args.id:
        if args.to:
            consult.reroute(project, args.id, args.to)
        b = baton(project, args.id)
        print(json.dumps(b, ensure_ascii=False, indent=2) if args.json else render(b))
        return 0
    rows = active(project)
    if args.json:
        print(json.dumps({"author": consult.default_channel(project), "active": rows}, ensure_ascii=False, indent=2))
        return 0
    print("默认执笔：%s" % consult.CHANNELS[consult.default_channel(project)])
    reminder = hub.stale(project)
    if reminder:
        print("⚠ " + reminder)
    print("\n\n".join(render(b, full=False) for b in rows) or "没有进行中的接力。研究员说“设计一轮”或“收获 T…”时开始。")
    return 0
