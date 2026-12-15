# 在云端接手 hema-project

**[看板全文](snapshot/BOARD.md)** · [主线、方案和实验附件](snapshot/README.md) · [首轮结果解读](snapshot/materials/dense-fm-plan/results.md) · [研究员笔记](snapshot/context/notes.json) · [协作要求](AGENTS.md)

主线保留研究员最初的提问和各个子问题。标为“只保留问题”的轮次仍可用来理解研究范围，相应的旧方案、结果和批准均已退出活动记录。

在 GitHub 直接打开 Markdown、JSON、CSV 和分差图即可查证。克隆后可使用同一套课题看板和文献检索。下面的命令在仓库根运行，只需 Linux、Python 3.9+ 和 Bash。进入本目录后也可把 `./bin/cloud` 换成 `python3 cloud.py`。

```bash
./bin/cloud
./bin/cloud size
./bin/cloud status
./bin/cloud task tree T031 --overview
./bin/cloud task story T026
./bin/cloud task show T027
./bin/cloud decide show D006
./bin/cloud exp show EXP-088
./bin/cloud exp compare EXP-088 EXP-092
./bin/cloud data Raabin
./bin/cloud papers "CLS token"
./bin/cloud cards search DinoBloom --top 5
./bin/cloud atlas search "patch pooling" --top 5
./bin/cloud dash --port 8765
```

只读看板监听本机回环地址，云端可用私有端口转发。启动看板或检索顶会论文时会在临时目录重建数据库，需要数秒。其他查询直接读小文件。退出进程时丢弃预览环境。看板不接本地写接口，也不继承服务器审批记录。

## 用 T027 复核一次

1. 读 [T026 的原始问题与轮次](snapshot/lines/T026.md)、[T027 的取证与反馈](snapshot/research/tasks/T027.md)、[D005](snapshot/research/decisions/D005.md) 和[评测协议](snapshot/materials/dense-fm-plan/protocol.md)。区分计划、已选项和完成项。
2. 打开 [EXP-088](snapshot/experiments/EXP-088/meta.json)。从 [paired.csv](snapshot/experiments/EXP-088/paired.csv) 筛出 `src=wb, dst=rb, shots=0, head=last, model=DinoBloom-B, ref=DINOv2-B`。核对 `mIoU` 差值及区间，再看同条件 5 张和反向迁移。分数用百分数，差值用百分点。
3. 对照 [分层结果](snapshot/experiments/EXP-088/strata.csv)、[逐类计数](snapshot/experiments/EXP-088/denominators.csv)、[逐种子得分](snapshot/experiments/EXP-088/seeds.csv) 和[计分实现](src/dense_probe/analysis.py)。`./bin/cloud check` 按前景类重算 mIoU 和 Dice、配对差值和读出变化的均值及样本标准差。汇总数据不足以重新检查每张图片、重采样区间或重新训练。
4. 桌面浏览器可直接打开 [交互结果页](snapshot/materials/dense-fm-plan/results.html)。仓库包含 6 张统计图，逐图错例、医学图片、掩膜、患者级索引、权重和特征留在服务器。

## 查资料和写交接

| 要了解的内容 | 入口 |
| --- | --- |
| 研究员在乎什么、如何协作 | [章程](snapshot/research/charter.md)、[约束](snapshot/research/CONSTRAINTS.md)、[共识](snapshot/research/shared.md)、[当前线索](snapshot/context/gradients.json) |
| 数据有什么、能解释到哪一层 | [原始来源与标注](snapshot/context/datasets.json)、[分组与同源核查](snapshot/context/data-checks.json)、[目录说明节选](snapshot/context/data-guide.md) |
| T027 的哪些样例出现分差，少样本用了哪些图 | [样例分数和数字索引](snapshot/experiments/EXP-088/examples.csv)、[少样本索引](snapshot/experiments/EXP-088/support.csv)、[原始划分核查](snapshot/materials/dense-fm-plan/split-evidence.json)。样例按条件选取，全体得分见 [scores.csv](snapshot/experiments/EXP-088/scores.csv) |
| 模型及使用条件 | [八份权重的大小、摘要和网格信息](snapshot/materials/dense-fm-plan/weights.json)、[主干加载代码](src/dense_probe/backbone.py)、[实验配置](configs/dense_probe/probe.json) |
| 论文读到了哪里 | [保留库](snapshot/research/lit/library.json)、[可质疑前提](snapshot/research/lit/DOUBTS.md)、[方法卡](snapshot/cards/)、[网页检索记录](snapshot/research/lit/web/)、[早期资料索引](misc/) |
| 查领域外方法与反例 | [筛选依据](snapshot/context/venue-audit/) 和 [顶会库清单](atlas/index.json)。`./bin/cloud atlas borrow --brief FILE` 可用[公开说明格式](../../../skills/venue-atlas/references/borrow.md)在入选名单中检索 |
| 从云端传回意见 | 把稿件放在 [review/](review/)，服务器拉取后即出现在 `research/cloud/`。涉及实验执行和批准时重新读服务器活动账本 |
| 被请来执笔方案或收获 | 先读[看板全文](snapshot/BOARD.md)，再读接力消息点名的 `snapshot/research/consult/C编号/PROMPT.md`，回复写进 `review/C编号-序号.md`（见 [review/README.md](review/README.md)） |

