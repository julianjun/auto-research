---
id: "CARD:zhao2026-benchmarking-pathology-foundation-model"
title: Benchmarking Pathology Foundation Models for Spatial Domain Understanding
authors: [Bokai Zhao, Yiyang Zhang, Yuanchi Zhu, Hanqing Chao, Long Bai, Tai Ma, Minfeng Xu, Ming Song]
year: 2026
venue: MICCAI
doi: 10.1007/978-3-032-38470-6_4
url: "https://papers.miccai.org/miccai-2026/0095-Paper2389.html"
tags: []
abstraction_tags: []
verified: verified
source: web WR-036
projects: [.]
status: draft
created: "2026-12-13T18:32:35+08:00"
updated: "2026-12-13T18:32:35+08:00"
author: codex_coder
card_scope: algo_full
read_depth: abstract-only
evidence_loc: "WR-036 #015，报告第 21 页。书目与摘要，主会摘要与公开评议"
depth_gap: needs_fulltext
---

# Benchmarking Pathology Foundation Models for Spatial Domain Understanding

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
病理中的评价问题。相关工作与比较对象包括 19 个现成病理编码器。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
将编码器与空间分区算法组合比较。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
空间连续性还受聚类和平滑影响。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
将编码器与空间分区算法组合比较。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
42 张配对切片，19 个编码器与 7 种分区方法。
在 42 张配对切片上，将 19 个编码器和 7 种分区方法组合，用空间连续性、转录组一致性和专家参照评估组织分区。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
42 张配对切片，19 个编码器与 7 种分区方法。

## 笔记


[来源: WR-036 · 阅读深度: abstract-only · 依据: WR-036 #015，报告第 21 页。书目与摘要，主会摘要与公开评议]
