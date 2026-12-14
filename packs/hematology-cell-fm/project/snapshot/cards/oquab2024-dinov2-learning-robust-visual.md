---
id: "CARD:oquab2024-dinov2-learning-robust-visual"
title: "DINOv2: Learning Robust Visual Features without Supervision"
authors:
- Maxime Oquab
- Timothée Darcet
- Théo Moutakanni
- Huy V. Vo
- Marc Szafraniec
- Vasil Khalidov
- Pierre Fernandez
- Daniel Haziza
year: 2024
venue: Transactions on Machine Learning Research
doi: 10.48550/arxiv.2304.07193
arxiv_id: "2304.07193"
url: "https://arxiv.org/pdf/2304.07193"
code_url: "https://github.com/facebookresearch/dinov2"
tags: []
abstraction_tags: []
verified: verified
source: web WR-027
projects: [.]
status: draft
created: "2026-12-14T00:51:16+08:00"
updated: "2026-12-14T00:51:16+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "§3、附 A.3、B.3、表18"
depth_gap: needs_code_check
---

# DINOv2: Learning Robust Visual Features without Supervision

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
通用自监督视觉表征，冻结后评估多个下游任务。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
ViT 自蒸馏及局部特征学习，探针单独训练。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
未做本文涉及的血液库逐图排查。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
ViT 自蒸馏及局部特征学习，探针单独训练。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/facebookresearch/dinov2
LVD-142M，定向移除作者评测库相近图。
附 B.3 以验证集选学习率、输出层和特征组合。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-027 · 阅读深度: full-text · 依据: §3、附 A.3、B.3、表18]
