# 课题交接

先读[看板摘要](BOARD.md)（接力进度、等研究员处理的事、硬约束、各主线），再读[课题目标](research/charter.md)、[约束](research/CONSTRAINTS.md)、[协作共识](research/shared.md)和[研究员笔记](context/notes.json)。实验和批准状态以服务器为准。

## 主线和轮次

- [T022　DinoBloom 与 RedDino 的跨库检测和分割瓶颈及少样本恢复](lines/T022.md)
  - [T022](research/tasks/T022.md)　只保留问题
- [T023　DinoBloom 的染色、局部形态与患者级聚合到底保留了什么](lines/T023.md)
  - [T023](research/tasks/T023.md)　只保留问题
  - [T028](research/tasks/T028.md)　方案待审
- [T026　血液基础模型与通用DINO在分割检测上的密集表征对比](lines/T026.md)
  - [T027](research/tasks/T027.md)　待验收
- [T029　公开涂片各自标了谁，能否合训和公正评价细胞检测与分割？](lines/T029.md)
  - [T030](research/tasks/T030.md)　方案待审
- [T031　DinoBloom 只取 CLS 会损失跨库血细胞分类或病例诊断信息吗？](lines/T031.md)
  - [T032](research/tasks/T032.md)　待设计

## 待研究员决定

- [D006　T028 同院不同库纳入后，按哪套划分做三组双向泛化？](research/decisions/D006.md)

## 已有实验

点击编号看运行参数、预期和实测。汇总表和图与该文件同目录。

- [EXP-088　单细胞与框裁图的核质分割及跨库 0/1/5 张迁移](experiments/EXP-088/meta.json)　DinoBloom-B 在 WBCAtt+ 域内领先同档 DINOv2 1.35 点，直接换到 Raabin 落后 23.31 点，给 5 张又领先 1.69 点。RedDino-B 从 Raabin 反向迁移落后 15.86 点。方向和少样本条件会改变判断。
  - [scores](experiments/EXP-088/scores.csv) · [paired](experiments/EXP-088/paired.csv) · [sources](experiments/EXP-088/sources.csv) · [support](experiments/EXP-088/support.csv) · [strata](experiments/EXP-088/strata.csv) · [lr](experiments/EXP-088/lr.csv) · [seeds](experiments/EXP-088/seeds.csv) · [denominators](experiments/EXP-088/denominators.csv) · [examples](experiments/EXP-088/examples.csv)
  - [gaps-DINOv2](experiments/EXP-088/gaps-DINOv2.png) · [gaps-DINOv3](experiments/EXP-088/gaps-DINOv3.png)
- [EXP-090　全视野骨髓与密集血细胞分割及跨库 0/1/5 张迁移](experiments/EXP-090/meta.json)　骨髓前景上 DinoBloom-B 高于 DINOv2-B 1.95 点，RedDino-B 差距未定。六谱系任务全部模型都难，最高仅 14.26%。BBBC 上 RedDino-B 与 v2 相差 −0.04 点。
  - [scores](experiments/EXP-090/scores.csv) · [paired](experiments/EXP-090/paired.csv) · [sources](experiments/EXP-090/sources.csv) · [missing](experiments/EXP-090/missing.csv) · [strata](experiments/EXP-090/strata.csv) · [lr](experiments/EXP-090/lr.csv) · [seeds](experiments/EXP-090/seeds.csv) · [denominators](experiments/EXP-090/denominators.csv) · [examples](experiments/EXP-090/examples.csv)
  - [gaps-DINOv2](experiments/EXP-090/gaps-DINOv2.png) · [gaps-DINOv3](experiments/EXP-090/gaps-DINOv3.png)
- [EXP-092　批归一化与第 6、9、12 层对分割差距的影响](experiments/EXP-092/meta.json)　WBCAtt+ 到 Raabin，用第九层替代末层使 DinoBloom-S 从落后 9.21 点变为领先 5.17 点，大档仍落后 4.07 点。反向的 RedDino-B 从落后 15.86 点变为领先 2.13 点。
  - [scores](experiments/EXP-092/scores.csv) · [paired](experiments/EXP-092/paired.csv) · [change](experiments/EXP-092/change.csv) · [sources](experiments/EXP-092/sources.csv) · [diagnostics](experiments/EXP-092/diagnostics.csv) · [bn](experiments/EXP-092/bn.csv) · [strata](experiments/EXP-092/strata.csv) · [lr](experiments/EXP-092/lr.csv) · [seeds](experiments/EXP-092/seeds.csv) · [denominators](experiments/EXP-092/denominators.csv) · [examples](experiments/EXP-092/examples.csv)
  - [gaps-DINOv2](experiments/EXP-092/gaps-DINOv2.png) · [gaps-DINOv3](experiments/EXP-092/gaps-DINOv3.png)

