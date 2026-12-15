---
id: "CARD:su2025-ctsl-codebook-based-temporal"
title: "CTSL: Codebook-Based Temporal-Spatial Learning for Accurate Non-contrast Cardiac Risk Prediction Using Cine MRIs"
authors: [Haoyang Su, Shaohao Rui, Jinyi Xiang, Lianming Wu, Xiaosong Wang]
year: 2025
venue: MICCAI
doi: 10.1007/978-3-032-05182-0_15
arxiv_id: "2507.16612"
url: "https://papers.miccai.org/miccai-2025/0201-Paper2539.html"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: complete
created: "2026-12-16T01:16:54+08:00"
updated: "2026-12-16T01:16:54+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "MICCAI 2025 论文页 2539。正文选读 arXiv:2507.16612v1 第 2.2–2.4、3 节和表 2。官方论文页的代码与数据集链接均标为 N/A。"
depth_gap: needs_fulltext
---

# CTSL: Codebook-Based Temporal-Spatial Learning for Accurate Non-contrast Cardiac Risk Prediction Using Cine MRIs

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
无造影剂心脏电影磁共振中，如何从不同切面学习心脏运动与空间结构以预测心血管事件风险？

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
同一患者不同切面的信息能否通过蒸馏传递给短轴序列？加入时空码本后各队列的风险排序怎样变化？

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
第一阶段用多切面教师指导短轴学生，匹配同一患者的输出并加入时间同步对比。第二阶段分别量化时间和空间表示，随后结合电子病历做生存风险预测。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
RJCCM 的 C-index 下降。三组是院内队列，表 2 未提供血细胞任务或跨库直测的证据。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
先以同一对象的配对视图传递信息，再比较增加时空量化前后的结果。保留每个队列的变化方向。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
none
作者使用三个院内心脏电影磁共振队列和电子病历。RJCCM、AZCCM、TJCCM 分别包含 407、673、313 次检查。
作者表 2 报告，从仅蒸馏到再加量化，三个队列的 C-index 依次从 0.842 变为 0.788、从 0.754 变为 0.826、从 0.648 变为 0.863。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
同一患者的多切面、时序和病历提供了配对依据。这里的样本单位是检查，未将检查次数视为独立患者数。

## 笔记


[来源: 手动投喂 · 阅读深度: full-text · 依据: MICCAI 2025 论文页 2539。正文选读 arXiv:2507.16612v1 第 2.2–2.4、3 节和表 2。官方论文页的代码与数据集链接均标为 N/A。]
