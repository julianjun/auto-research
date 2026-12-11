# Research Harness（rh）

> **强 Baseline 复现 → 系统性失败诊断 → 最小探针 → 证据锚定的 Idea → 递进式方法设计**
> 让 Antigravity（Carbon / Neon / Hydrogen）与 Codex（最新 Astra / Sol）在同一个课题目录里双向调度、各司其职、互相制衡，
> 既支持 **Agy 做计划 → Codex 执行**（主力模式），也支持 **Codex 做计划 → Agy 执行**；关键节点由人类拍板。

适用：Linux 服务器上的 **Antigravity CLI（`agy`）+ Codex CLI**（Claude Code 也可用）。
任何课题、任何目录（空的、或已经乱成一团的）都能接入。只依赖 Python ≥ 3.9 标准库。

---

## 它解决什么问题

| 你担心的事 | 本项目的做法 |
|---|---|
| 项目乱成一团，文件到处堆 | `rh init` 接管目录：只扫描、生成整理计划，人类确认后才移动；权重/数据永不移动、永不删除，可一键撤销 |
| 实验做过就忘，结论找不到 | 实验账本 `rh exp`：`--purpose` 必填，跑完必须 `close` 写结论，否则形成“复盘债”并在看板置顶 |
| 研究链路断了，忘了提过什么假设 | 现象 OBS → 假设 H → 探针 EXP → Idea I → 方法，全部编号互链；`rh trail I001` 一键打印证据链 |
| AI 的 Idea 华而不实 / 平庸 | Idea 必须锚定已诊断的系统性失败和被探针支持的假设；Astra 按固定量表审稿；`rh gate idea` 检查缝合与套壳 |
| Baseline 被压低、配置漂移造成假痛点 | `baseline-audit`：论文声明 / 官方默认 / 实际生效三列对齐表，未通过 `rh gate baseline` 不得用于诊断和对比 |
| AI 搜文献偷懒、漏掉跨领域论文 | 三路检索（同赛道 / 失败现象 / 去术语化跨域抽象）全部留日志；覆盖不够，Idea 不能判 PURSUE |
| AI 编造论文、编造结果 | `rh lit verify` 多源核验；看板与记录只显示实际运行产生的数据 |
| 两个 AI 吵个没完 | 事实性分歧最多 2 轮，之后 `rh referee` 生成最小可证伪实验，让实验裁判 |
| AI 擅自改代码、越界 | Read-Only First：排查/审稿类调用强制只读；写代码需要人类在终端批准的任务和写入范围，越界改动会被检出 |

## 工作流与分工

```
            人类：选题、拍板（Baseline 选择 / 适配确认 / PURSUE / Pivot / 大算力）、批准任务
                 │
 workspace-init ─┼─▶ baseline-scout ─▶ baseline-audit ─▶ diagnose-failures ─▶ probe-loop ─▶ idea-gate ─▶ method-design
                 │        (SCOUT.md)    (对齐表+复现)       (切片→OBS→H)        (探针→H 支持)   (Neon×Astra)   (递进模块+消融)
                 │                                                                              │
 横向贯穿：exp-ledger（实验账本） · lit-scout（三路检索） · method-cards（方法卡） · deep-research-pack · collision-rescue（撞车救援）
```

| 角色 | CLI · 档位（默认 effort） | 负责 | 不做 |
|---|---|---|---|
| **Carbon** | agy · `agy_brain` (`medium`) | 科研大脑、全局计划、诊断深挖、跨领域抽象、方法设计、写无歧义任务 Spec | 不直接大改代码 |
| **Neon** | agy · `agy_coder` (`high`) | Agy 日常主力干活档：常规分析，或按 Codex/Carbon 批准的 Spec 落地代码 | 无批准任务不写业务代码 |
| **Hydrogen** | agy · `agy_worker` (`xhigh`) | 简单重复、大批量耗额度工兵（方法卡片草稿、长日志摘要、归档） | 不做研究方向判断 |
| **Astra** | codex · `codex_critic` (最新 · `xhigh`) | 冷酷只读审稿、配置对齐审计、根因分析、Claim 审计；或只读起草严谨计划 | **永远不改文件** |
| **Sol** | codex · `codex_coder` (最新 · `xhigh`) | 核心代码与实验执行主力（按 Spec 落地）；也可起草工程任务派给 `agy_coder` | 不擅自改超参 / 预处理 / 评测协议 |
| **你** | 独立终端 | `rh task approve`、`rh decide resolve`、`rh init --apply-plan` | — |

> 审批与拍板命令只能由人类在独立终端执行，AI Agent 在自身伪终端（PTY）或非交互环境调用均会被自动识别并拦截。

## 安装（Linux 服务器）

前置：Python ≥ 3.9、git；`agy` 与 `codex` 已安装并登录（codex ≥ 0.154.0，本项目只用 `codex exec`，不用已移除的 `codex mcp-server`）。

