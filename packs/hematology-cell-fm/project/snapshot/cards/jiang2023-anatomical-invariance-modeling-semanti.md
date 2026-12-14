---
id: "CARD:jiang2023-anatomical-invariance-modeling-semanti"
title: Anatomical Invariance Modeling and Semantic Alignment for Self-supervised Learning in 3D Medical Image Analysis
authors: [Yankai Jiang, Mingze Sun, Heng Guo, Xiaoyu Bai, Ke Yan, Le Lu, Minfeng Xu]
year: 2023
venue: ICCV
doi: 10.1109/iccv51070.2023.01453
arxiv_id: "2302.05615"
url: "https://openaccess.thecvf.com/content/ICCV2023/html/Jiang_Anatomical_Invariance_Modeling_and_Semantic_Alignment_for_Self-supervised_Learning_in_ICCV_2023_paper.html"
tags: []
abstraction_tags: []
verified: verified
source: web WR-036
projects: [.]
status: draft
created: "2026-12-13T18:32:36+08:00"
updated: "2026-12-13T18:32:36+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "WR-036 #047，报告第 28 页。网页端正文选读，引言与方法"
depth_gap: needs_fulltext
---

# Anatomical Invariance Modeling and Semantic Alignment for Self-supervised Learning in 3D Medical Image Analysis

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
医学分割中的不变性问题。相关工作与比较对象包括 三维 CT 与 MR 预训练。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
约束跨个体同源解剖结构的语义对齐。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
器官对应不能证明所有细微差异都被保留。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
约束跨个体同源解剖结构的语义对齐。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
三维 CT 与磁共振图像。
多个个体共享解剖结构，单图增强难约束跨个体的相同结构。显式建模解剖不变性和语义对齐。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
三维 CT 与磁共振图像。

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #047，报告第 28 页。网页端正文选读，引言与方法]
