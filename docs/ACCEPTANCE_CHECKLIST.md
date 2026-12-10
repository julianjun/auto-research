# 验收清单（Linux 服务器实机）

云端沙箱里所有外部 CLI 都是 mock 测试过的；以下步骤在你的服务器上用真实的 `agy` / `codex` 逐项确认。
每一步写了“应当看到”的结果；不符合时把输出贴给 Agent 或开 issue。

约定：仓库在 `~/research-harness`，验收用的临时课题在 `~/rh-accept`。

## 0. 环境

- [ ] `python3 --version` ≥ 3.9
- [ ] `agy --version`、`codex --version` 均可运行，且已登录（codex ≥ 0.154.0）
- [ ] `cd ~/research-harness && git branch --show-current` 显示 `claude/keen-goodall-jfl1z4`

## 1. 单元测试（不调用真实模型）

```bash
cd ~/research-harness && python3 -m unittest discover -s tests -t .
```

- [ ] 最后一行是 `OK`（100 余个测试，约 20 秒）

## 2. 安装

```bash
mkdir -p ~/rh-accept && cd ~/rh-accept && bash ~/research-harness/tools/install.sh --target all --scope project
```

- [ ] `~/rh-accept/.agents/skills/` 和 `~/rh-accept/.claude/skills/` 下各有 12 个指向仓库的软链
- [ ] `~/.local/bin/rh` 存在；`which rh` 能找到（否则按提示把 `~/.local/bin` 加入 PATH）
- [ ] `~/.gemini/config/agents/rh-readonly.md` 存在
- [ ] 再运行一次安装：全部显示 `=`（幂等），没有新增或冲突
- [ ] 在 `.agents/skills/` 里先手动建一个同名目录再安装：该目录**未被改动**，安装报告冲突、退出码 1

## 3. doctor

```bash
cd ~/rh-accept && rh doctor
```

- [ ] 没有 ❌；`[cli]` 显示 agy 传输方式（stream-json 或 print-json）与 codex 版本
- [ ] `[skills]` 显示 12/12 指向本仓库
- [ ] `[dashboard]` 自检 ok

```bash
rh doctor --live
```

- [ ] 4 个档位都是 ✅，显示实际使用的模型 ID
- [ ] 若某档位模型不可用：设置 `RH_TIER_<档位>_MODEL` 后重跑，直到全部通过；把最终模型 ID 写进 `config/models.yaml`
- [ ] `rh doctor --net`：arXiv / OpenAlex 至少两项可用

## 4. 课题初始化与接管

```bash
cd ~/rh-accept && rh init --title accept-test && rh status
```

- [ ] 生成 `research/ experiments/ src/ configs/ scripts/ baselines/ scratch/` 与 AGENTS.md / GEMINI.md / CLAUDE.md 受管区块
- [ ] `rh status` 显示阶段列表，下一步指向补全 `research/project.md`

接管乱目录：复制一个旧课题（或造几个散落的 `.py`、`.log`、`.png`、`ckpt.pth`）到 `~/rh-messy`：

```bash
cd ~/rh-messy && rh init --title messy
```

- [ ] 只生成 `research/ADOPTION_PLAN.md`，没有移动任何文件
- [ ] 在终端执行 `rh init --apply-plan`：按计划移动笔记/图片/日志；`ckpt.pth` 等权重**原地不动**、只登记
- [ ] `rh init --undo-adoption` 能恢复原状
- [ ] 让 Agent 代为执行 `rh init --apply-plan`（非交互）：被拒绝

## 5. 跨端调用与 Read-Only First

```bash
cd ~/rh-accept && rh call codex --tier codex_critic --purpose review --prompt "列出本目录结构中的风险点"
```

- [ ] 输出 `[handoff …] … access=read-only status=ok`，`.research/handoffs/<id>/` 下有 request.md / response.md / meta.json
- [ ] `rh call codex --tier codex_critic --write --prompt x` 被拒绝（审稿档位禁止写）
- [ ] `rh call codex --tier codex_coder --purpose debug --write --prompt x` 被拒绝（排查类必须先只读）