[派生裁图统计](snapshot/context/crop-registry.json)供估计规模，与原始发布、实际入选样本分开解释。数据核查基于上次导出时的文件，云端无法重新检查服务器原件。网页回答和检索记录可能含误引，按保留库中的核验、阅读深度和原文定位使用。顶会库保留可用标题、摘要、作者、出处、等级和核查记录，支持文本检索。向量模型和索引留在服务器。给执笔方的提示词带上全部约束和课题事实。快照包含公开数据的数字索引和选中样例的分数，原始数据、医学图像和权重留在服务器。[附件清单](snapshot/context/withheld.json)列出未导出原因。

## 服务器与云端同步

Gemini 单仓库最多 5,000 个文件、100 MB。提交前用 `./bin/cloud size` 查看整个分支的用量和最大文件。4,000 个文件或 80 MB 起提醒，超过上限会让 `rh hub push` 和 GitHub Actions 中的 `./bin/cloud check` 失败。完整克隆还会估算含历史的本地 Git 对象大小，便于发现反复提交大文件造成的增长。

同名、内容相同的附件只在研究实验下保存一份，准备任务的 `meta.json` 直接指向它。顶会库的 `methods_core` 通过 `paper_id` 共用论文信息，单独保留不同的值和空值。`./bin/cloud` 会在本地还原完整记录。修改导出时核对主线、附件路径和还原后的字段，避免生成重复二进制分片。

**代码双向通过 Git，实验记录由服务器向外导出。** 当前服务器的 `src`、`scripts`、`configs`、`misc` 分别指向本目录同名位置。修改这里会影响服务器下一次运行，旧实验中的源码指纹、实测参数和配置快照保留原值。训练脚本保留原服务器的 DL 环境、CUDA 和数据路径，复核命令无需这些依赖。技术文档中 `scratch/…` 引用的是本地路径，已选协议与报告在 [snapshot/materials/](snapshot/materials/)。没有复制临时目录或第三方软件环境。

云端改动合入后，在服务器框架仓库检查工作区，运行 `git pull --ff-only origin main`。如改动了技能、托管规则或看板，按[仓库更新说明](../../../README.md#把云端改动接回已安装的课题)刷新。

同步新的本地进展时，在服务器框架仓库执行以下命令。助手可以代办这些步骤。

```bash
./bin/cloud refresh --project "$HOME/home/hema-project"
./bin/cloud check
git status -sb
git diff --stat
```

让本地助手在接力节点和收工时自动刷新、检查并推送（推荐，只需在课题目录配置一次）：

```bash
rh hub setup --repo https://github.com/OWNER/REPO --checkout "$HOME/auto-research" --mirror packs/hematology-cell-fm/project/snapshot --paths packs/hematology-cell-fm/project --export "./bin/cloud refresh --project {project}"
```

之后 `rh hub push` 会运行上面的刷新，只提交本目录，推送前再查一遍数据、图像、权重和凭据。

- 刷新会重新生成 `snapshot/`。如果更改过顶会库，加 `--atlas` 重建压缩分片。服务器仍使用原来的知识库入口，本地活动库和方法卡已归入课题的 `.research/knowledge/`。
- 新一轮自动带上活动任务、有效笔记、执笔方回贴与逐条意见、Gradient、看图回答、实验摘要、参数和看板卡片。额外材料来自 `portable/snapshot.py` 的 `MATERIALS` 和任务引用的小型文档。导出器会检查已登记的表格和统计图，已有的 `reviewed.json` 仍可按路径及 SHA-256 核对。检查 `snapshot/README.md` 是否列出预期附件。收起或清空的内容以最新有效视图为准。
- 核查差异、暂存文件和测试结果后按授权提交并推送。刷新本身不联网，GitHub 展示上次已推送的状态。旧提交仍保留当时的版本，过去曾同步的文件不会因本地撤销自动从 Git 历史消失。不要向其他课题分发这一份研究记录。
