---
id: "CARD:goyal2024-scaling-laws-data-filtering"
title: Scaling Laws for Data Filtering-- Data Curation cannot be Compute Agnostic
authors: [Sachin Goyal, Pratyush Maini, Zachary C. Lipton, Aditi Raghunathan, J. Zico Kolter]
year: 2024
venue: CVPR
doi: 10.1109/cvpr52733.2024.02142
arxiv_id: "2404.07177"
url: "https://openaccess.thecvf.com/content/CVPR2024/html/Goyal_Scaling_Laws_for_Data_Filtering--_Data_Curation_cannot_be_Compute_CVPR_2024_paper.html"
code_url: "https://github.com/locuslab/scaling_laws_data_filtering"
tags: []
abstraction_tags: []
verified: verified
source: web WR-035
projects: [.]
status: draft
created: "2026-12-13T12:14:37+08:00"
updated: "2026-12-13T12:14:37+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: WR-035 P16，网页端记录。选读§3–4、图2–5及附图8、11
depth_gap: needs_code_check
---

# Scaling Laws for Data Filtering-- Data Curation cannot be Compute Agnostic

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
小预算最佳筛法在大预算可能反超或落后

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
改变保留比例、采样量与分桶，重训 CLIP 并拟合曲线

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
18项非38项，分桶质量与内容相关，交点无法直接迁移

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
改变保留比例、采样量与分桶，重训 CLIP 并拟合曲线

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/locuslab/scaling_laws_data_filtering
128M 候选，ViT-B/32 累计32M–640M，18项平均，沿用数据池清理
图2 约450M次采样后全池领先，图3 前10%–20%与前40%由32M到640M倒序，无交点区间

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P16，网页端记录。选读§3–4、图2–5及附图8、11]