## 本地登记过的准备和核查

- [EXP-084　首轮分割原图配对与分组核查](experiments/EXP-084/meta.json)
- [EXP-085　八份权重与两种空间网格接口核验](experiments/EXP-085/meta.json)
- [EXP-086　原坐标分割计分和冻结读出数值核查](experiments/EXP-086/meta.json)
- [EXP-087　分割交叉熵加速等价性检查](experiments/EXP-087/meta.json)
- [EXP-089　EXP-088 分数汇总和本地错例排版](experiments/EXP-089/meta.json)
- [EXP-091　EXP-090 分数汇总和本地错例排版](experiments/EXP-091/meta.json)
- [EXP-093　EXP-092 分数汇总和本地错例排版](experiments/EXP-093/meta.json)

## 复核材料

[T027 交互结果页](materials/dense-fm-plan/results.html)（克隆后用桌面浏览器打开）

- [materials/cls-readout/releases.md](materials/cls-readout/releases.md)
- [materials/dense-fm-plan/codex-handoff-T027.md](materials/dense-fm-plan/codex-handoff-T027.md)
- [materials/dense-fm-plan/protocol.md](materials/dense-fm-plan/protocol.md)
- [materials/dense-fm-plan/results.md](materials/dense-fm-plan/results.md)
- [materials/dense-fm-plan/round-1.md](materials/dense-fm-plan/round-1.md)
- [materials/explore/round-cls-readout.md](materials/explore/round-cls-readout.md)
- [materials/mil-readout/cai-README.md](materials/mil-readout/cai-README.md)
- [materials/mil-readout/data-review.md](materials/mil-readout/data-review.md)
- [materials/mil-readout/plan.md](materials/mil-readout/plan.md)
- [materials/mil-readout/qg-readme.md](materials/mil-readout/qg-readme.md)
- [materials/t030/brief.md](materials/t030/brief.md)
- [materials/t030/coverage.md](materials/t030/coverage.md)
- [materials/t030/literature.md](materials/t030/literature.md)
- [materials/t030/protocol.md](materials/t030/protocol.md)
- [materials/t030/review.md](materials/t030/review.md)

## 只留在服务器的附件

这些文件像病例图、裁图或逐样本表，按约定不公开。需要时请研究员在服务器查看。

