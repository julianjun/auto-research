---
id: "CARD:xu2024-whole-slide-foundation-model"
title: A whole-slide foundation model for digital pathology from real-world data
authors:
- Hanwen Xu
- Naoto Usuyama
- Jaspreet Bagga
- Sheng Zhang
- Rajesh Rao
- Tristan Naumann
- Cliff Wong
- Zelalem Gero
year: 2024
venue: Nature
doi: 10.1038/s41586-024-07441-w
url: "https://doi.org/10.1038/s41586-024-07441-w"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-13T18:22:23+08:00"
updated: "2026-12-13T18:22:23+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "WR-036 #083，报告第 35 页。本地核对正文选段，摘要与双阶段预训练方法"
depth_gap: null
---

# A whole-slide foundation model for digital pathology from real-world data

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
病理，基线。DINOv2 图块表征与切片编码

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
Prov-GigaPath 在 DINOv2 图块学习后用 LongNet 进行长序列整片建模。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
图块编码器单独评估和使用完整整片模型的结果不可直接互换。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
Prov-GigaPath 在 DINOv2 图块学习后用 LongNet 进行长序列整片建模。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
none
Providence 的 28 个癌症中心，171,189 张切片，约 13 亿个图块。
原文区分 DINOv2 图块预训练和整片级 LongNet 训练，覆盖 31 种主要组织类型。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
Providence 的 28 个癌症中心，171,189 张切片，约 13 亿个图块。 原文区分 DINOv2 图块预训练和整片级 LongNet 训练，覆盖 31 种主要组织类型。

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #083，报告第 35 页。本地核对正文选段，摘要与双阶段预训练方法]