```bash
rh call agy --tier agy_brain --purpose consult --prompt "用三句话说明本课题的研究问题还缺什么"
```

- [ ] 成功；`meta.json` 的 `argv` 中包含 `--agent rh-readonly`（或在未安装档案时 `--mode plan`）
- [ ] `changed_files` 为空

写权限流程：

```bash
rh task new --title "写一个 hello 脚本" --owner codex_coder --write-scope "scratch/" --accept "scratch/hello.py 打印 hello"
```

- [ ] 未批准时 `rh call codex --tier codex_coder --task T001 --write --purpose implement --prompt "按任务实现"` 被拒绝
- [ ] 在终端 `rh task approve T001` 后再调用：成功，`scratch/hello.py` 生成，`scope_violations` 为空
- [ ] 把任务的 `write_scope` 改大（`rh task set T001 --add write_scope=src/`）后再调用：被拒绝，需重新批准

## 6. 实验账本

```bash
rh exp start --title "账本验收" --kind other --purpose "验证账本能记录指标" \
  -- python3 -c "import json,os; json.dump({'overall': {'acc': 0.9}}, open(os.environ['RH_EXP_DIR'] + '/metrics.json', 'w'))"
```

- [ ] 状态 `succeeded`，`rh exp show EXP-001` 显示 acc=0.9、git 信息、命令
- [ ] `rh status` 出现“复盘债”；`rh exp close EXP-001 --verdict n/a --conclusion "账本记录指标正常"` 后消失
- [ ] `rh exp start --detach … -- sleep 600` 后 `kill` 掉该进程：`rh exp refresh` 显示 `lost` 或 `failed`，而不是一直 running
- [ ] `rh exp compare EXP-001 EXP-002` 先列出生效参数差异

## 7. 文献

```bash
rh lit search --route same-track -q "medical image segmentation small lesion" --since 2022
rh lit search --route failure -q "segmentation fails on small objects after downsampling"
rh lit search --route cross-domain --abstraction "强噪声中估计稀疏极小支撑集的位置" -q "sparse support recovery low SNR"
rh lit check
```

- [ ] 三次检索各生成 `research/lit/L00x-*/`；`rh lit check` 三条路线都通过
- [ ] `rh lit verify --title "Single Image Haze Removal Using Dark Channel Prior"` → verified
- [ ] `rh lit verify --title "Quantum Hypergraph Diffusion for Lesion Segmentation in Martian Soil"`（虚构）→ unverified 或 verify_pending，**不是** verified

## 8. 门禁

- [ ] 写一个没有对齐表的 Baseline：`rh gate baseline foo` FAIL，并说明缺什么
- [ ] 建一个只有 OBS、没有 supported H 的 Idea 并设为 PURSUE：`rh gate idea I001` FAIL
- [ ] `rh gate ledger` 能列出复盘债与丢失运行

## 9. 看板

```bash
rh dash --port 8765
```

- [ ] 在你自己的电脑执行 `ssh -L 8765:127.0.0.1:8765 <服务器>`，浏览器打开 `http://127.0.0.1:8765`
- [ ] 五个标签页都能打开；实验矩阵中能看到 EXP-001；文献页能看到检索日志
- [ ] `curl -X POST http://127.0.0.1:8765/api/summary` 返回 405（只读）

## 10. Skill 被 Agent 发现

- [ ] 在 `~/rh-accept` 启动 `agy`，查看技能列表（`/skills`）：能看到 12 个 Skill
- [ ] 在 `~/rh-accept` 启动 `codex`，查看技能列表：能看到 12 个 Skill
- [ ] 对 agy 说“开工”：它先运行 `rh status` 并按 `workspace-init` 引导你补全 project.md

## 11. 卸载

```bash
cd ~/rh-accept && bash ~/research-harness/tools/install.sh --scope project --uninstall
```

- [ ] 12 个软链与清单被删除；你自己建的同名目录、其它 Skill 都还在
- [ ] `bash ~/research-harness/tools/install.sh --scope global --uninstall` 删除 `~/.local/bin/rh` 与 agy 档案