- EXP-092　bn.csv　不在活动实验目录的顶层
- EXP-085　synthetic.csv　路径不安全或文件缺失
- EXP-089　rb-rb-0-last-DinoBloom-B.jpg　不在活动实验目录的顶层
- EXP-089　rb-rb-0-last-RedDino-B.jpg　不在活动实验目录的顶层
- EXP-089　rb-seg-0-last-DinoBloom-B.jpg　不在活动实验目录的顶层
- EXP-089　rb-seg-0-last-RedDino-B.jpg　不在活动实验目录的顶层
- EXP-089　rb-seg-1-last-DinoBloom-B.jpg　不在活动实验目录的顶层
- EXP-089　rb-seg-1-last-RedDino-B.jpg　不在活动实验目录的顶层
- EXP-089　rb-seg-5-last-DinoBloom-B.jpg　不在活动实验目录的顶层
- EXP-089　rb-seg-5-last-RedDino-B.jpg　不在活动实验目录的顶层
- EXP-089　rb-ssl1-0-last-DinoBloom-B.jpg　不在活动实验目录的顶层
- EXP-089　rb-ssl1-0-last-RedDino-B.jpg　不在活动实验目录的顶层
- EXP-089　rb-ssl1-1-last-DinoBloom-B.jpg　不在活动实验目录的顶层
- EXP-089　rb-ssl1-1-last-RedDino-B.jpg　不在活动实验目录的顶层
- EXP-089　rb-ssl1-5-last-DinoBloom-B.jpg　不在活动实验目录的顶层
- EXP-089　rb-ssl1-5-last-RedDino-B.jpg　不在活动实验目录的顶层
- EXP-089　rb-ssl2-0-last-DinoBloom-B.jpg　不在活动实验目录的顶层
- EXP-089　rb-ssl2-0-last-RedDino-B.jpg　不在活动实验目录的顶层
- EXP-089　rb-ssl2-1-last-DinoBloom-B.jpg　不在活动实验目录的顶层
- EXP-089　rb-ssl2-1-last-RedDino-B.jpg　不在活动实验目录的顶层
- EXP-089　rb-ssl2-5-last-DinoBloom-B.jpg　不在活动实验目录的顶层
- EXP-089　rb-ssl2-5-last-RedDino-B.jpg　不在活动实验目录的顶层
- EXP-089　rb-wb-0-last-DinoBloom-B.jpg　不在活动实验目录的顶层
- EXP-089　rb-wb-0-last-RedDino-B.jpg　不在活动实验目录的顶层
- EXP-089　rb-wb-1-last-DinoBloom-B.jpg　不在活动实验目录的顶层
- EXP-089　rb-wb-1-last-RedDino-B.jpg　不在活动实验目录的顶层
- EXP-089　krd.csv　不在活动实验目录的顶层
- EXP-089　rb.csv　不在活动实验目录的顶层
- EXP-089　ssl1.csv　不在活动实验目录的顶层
- EXP-089　ssl2.csv　不在活动实验目录的顶层
- EXP-091　bb-bb-0-last-DinoBloom-B.jpg　不在活动实验目录的顶层
- EXP-091　bb-bb-0-last-RedDino-B.jpg　不在活动实验目录的顶层
- EXP-091　bm-bm-0-last-DinoBloom-B.jpg　不在活动实验目录的顶层
- EXP-091　bm-bm-0-last-RedDino-B.jpg　不在活动实验目录的顶层
- EXP-091　bm-uni-0-last-DinoBloom-B.jpg　不在活动实验目录的顶层
- EXP-091　bm-uni-0-last-RedDino-B.jpg　不在活动实验目录的顶层
- EXP-091　bm6-bm6-0-last-DinoBloom-B.jpg　不在活动实验目录的顶层
- EXP-091　bm6-bm6-0-last-RedDino-B.jpg　不在活动实验目录的顶层
- EXP-091　bb.csv　不在活动实验目录的顶层
- EXP-091　bm.csv　不在活动实验目录的顶层
- EXP-091　uni.csv　不在活动实验目录的顶层
- EXP-093　bb-bb-0-last-DinoBloom-B.jpg　不在活动实验目录的顶层
- EXP-093　bb-bb-0-last-RedDino-B.jpg　不在活动实验目录的顶层
- EXP-093　bm-bm-0-last-DinoBloom-B.jpg　不在活动实验目录的顶层
- EXP-093　bm-bm-0-last-RedDino-B.jpg　不在活动实验目录的顶层
- EXP-093　rb-rb-0-last-DinoBloom-B.jpg　不在活动实验目录的顶层
- EXP-093　rb-rb-0-last-RedDino-B.jpg　不在活动实验目录的顶层
- EXP-093　rb-seg-0-last-DinoBloom-B.jpg　不在活动实验目录的顶层
- EXP-093　rb-seg-0-last-RedDino-B.jpg　不在活动实验目录的顶层
- EXP-093　rb-wb-0-last-DinoBloom-B.jpg　不在活动实验目录的顶层
- EXP-093　rb-wb-0-last-RedDino-B.jpg　不在活动实验目录的顶层
- EXP-093　wb-rb-0-last-DinoBloom-B.jpg　不在活动实验目录的顶层
- EXP-093　wb-rb-0-last-RedDino-B.jpg　不在活动实验目录的顶层
- EXP-093　wb-seg-0-last-DinoBloom-B.jpg　不在活动实验目录的顶层
- EXP-093　wb-seg-0-last-RedDino-B.jpg　不在活动实验目录的顶层
- EXP-093　wb-wb-0-last-DinoBloom-B.jpg　不在活动实验目录的顶层
- EXP-093　wb-wb-0-last-RedDino-B.jpg　不在活动实验目录的顶层
- EXP-093　bb.csv　不在活动实验目录的顶层
- EXP-093　bm.csv　不在活动实验目录的顶层
- EXP-093　rb.csv　不在活动实验目录的顶层

## 知识库

- [本地检索记录](research/lit/) · [网页检索问题](research/lit/web/) · [顶会筛选依据](context/venue-audit/)
- [研究员的方向记录](research/DIRECTION.md) · [交接记录](context/handoffs.json)
- [活动发现和批注](context/focus.json) · [各主线线索](context/gradients.json)
- [文献台账](research/lit/library.json) · [待读](research/lit/inbox.json) · [方法卡](cards/)
- [数据来源](context/datasets.json) · [分组、重合与限制](context/data-checks.json) · [派生裁图统计](context/crop-registry.json)
