# 课题交接

先读[看板摘要](BOARD.md)（接力进度、等研究员处理的事、硬约束、各主线），再读[课题目标](research/charter.md)、[约束](research/CONSTRAINTS.md)、[协作共识](research/shared.md)和[研究员笔记](context/notes.json)。实验和批准状态以服务器为准。

## 主线和轮次

- [T035　DinoBloom 特征怎么用？血细胞任务中被忽略的惯例与例外](lines/T035.md)
  - [T036](research/tasks/T036.md)　待验收
  - [T039](research/tasks/T039.md)　方案待审
- [T037　DinoBloom 的预训练有哪些局限？同等数据规模下，怎样让血细胞基础模型更稳健？](lines/T037.md)
  - [T038](research/tasks/T038.md)　方案已批
- [T040　临时主线｜从预训练改进 DinoBloom，四条支线并行探索](lines/T040.md)
  - [T041](research/tasks/T041.md)　方案已批

## 待研究员决定

没有未决记录。

## 研究实验

- [EXP-095　换一个数据集，哪些细胞最容易认错？](experiments/EXP-095/meta.json)　五类换库时整图摘要为78.97%，图块平均为61.41%。后者纠正122张却新增3203张错例。另一条迁移中拼接反而比整图高3.90个百分点。
  - [scores](experiments/EXP-095/scores.csv) · [contrasts](experiments/EXP-095/contrasts.csv) · [classes](experiments/EXP-095/classes.csv) · [errors](experiments/EXP-095/errors.csv) · [confusion](experiments/EXP-095/confusion.csv) · [fits](experiments/EXP-095/fits.csv) · [diagnostics](experiments/EXP-095/diagnostics.csv)
  - [paired-differences](experiments/EXP-095/paired-differences.png)
- [EXP-096　认得细胞大类，也看得清细微形态吗？](experiments/EXP-096/meta.json)　图块平均在23类由82.93%提高到84.22%，但在11项形态属性上平均低0.63个百分点。只看单核细胞，空泡和染色质均未分出高下。
  - [scores](experiments/EXP-096/scores.csv) · [contrasts](experiments/EXP-096/contrasts.csv) · [classes](experiments/EXP-096/classes.csv) · [errors](experiments/EXP-096/errors.csv) · [confusion](experiments/EXP-096/confusion.csv) · [fits](experiments/EXP-096/fits.csv) · [diagnostics](experiments/EXP-096/diagnostics.csv)
  - [paired-differences](experiments/EXP-096/paired-differences.png)
- [EXP-097　读中间层，还是读最后一层？](experiments/EXP-097/meta.json)　平均末四层在骨髓外测多认对一部分晚幼粒细胞，五类平均高3.06个百分点。外周血跨库仅高0.18个点。学习层权重没有重现骨髓收益。
  - [scores](experiments/EXP-097/scores.csv) · [contrasts](experiments/EXP-097/contrasts.csv) · [classes](experiments/EXP-097/classes.csv) · [errors](experiments/EXP-097/errors.csv) · [confusion](experiments/EXP-097/confusion.csv) · [fits](experiments/EXP-097/fits.csv) · [diagnostics](experiments/EXP-097/diagnostics.csv)
  - [paired-differences](experiments/EXP-097/paired-differences.png)
- [EXP-098　每颗细胞拆成三组，患者判断会更准吗？](experiments/EXP-098/meta.json)　拆成三组在四个主任务上都没超过整图摘要。Sidhom 的24人库内参照反向提高25个百分点，不能外推到106人的跨库测试。
  - [scores](experiments/EXP-098/scores.csv) · [contrasts](experiments/EXP-098/contrasts.csv) · [classes](experiments/EXP-098/classes.csv) · [errors](experiments/EXP-098/errors.csv) · [confusion](experiments/EXP-098/confusion.csv) · [fits](experiments/EXP-098/fits.csv) · [diagnostics](experiments/EXP-098/diagnostics.csv)
  - [paired-differences](experiments/EXP-098/paired-differences.png)
- [EXP-099　同一视野换相机，哪种取法更稳？](experiments/EXP-099/meta.json)　两种取法换相机后都下降。图块平均少降2.73个百分点，但区间跨零，暂时无法判断谁更稳。
  - [scores](experiments/EXP-099/scores.csv) · [contrasts](experiments/EXP-099/contrasts.csv) · [classes](experiments/EXP-099/classes.csv) · [errors](experiments/EXP-099/errors.csv) · [confusion](experiments/EXP-099/confusion.csv) · [fits](experiments/EXP-099/fits.csv) · [diagnostics](experiments/EXP-099/diagnostics.csv)
  - [paired-differences](experiments/EXP-099/paired-differences.png)
