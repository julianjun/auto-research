---
id: "CARD:pan2025-structure-aware-semantic-discrepancy"
title: Structure-aware Semantic Discrepancy and Consistency for 3D Medical Image Self-supervised Learning
authors: [Tan Pan, Zhaorui Tan, Kaiyu Guo, Dongli Xu, Weidi Xu, Chen Jiang, Xin Guo, Yuan Qi]
year: 2025
venue: ICCV
doi: 10.1109/iccv51701.2025.01884
arxiv_id: "2507.02581"
url: "https://openaccess.thecvf.com/content/ICCV2025/html/Pan_Structure-aware_Semantic_Discrepancy_and_Consistency_for_3D_Medical_Image_Self-supervised_ICCV_2025_paper.html"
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
read_depth: full-text
evidence_loc: "WR-036 #044，报告第 27 页。网页端正文选读，图 1、5，表 3"
depth_gap: needs_fulltext
---

# Structure-aware Semantic Discrepancy and Consistency for 3D Medical Image Self-supervised Learning

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
医学分割中的一致性问题。相关工作与比较对象包括 VoCo、SwinMM、Swin UNETR。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
以局部邻域分布约束结构一致性。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
器官层面的分析不能替代病灶级结果。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
以局部邻域分布约束结构一致性。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
BTCV 13 个器官，轮廓系数和相似度图。
固定大小 patch 不等于一个解剖结构。以相似度图和 BTCV 13 器官轮廓系数诊断同器官不聚、异器官不分，再用邻域分布构造一致性。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
BTCV 13 个器官，轮廓系数和相似度图。

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #044，报告第 27 页。网页端正文选读，图 1、5，表 3]
