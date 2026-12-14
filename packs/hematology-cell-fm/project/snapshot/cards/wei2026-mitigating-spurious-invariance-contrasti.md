---
id: "CARD:wei2026-mitigating-spurious-invariance-contrasti"
title: "Mitigating Spurious Invariance in Contrastive Learning: A Probabilistic Self-Supervised Learning Framework for Medical Image Analysis"
authors: [Wei Wei, Yading Yuan]
year: 2026
venue: IEEE TMI
doi: 10.1109/tmi.2026.3687158
url: "https://doi.org/10.1109/tmi.2026.3687158"
tags: []
abstraction_tags: []
verified: verified
source: web WR-036
projects: [.]
status: draft
created: "2026-12-13T18:33:02+08:00"
updated: "2026-12-13T18:33:02+08:00"
author: codex_coder
card_scope: algo_full
read_depth: abstract-only
evidence_loc: "WR-036 #052，报告第 29 页。书目与摘要，期刊摘要，DOI 10.1109/TMI.2026.3687158"
depth_gap: needs_fulltext
---

# Mitigating Spurious Invariance in Contrastive Learning: A Probabilistic Self-Supervised Learning Framework for Medical Image Analysis

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
医学影像中的不变性问题。相关工作与比较对象包括 对比学习的增强不变性。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
用概率表示建模增强视图间不确定性。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
对比学习的结果不构成特定 DINO 权重的缺陷证据。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
用概率表示建模增强视图间不确定性。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
医学分类、分割与低标注迁移。
关键细节可能只存在于一种增强视图。将表示建模为概率分布，比较更强增强、低标注以及分类与分割。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
医学分类、分割与低标注迁移。

## 笔记


[来源: WR-036 · 阅读深度: abstract-only · 依据: WR-036 #052，报告第 29 页。书目与摘要，期刊摘要，DOI 10.1109/TMI.2026.3687158]