```bash
git clone https://github.com/julianjun/auto-research.git ~/research-harness
```

```bash
cd ~/research-harness && git checkout claude/keen-goodall-jfl1z4
```

推荐**项目级**安装（每个课题一份软链，避免和其它技能包冲突）：

```bash
cd ~/my-project && bash ~/research-harness/tools/install.sh --target all --scope project
```

- `.agents/skills/<skill>`（Codex 与 agy 共用）、`.claude/skills/<skill>` → 指向本仓库的 12 个 Skill（扁平软链）；
- `~/.local/bin/rh` → `bin/rh`；`~/.gemini/config/agents/rh-readonly.md`（agy 的只读 agent 档案）；
- 每个链接都记入清单 `.research-harness.tsv`；**同名的已有文件一律不动**（报冲突，由你处理）。

也可全局安装（`--scope global`：`~/.agents/skills`、`~/.claude/skills`、`~/.gemini/config/skills`）。
不要同时做全局和项目级安装，Codex 会显示两份同名 Skill。卸载只删除清单中仍指向本仓库的链接：

```bash
bash ~/research-harness/tools/install.sh --scope project --uninstall
```

更新：`cd ~/research-harness && git pull`（软链安装无需重装）。

## 验收自检

```bash
rh doctor
```

```bash
rh doctor --live
```

```bash
cd ~/research-harness && python3 -m unittest discover -s tests -t .
```

- `rh doctor`：离线检查 Python、模型档位、agy/codex 版本与参数能力、只读 agent 档案、Skill 软链健康、看板端口；
- `rh doctor --live`：每个档位做一次真实的只读握手，确认模型 ID 可用、调用期间没有任何文件改动；
- `rh doctor --net`：探测 arXiv / OpenAlex / Semantic Scholar / DBLP / OpenReview / CrossRef 可达性。

完整的逐项验收步骤见 [`docs/ACCEPTANCE_CHECKLIST.md`](docs/ACCEPTANCE_CHECKLIST.md)。

## 快速开始

```bash
cd ~/my-project && rh init --title "small-lesion-seg"
```

- 空目录：直接生成结构；**已有内容**：只生成 `research/ADOPTION_PLAN.md`，你看过后在终端执行 `rh init --apply-plan`（可 `--undo-adoption` 撤销）。
- 然后在 agy 或 codex 里说“开工”，Agent 会按 `workspace-init` Skill 先运行 `rh status`，告诉你当前阶段和下一步。

常用命令：

| 命令 | 作用 |
|---|---|
| `rh status` | 当前阶段、阻塞决策、进行中的任务、复盘债、下一步 |
| `rh check` | 目录卫生与记录一致性 |
| `rh gate charter\|baseline <名>\|idea <I>\|method\|ledger` | 门禁检查 |
| `rh obs\|hyp\|idea\|decide\|task new/list/show/set` | 研究记录 |
| `rh exp new/start/run/close/compare/list` | 实验账本 |
| `rh trail <ID>` | 证据链 |
| `rh call agy\|codex --tier … --prompt …` | 跨端调用（留档于 `.research/handoffs/`） |
| `rh referee --question … --claim-a … --claim-b …` | 分歧 → 裁判实验 |
| `rh lit search/pick/check/verify` | 三路检索与核验 |
| `rh cards add/search/link` · `rh drpack build/ingest` | 方法卡片库 · Deep Research 任务包 |
| `rh dash` | 只读看板 |

## 看板

```bash
rh dash --port 8765
```

只监听 127.0.0.1。在自己电脑上建立端口转发后浏览器打开 `http://127.0.0.1:8765`：

```bash
ssh -L 8765:127.0.0.1:8765 <服务器>
```

总览（待你处理的决策/审批/越界/丢失运行/复盘债置顶）· 实验矩阵（指标、切片、相对基线的涨跌）· 研究链路 · 协作与交接 · 文献。

## 12 个 Skill

| Skill | 什么时候用 |
|---|---|
| `workspace-init` | 进入任何课题目录、问“到哪了 / 下一步”时 |
| `baseline-scout` | 选 2–3 个强 Baseline（不同方法家族） |
| `baseline-audit` | 复现 Baseline，三列配置对齐表，`rh gate baseline` |
| `diagnose-failures` | 逐样本切片诊断、看坏例、追问隐含假设 → OBS / H |
| `probe-loop` | 用最便宜的探针验证假设：假设 → 观察 → 归因 → 下一轮 |
| `lit-scout` | 三路检索、筛选、核验 |
| `method-cards` | 把论文拆成可复用的方法卡（痛点、假设、机制、失效条件） |
| `deep-research-pack` | 生成给 Deep Research 的任务包，并核验吸收其报告 |
| `idea-gate` | Neon 提 1–3 个 Idea × Astra 量表审稿 → 人类拍板 |
| `collision-rescue` | 疑似撞车：核验、证据覆盖矩阵、救援路线 |
| `method-design` | 递进式模块、闭环图、损失性质、减法消融计划 |
| `exp-ledger` | 所有实验的登记、运行、对比、复盘 |

