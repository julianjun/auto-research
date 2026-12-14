---
id: "CARD:chen2024-towards-general-purpose-foundation"
title: Towards a general-purpose foundation model for computational pathology
authors:
- Richard J. Chen
- Tong Ding
- Ming Y. Lu
- Drew F. K. Williamson
- Guillaume Jaume
- Andrew H. Song
- Bowen Chen
- Andrew Zhang
year: 2024
venue: Nature Medicine
doi: 10.1038/s41591-024-02857-3
arxiv_id: "2308.15474"
url: "https://doi.org/10.1038/s41591-024-02857-3"
code_url: "https://github.com/mahmoodlab/UNI"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-13T12:13:29+08:00"
updated: "2026-12-13T12:13:29+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text+code
evidence_loc: WR-035 P66，网页端正文选读， PMC11403354 图2图注、数据污染段对补表23、31–32的说明及 Methods 的 NSCLC 划分，另查早期稿。uni/get_encoder/get_encoder.py 的 UNI、UNI2-h 权重分支
depth_gap: needs_fulltext
---

# Towards a general-purpose foundation model for computational pathology

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
切块权重跨组织迁移，内部留出是否掩盖外部失败

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
按 DINOv2 路线预训练后提块特征，比较多实例聚合与其他读出

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
早期题名 A General-Purpose Self-Supervised Model for Computational Pathology。数字按发表版本对应的公开正文，未逐格重读期刊补表，队列与上游接触混杂

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
按 DINOv2 路线预训练后提块特征，比较多实例聚合与其他读出

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/mahmoodlab/UNI
Mass-100K 约 10 万 H&E 切片，TCGA 开发聚合器。自有训练数据未完全公开
非小细胞肺癌分型 TCGA→CPTAC，REMEDIS 平衡准确率 97.3%→79.0%，UNI 94.7%→96.3%，非配对人群，未提取差值区间
网页报告记录的查读位置，未本地复跑。选读 PMC11403354 图2图注、数据污染段对补表23、31–32的说明及 Methods 的 NSCLC 划分，另查早期稿。uni/get_encoder/get_encoder.py 的 UNI、UNI2-h 权重分支

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
Mass-100K 约 10 万 H&E 切片，TCGA 开发聚合器。自有训练数据未完全公开

## 笔记


[来源: WR-035 · 阅读深度: full-text+code · 依据: WR-035 P66，网页端正文选读， PMC11403354 图2图注、数据污染段对补表23、31–32的说明及 Methods 的 NSCLC 划分，另查早期稿。uni/get_encoder/get_encoder.py 的 UNI、UNI2-h 权重分支]
