---
name: deep-research-pack
description: Prepare a self-contained brief for an external deep-research tool (ChatGPT/Gemini Deep Research) from the project's diagnosed failures, hypotheses and known papers, then ingest the returned report with automatic citation verification (`rh drpack build|ingest`). Use when the literature space is large or cross-domain, or before committing to an idea, to get a broad survey without trusting hallucinated references.
---

# deep-research-pack：外包广度，自己把关真伪

> 深度调研工具擅长“广”，但会编造论文。本 Skill 让它在**我们的证据**上工作（真实的失败现象与假设），
> 并且回来的每一条引用都先核验、再入库。

## 何时用

- 三路检索后仍觉得跨域路线覆盖不足；
- 准备 PURSUE 一个 Idea 前，想做一次“有没有完全等价工作”的大范围排查；
- 进入新子领域，需要快速了解版图。

不要在还没有任何 OBS/H 时用——没有证据的调研只能得到泛泛综述。

## 1. 生成 Brief

```bash
rh drpack build --topic "小病灶分割的下采样失效" --obs OBS-002 --hyp H003 --idea I002 \
  --question "是否已有工作在编码器下采样前保留小结构信息？" --since 2019
```

生成 `research/lit/deep_research/DR-00x-*/DEEP_RESEARCH_BRIEF.md`，包含：
课题背景、系统性失败（OBS）、当前假设（H）、候选 Idea、**我们已读过的论文（避免重复）**、
三路线检索要求（含去术语化抽象）、硬性规则（不得编造、区分原文与推断）、
以及机器可读的输出契约（报告末尾一个 ```jsonl 论文列表）。

由 Neon 审一遍 Brief（问题是否尖锐、抽象是否去术语化），然后交给人类粘贴到深度调研工具。

## 2. 吸收报告

把工具返回的完整报告保存为 Markdown（例如 `scratch/dr_report.md`），然后：

```bash
rh drpack ingest DR-001 --report scratch/dr_report.md
```

- 抽取 ```jsonl 论文列表 → 逐篇 `verify`（arXiv / DOI / 标题匹配）；
- **只为 verified 的论文**生成方法卡片草稿并关联到课题（推断性字段带“待读原文确认”前缀）；
- `SUSPECTS.md` 列出 unverified（极可能幻觉）与 verify_pending（网络原因）以及年份/会议不符的条目；
- 报告原文存档为 `report.md`。

报告里没有 jsonl 列表 → ingest 会失败并提示；回到工具要求它按 Brief 第 9 节补上。

## 3. 消化（这一步不能省）

1. 人类或 Neon 阅读报告中“对我们最有启发的 5 篇”，对照原文核实其机制描述；
2. 有价值的跨域机制 → `rh cards fill` 改写卡片；可能撞车的论文 → 进入 `collision-rescue`；
3. 报告提出的新现象解释 → 写成新的假设 `rh hyp new … --motivated-by CARD:<slug>`，交给 `probe-loop` 验证；
4. 不要把报告结论直接写进 `shared.md`：它是线索，不是证据。

## 完成标准

- [ ] `SUSPECTS.md` 中的 unverified 条目没有进入任何记录或论文草稿
- [ ] 至少把报告中最相关的论文读成 `complete` 卡片
- [ ] 新线索已转为 H 或进入 collision-rescue，并在 DR 目录的 meta.json 状态为 ingested