- [EXP-100　降低异常图块的影响，能比随机删块更好吗？](experiments/EXP-100/meta.json)　外周血换库时，降权把图块平均从61.41%拉到76.02%，仍低于整图摘要78.97%。去异常比等量随机删高13.01个百分点。骨髓上两种处理都未明显改善。
  - [scores](experiments/EXP-100/scores.csv) · [contrasts](experiments/EXP-100/contrasts.csv) · [classes](experiments/EXP-100/classes.csv) · [errors](experiments/EXP-100/errors.csv) · [confusion](experiments/EXP-100/confusion.csv) · [fits](experiments/EXP-100/fits.csv) · [diagnostics](experiments/EXP-100/diagnostics.csv)
  - [paired-differences](experiments/EXP-100/paired-differences.png)
- [EXP-101　换细胞表示，还是换病例汇总方法？](experiments/EXP-101/meta.json)　Haemorasis 的病例注意力汇总中，整图摘要为88.60%，图块平均为60.63%。差距来自贫血和正常两类。换到其他队列未出现一致的读出收益。
  - [scores](experiments/EXP-101/scores.csv) · [contrasts](experiments/EXP-101/contrasts.csv) · [classes](experiments/EXP-101/classes.csv) · [errors](experiments/EXP-101/errors.csv) · [confusion](experiments/EXP-101/confusion.csv) · [fits](experiments/EXP-101/fits.csv) · [diagnostics](experiments/EXP-101/diagnostics.csv)
  - [paired-differences](experiments/EXP-101/paired-differences.png)
- [EXP-102　让模型自己挑图块，能多认出哪些细节？](experiments/EXP-102/meta.json)　相同参数量下，四查询未超过整图两层头。单查询在十一项属性上平均高1.04个百分点，但五类跨库和二十三类均未提高。
  - [scores](experiments/EXP-102/scores.csv) · [contrasts](experiments/EXP-102/contrasts.csv) · [classes](experiments/EXP-102/classes.csv) · [errors](experiments/EXP-102/errors.csv) · [confusion](experiments/EXP-102/confusion.csv) · [fits](experiments/EXP-102/fits.csv) · [diagnostics](experiments/EXP-102/diagnostics.csv)
  - [paired-differences](experiments/EXP-102/paired-differences.png)
- [EXP-112　E1 分割和视野定位的分层与三档读出](experiments/EXP-112/meta.json)　末层线性核质分割的 DinoBloom-B 比同规模 DINOv2-B 高 1.78 个百分点。骨髓中心 AP 差 +0.06、框 AP50 差 −0.87 个百分点，两者区间均跨零。
  - [spatial-strata](experiments/EXP-112/spatial-strata.csv) · [scores](experiments/EXP-112/scores.csv) · [paired](experiments/EXP-112/paired.csv)
  - [paired](experiments/EXP-112/paired.png)
- [EXP-113　E2 人工色偏、换机与类内显色属性](experiments/EXP-113/meta.json)　23 类测试中 DinoBloom-B 原图 80.91%，轻度正偏色 80.88%，去色 74.60%。单核胞质色比 DINOv2-B 低 2.17 个百分点，区间跨零。
  - [scores](experiments/EXP-113/scores.csv) · [paired](experiments/EXP-113/paired.csv) · [slices](experiments/EXP-113/slices.csv)
  - [paired](experiments/EXP-113/paired.png)
- [EXP-114　E6甲 双向跨库分类、概率校准与无标签校正](experiments/EXP-114/meta.json)　五类直接迁移时，DinoBloom-B 在两个方向的宏 F1 为 86.99% 和 83.56%，均高于同规模 DINOv2-B。无标签校正的变化随方向和类比例而异。
  - [scores](experiments/EXP-114/scores.csv) · [paired](experiments/EXP-114/paired.csv) · [slices](experiments/EXP-114/slices.csv)
  - [paired](experiments/EXP-114/paired.png)
- [EXP-115　E6乙 独立的病例级多实例分类](experiments/EXP-115/meta.json)　224 下，DinoBloom-B 的涂片三类和骨髓六类宏 F1 分别为 79.33% 和 28.51%。与同尺寸通用模型相比，骨髓宏 F1 差值区间跨零，宏 AUROC 高 6.31 个百分点。
  - [scores](experiments/EXP-115/scores.csv) · [paired](experiments/EXP-115/paired.csv) · [slices](experiments/EXP-115/slices.csv)
  - [paired](experiments/EXP-115/paired.png)
