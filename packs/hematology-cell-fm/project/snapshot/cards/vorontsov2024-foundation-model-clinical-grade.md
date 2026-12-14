---
id: "CARD:vorontsov2024-foundation-model-clinical-grade"
title: A foundation model for clinical-grade computational pathology and rare cancers detection
authors:
- Eugene Vorontsov
- Alican Bozkurt
- Adam Casson
- George Shaikovski
- Michal Zelechowski
- Kristen Severson
- Eric Zimmermann
- James Hall
year: 2024
venue: Nature Medicine
doi: 10.1038/s41591-024-03141-0
url: "https://doi.org/10.1038/s41591-024-03141-0"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-13T18:22:21+08:00"
updated: "2026-12-13T18:22:21+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "WR-036 #082，报告第 35 页。本地核对正文选段，摘要、预训练数据及泛癌检测结果"
depth_gap: null
---

# A foundation model for clinical-grade computational pathology and rare cancers detection

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
病理，基线。病理 DINOv2

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
Virchow 以大规模临床切片进行自监督预训练，评估泛癌检测、标志物和细胞识别。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
区分 Virchow 与 Virchow2 的训练配方，标本级评价不能替代细胞级指标。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
Virchow 以大规模临床切片进行自监督预训练，评估泛癌检测、标志物和细胞识别。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
none
约 150 万张全切片，泛癌检测包括 9 种常见和 7 种罕见癌症。
原文摘要报告跨 9 种常见及 7 种罕见癌症的标本级泛癌检测 AUROC 为 0.95。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
约 150 万张全切片，泛癌检测包括 9 种常见和 7 种罕见癌症。 原文摘要报告跨 9 种常见及 7 种罕见癌症的标本级泛癌检测 AUROC 为 0.95。

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #082，报告第 35 页。本地核对正文选段，摘要、预训练数据及泛癌检测结果]
