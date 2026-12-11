---
name: workspace-init
description: Start or resume a research project with research-harness. Use when entering any research folder (empty or messy), when asked "where are we / what next", or before any other research skill. Creates or adopts the project structure, writes AGENTS.md/GEMINI.md/CLAUDE.md rules, fills the charter (≤2 research questions), and prints the current stage via `rh status`.
---

# workspace-init：开工 / 接管 / 续接

> 所有其它 Skill 的前提。目标：任何文件夹（空的、或已经乱成一团的）在 10 分钟内变成一个
> **可追溯**的课题：每个实验、现象、假设、决策都有编号和出处。

## 0. 先判断处境

```bash
rh --version          # 不可用 → 让人类按 README 安装（tools/install.sh），不要自己拼路径
rh status             # 已是课题 → 直接看“下一步”，跳到第 4 节
```

`rh status` 报 “not inside a research project” 才继续第 1 节。

## 1. 初始化（空目录或已有内容的目录都用同一个命令）

```bash
rh init --title "<课题短名>"
```

- 空目录：直接生成 `research/ experiments/ src/ configs/ scripts/ baselines/ scratch/`、
  `AGENTS.md`/`GEMINI.md`/`CLAUDE.md` 受管区块、`research/project.md`、`research/shared.md`。
- **已有内容**：只扫描、不移动，生成 `research/ADOPTION_PLAN.md`（move / register / import / review 四类）。
  把计划摘要讲给人类听，重点说明：
  - `register`：权重、数据——**永不移动、永不删除**，只登记；
  - `import`：旧的运行输出 → 登记为 `legacy` 实验（之后能在看板里看到）；
  - `review`：根目录代码、嵌套仓库 → 不自动移动（会破坏 import），交给 Sol 的整理任务。
- 人类确认后**由人类在终端**执行：`rh init --apply-plan`（可撤销：`rh init --undo-adoption`）。
  你不能代替人类执行 apply（非交互环境会被拒绝，这是设计）。

## 2. 填写课题章程 `research/project.md`

和人类一起把 frontmatter 填完整（不要替人类编造）：

| 字段 | 要求 |
|---|---|
| `task` | 一句话任务，例如“CT 肝脏小病灶（<5mm）分割” |
| `research_questions` | **1–2 条**可证伪的问题。超过 2 条说明还没想清楚——帮人类收敛，而不是全部保留 |
| `target_venues` / `floor_venue` | 冲刺与保底 |
| `contribution_type` | method / dataset / benchmark / analysis |
| `datasets` / `metrics` | 写清版本与口径（如 Dice 按病例平均还是按体素） |
| `compute` / `constraints` | GPU 数量与时长上限、隐私/伦理约束 |
| `metric_directions`（可选） | 例如 `{hd95: lower}`，看板据此判断变好/变差 |
| `jargon`（可选） | 本领域术语列表，跨域检索时会提醒你去掉它们 |

完成后：`rh gate charter` 必须 PASS。

## 3. 写共享共识 `research/shared.md`

只写**经人类认可**的稳定结论（≤150 行）：数据口径、评测协议、已锁定的 Baseline、禁区。
过程性内容写进任务日志或记录，不要往 shared.md 堆。

## 4. 续接（每次开工都做）

```bash
rh status                     # 阶段、阻塞决策、进行中任务、运行中实验、复盘债
rh check                      # 根目录杂物、坏记录、丢失运行、checkpoint 被 git 跟踪……
rh dash                       # 可选：只读看板（远程服务器用 ssh -L 8765:127.0.0.1:8765）
```

然后**按 `rh status` 给出的下一步**选择 Skill：

| 阶段 | Skill |
|---|---|
| 课题章程 | 本 Skill 第 2 节 |
| 强 Baseline 复现 | `baseline-scout` → `baseline-audit` |
| 系统性失败诊断 | `diagnose-failures` |
| 假设被探针支持 | `probe-loop` |
| Idea 通过门禁 | `lit-scout` →（撞车时 `collision-rescue`）→ `idea-gate` |
| 方法学闭环 | `method-design` |
| 主实验与消融 | `exp-ledger` |

## 5. 角色分工与双向调度（支持 Agy 计划→Codex 执行，也支持 Codex 计划→Agy 执行）

- 你在 **agy** 里：
  - 做全局计划、深挖 Idea、方法学设计与写 Spec 用 Carbon（`agy_brain`）；干日常主力活与代码落地用 Neon（`agy_coder`）；简单但大量重复耗额度的批量整理用 Hydrogen（`agy_worker`）。
  - 需要冷酷审稿/审计时：`rh call codex --tier codex_critic --purpose review …`；写好计划交给 Codex 执行时建 `--owner codex_coder` 的任务（第 6 节）。
- 你在 **codex** 里：
  - 默认是 Sol（`codex_coder`，落地代码与实验）或 Astra（`codex_critic`，只读审稿与严谨规划）。
  - 需要发散/跨领域抽象/做科研规划时：`rh call agy --tier agy_brain …`；若由 Codex 制定了计划想交给 Agy 执行，建 `--owner agy_coder` 的任务，批准后调 `rh call agy --tier agy_coder --task T00x --write --purpose implement …`。
- 每次跨端调用都会在 `.research/handoffs/` 留档；不要直接拼 `agy`/`codex` 命令。

## 6. 任务 Spec：把意图变成无歧义的执行单（双向通用）

```bash
rh task new --title "实现 X" --owner codex_coder --write-scope "src/,scripts/" --accept "单测通过；EXP 登记"
```

（若由 Codex 做计划交给 Agy 执行，把 `--owner` 设为 `agy_coder` 即可。）
然后编辑 `research/tasks/T00x-*.md` 的各节：目标、锁定参数（不许动的超参/分辨率/预处理/评测口径）、
允许修改范围、禁止事项、验收标准。**人类**在独立终端执行 `rh task approve T00x` 后，执行方才能运行
`rh call codex --tier codex_coder --task T00x --write --purpose implement --prompt "按 T00x 执行"`（或对 `agy` 调 `--tier agy_coder`）。

## 7. 必须停下来问人类（`rh decide new --title … --question … --option A --option B --recommend A`）

选择/更换主 Baseline；改数据划分、评测协议或指标口径；对 Baseline 做非纯工程改动；
Idea 的 PURSUE/ABANDON；方向 Pivot；单次 > 1 天 GPU 的实验；任何不可逆操作。

## 完成标准

- [ ] `rh status` 能正常输出；`rh check` 无 error
- [ ] `rh gate charter` PASS（任务、1–2 个研究问题、目标会议、数据、指标）
- [ ] 若接管旧目录：ADOPTION_PLAN 已被人类审阅并 apply（或明确决定暂不整理）

更多：`references/adoption.md`（接管乱目录的分类规则与回滚）。
