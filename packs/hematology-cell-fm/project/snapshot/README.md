# 课题交接

先读[看板摘要](BOARD.md)（接力进度、等研究员处理的事、硬约束、各主线），再读[课题目标](research/charter.md)、[约束](research/CONSTRAINTS.md)、[协作共识](research/shared.md)和[研究员笔记](context/notes.json)。实验和批准状态以服务器为准。

## 主线和轮次

- [T035　DinoBloom 特征怎么用？血细胞任务中被忽略的惯例与例外](lines/T035.md)
  - [T036](research/tasks/T036.md)　方案已批
- [T037　DinoBloom 怎么训？用同一批图像，能否学到更稳健、更利于分割和检测的血细胞特征？](lines/T037.md)

## 待研究员决定

没有未决记录。

## 研究实验

- [EXP-095　换一个数据集，哪些细胞最容易认错？](experiments/EXP-095/meta.json)　
  - [classes](experiments/EXP-095/classes.csv) · [confusion](experiments/EXP-095/confusion.csv) · [contrasts](experiments/EXP-095/contrasts.csv) · [errors](experiments/EXP-095/errors.csv) · [fits](experiments/EXP-095/fits.csv) · [scores](experiments/EXP-095/scores.csv)
- [EXP-096　认得细胞大类，也看得清细微形态吗？](experiments/EXP-096/meta.json)　
  - [classes](experiments/EXP-096/classes.csv) · [confusion](experiments/EXP-096/confusion.csv) · [contrasts](experiments/EXP-096/contrasts.csv) · [errors](experiments/EXP-096/errors.csv) · [fits](experiments/EXP-096/fits.csv) · [scores](experiments/EXP-096/scores.csv)
- [EXP-097　读中间层，还是读最后一层？](experiments/EXP-097/meta.json)　
  - [classes](experiments/EXP-097/classes.csv) · [confusion](experiments/EXP-097/confusion.csv) · [contrasts](experiments/EXP-097/contrasts.csv) · [errors](experiments/EXP-097/errors.csv) · [fits](experiments/EXP-097/fits.csv) · [scores](experiments/EXP-097/scores.csv)
- [EXP-098　每颗细胞拆成三组，患者判断会更准吗？](experiments/EXP-098/meta.json)　

## 本地登记过的准备和核查

- [EXP-094　核对冻结权重与读出形状](experiments/EXP-094/meta.json)

## 复核材料

- [materials/t036-final-6coA4Xtf/att-readme.md](materials/t036-final-6coA4Xtf/att-readme.md)

## 只留在服务器的附件

这些文件像病例图、裁图或逐样本表，按约定不公开。需要时请研究员在服务器查看。

- EXP-095　checks.csv　含逐样本列：file
- EXP-096　checks.csv　含逐样本列：file
- EXP-097　checks.csv　含逐样本列：file

## 知识库

- [本地检索记录](research/lit/) · [网页检索问题](research/lit/web/) · [顶会筛选依据](context/venue-audit/)
- [研究员的方向记录](research/DIRECTION.md) · [交接记录](context/handoffs.json)
- [活动发现和批注](context/focus.json) · [各主线线索](context/gradients.json)
- [文献台账](research/lit/library.json) · [待读](research/lit/inbox.json) · [方法卡](cards/)
- [数据来源](context/datasets.json) · [分组、重合与限制](context/data-checks.json) · [派生裁图统计](context/crop-registry.json)