每个 `SKILL.md` 只写流程和判据（约 60–110 行），清单、量表与模板放在各自的 `references/`，分析脚本放在 `scripts/`。

## 模型档位

Skill 里只出现档位名，具体模型 ID 只在 [`config/models.yaml`](config/models.yaml) 或环境变量中：

| 档位 | 默认模型寻优 | effort |
|---|---|---|
| `agy_brain` | `model: auto`，按 `agy models` 匹配最新 Carbon | medium |
| `agy_coder` | `model: auto`，按 `agy models` 匹配最新 Neon | high |
| `agy_worker` | `model: auto`，按 `agy models` 匹配最新 Hydrogen（代理地区受限时自动回退 Neon） | xhigh |
| `codex_critic` | `model: auto`，按 `$CODEX_HOME` 自动匹配最新 Astra | xhigh |
| `codex_coder` | `model: auto`，按 `$CODEX_HOME` 自动匹配最新 Sol | xhigh |

覆盖顺序：命令行 `--model/--effort` > `RH_TIER_<档位>_MODEL` / `RH_TIER_<档位>_EFFORT` > 课题 `.research/models.yaml` > 仓库配置。
Codex 默认从本机模型目录选取各系列的最新版本。若 `rh doctor` 提示找不到匹配项，可先更新 Codex 的模型列表，或显式覆盖对应档位，例如 `export RH_TIER_CODEX_CRITIC_MODEL=<你的模型 ID>`。用 `rh doctor --live` 验证实际调用。

## 文献检索与隐私

- 默认数据源：arXiv、OpenAlex、Semantic Scholar、OpenReview（DBLP、CrossRef 可用 `--sources` 加上）。
- 可选环境变量：`S2_API_KEY`、`OPENALEX_API_KEY`；`RH_CONTACT_EMAIL`（只有你设置时才会作为 mailto 发给 OpenAlex / CrossRef）。
- 核验结果分三类：`verified` / `unverified`（确定不存在或不符，不得引用）/ `verify_pending`（被限流或拒绝，不等于假）。

## 其它环境变量

| 变量 | 作用 |
|---|---|
| `RH_AGY_BIN` / `RH_CODEX_BIN` | CLI 路径 |
| `RH_CARDS_HOME` | 方法卡片库位置（默认 `~/.research-cards`，跨课题共享） |
| `RH_DASH_PORT` | 看板端口 |
| `RH_TOP_VENUES` | 追加顶会/顶刊识别规则 |
| `RH_AGY_AGENTS_DIR`、`RH_*_SKILLS_DIR` | 非默认的 agy agent / Skill 目录 |

## 仓库结构

```
bin/rh                      # CLI 启动器
rh/                         # 核心（标准库）：记录、账本、门禁、桥接、文献、卡片、看板、doctor
config/models.yaml          # 逻辑档位
skills/<12 个>/             # SKILL.md + references/ + scripts/
scripts/bridges/call_agy.py, call_codex.py, scripts/doctor.py, scripts/exp_ledger.py
agents/antigravity/rh-readonly.md     # agy 只读 agent 档案
mcp-servers/rh-bridge/      # 可选 MCP 封装（Claude Code 插件使用）
.claude-plugin/  .codex-plugin/  .agents/plugins/   # 插件清单
tools/install.sh            # 安装 / 卸载
tests/                      # unittest，外部 CLI 全部用 mock
docs/ARCHITECTURE.md  docs/ACCEPTANCE_CHECKLIST.md
```

## 已知限制

- agy 的命令行参数仍在演进：本项目在调用前探测 `agy --help`，并允许在 `models.yaml` 中固定 `readonly_args` / `write_args`。首次使用请跑 `rh doctor --live`。
- 插件清单（`.claude-plugin`、`.codex-plugin`、`.agents/plugins`）按公开文档编写；**推荐用 `tools/install.sh` 安装**，插件方式作为补充。
- 门禁只能检查“结构与证据是否齐全”，不能替代你对科学问题本身的判断。

## 致谢

- 工程参考：[ARIS（Auto-claude-code-research-in-sleep）](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) 的插件封装、`codex exec` 桥接、扁平软链安装与反幻觉核验思路。本项目代码为重新实现。
- 方法论参考：公开的顶会经验复盘（强 Baseline 复现、从系统性失败出发、先验证假设再设计方法、做减法），
  以及 nnU-Net Revisited（MICCAI 2024）对医学分割验证缺陷的系统分析。

## 许可

MIT，见 [LICENSE](LICENSE)。
