---
id: "CARD:jiang2026-unicas-foundation-model-cervical"
title: "UniCAS: A foundation model for cervical cytology screening"
authors:
- Haotian Jiang
- Jiangdong Cai
- Zhenrong Shen
- Mengjie Xu
- Manman Fei
- Haolin Huang
- Xinyu Wang
- Rui Bi
year: 2026
venue: Cell Reports Medicine
doi: 10.1016/j.xcrm.2025.102570
url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC12866161/"
code_url: "https://github.com/peter-fei/UniCAS"
tags: []
abstraction_tags: []
verified: verified
source: web WR-027
projects: [.]
status: draft
created: "2026-12-12T20:29:50+08:00"
updated: "2026-12-12T20:29:50+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: Generalizing to external datasets、图6、方法检测和分割
depth_gap: needs_code_check
---

# UniCAS: A foundation model for cervical cytology screening

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
宫颈细胞学整片诊断跨机构，区域检测分割单独训练评测。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
预训练表征，整片聚合器和 ViTDet/Mask R-CNN 分支。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
细胞重叠和组织背景不同，未据摘要认定区域直接泛化。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
预训练表征，整片聚合器和 ViTDet/Mask R-CNN 分支。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/peter-fei/UniCAS
多种制片及扫描仪，作者称外部整片独立，区域有多个公库。
图6A–C 为整片 AUC，6F 为区域 Dice。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
多种制片及扫描仪，作者称外部整片独立，区域有多个公库。

## 笔记


[来源: WR-027 · 阅读深度: full-text · 依据: Generalizing to external datasets、图6、方法检测和分割]