- [EXP-116　E3 高范数图块、背景相似度与推理期干预](experiments/EXP-116/meta.json)　六个模型只有 DINOv2-B 触发干预。超过固定阈值的图块清零后，核质分割低 1.19 个百分点，骨髓前景高 0.30 个百分点。两个 DinoBloom 均未触发。
  - [scores](experiments/EXP-116/scores.csv) · [paired](experiments/EXP-116/paired.csv) · [slices](experiments/EXP-116/slices.csv)
  - [paired](experiments/EXP-116/paired.png) · [intervention](experiments/EXP-116/intervention.png)
- [EXP-117　E4 在同一起点恢复局部匹配或关闭近邻正则](experiments/EXP-117/meta.json)　800 步时，关闭 KoLeo 后 23 类宏 F1 从 75.39% 升到 79.37%，骨髓中心 AP 的配对差为 +0.08 个百分点，区间跨零。只覆盖本次短训和一个种子。
  - [scores](experiments/EXP-117/scores.csv) · [paired](experiments/EXP-117/paired.csv) · [slices](experiments/EXP-117/slices.csv) · [A-updates](experiments/EXP-117/A-updates.csv) · [B-updates](experiments/EXP-117/B-updates.csv) · [C-updates](experiments/EXP-117/C-updates.csv)
  - [paired](experiments/EXP-117/paired.png)
- [EXP-118　E5 同源单细胞、视野切片与模拟漏标监督](experiments/EXP-118/meta.json)　同一批患者的单细胞换成视野块后，骨髓框 AP50 从 14.76% 到 18.46%。加入半数缺标监督后为 15.18%，再屏蔽未标非空白区为 15.16%。外部核质分割和骨髓框的变化方向不同。
  - [scores](experiments/EXP-118/scores.csv) · [paired](experiments/EXP-118/paired.csv) · [slices](experiments/EXP-118/slices.csv) · [F0-updates](experiments/EXP-118/F0-updates.csv) · [F1-updates](experiments/EXP-118/F1-updates.csv) · [F2-updates](experiments/EXP-118/F2-updates.csv) · [F3-updates](experiments/EXP-118/F3-updates.csv)
  - [paired](experiments/EXP-118/paired.png)

## 本地登记过的准备和核查

- [EXP-094　核对冻结权重与读出形状](experiments/EXP-094/meta.json)
- [EXP-103　从本地预测独立复核八项汇总](experiments/EXP-103/meta.json)
- [EXP-104　T038 发布图与标注清单准备](experiments/EXP-104/meta.json)
- [EXP-105　T038 外部标注与换机配对准备](experiments/EXP-105/meta.json)
- [EXP-106　T038 病例袋准备与来源隔离](experiments/EXP-106/meta.json)
- [EXP-107　T038 单细胞续训池准备](experiments/EXP-107/meta.json)
- [EXP-108　T038 权重格式和随机输入前向核验](experiments/EXP-108/meta.json)
- [EXP-109　T038 续训算子与显存预检](experiments/EXP-109/meta.json)
- [EXP-110　T038 续训输入封装与可见区域检查](experiments/EXP-110/meta.json)
- [EXP-111　T038 读出与配对实现自检](experiments/EXP-111/meta.json)
- [EXP-119　T038 颜色对照表与区间图核验](experiments/EXP-119/meta.json)
- [EXP-120　核对分割与定位分层汇总表](experiments/EXP-120/meta.json)
- [EXP-121　核验并显示干预前后的配对结果](experiments/EXP-121/meta.json)

## 复核材料

- [materials/t036-final-6coA4Xtf/att-readme.md](materials/t036-final-6coA4Xtf/att-readme.md)

## 只留在服务器的附件

这些文件像病例图、裁图或逐样本表，按约定不公开。需要时请研究员在服务器查看。

- EXP-095　checks.csv　含逐样本列：file
- EXP-096　checks.csv　含逐样本列：file
- EXP-097　checks.csv　含逐样本列：file
- EXP-098　checks.csv　含逐样本列：file
- EXP-099　checks.csv　含逐样本列：file
- EXP-100　checks.csv　含逐样本列：file
- EXP-101　checks.csv　含逐样本列：file
- EXP-102　checks.csv　含逐样本列：file
- EXP-112　slices.csv　超过 5000 行，像逐样本表

## 知识库

- [本地检索记录](research/lit/) · [网页检索问题](research/lit/web/) · [顶会筛选依据](context/venue-audit/)
- [研究员的方向记录](research/DIRECTION.md) · [交接记录](context/handoffs.json)
- [活动发现和批注](context/focus.json) · [各主线线索](context/gradients.json)
- [文献台账](research/lit/library.json) · [待读](research/lit/inbox.json) · [方法卡](cards/)
- [数据来源](context/datasets.json) · [分组、重合与限制](context/data-checks.json) · [派生裁图统计](context/crop-registry.json)
