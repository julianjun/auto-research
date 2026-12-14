---
id: "CARD:izquierdo2024-optimal-transport-aggregation-visu"
title: Optimal Transport Aggregation for Visual Place Recognition
authors: [Sergio Izquierdo, Javier Civera]
year: 2024
venue: CVPR
doi: 10.1109/cvpr52733.2024.01672
arxiv_id: "2311.15937"
url: "https://openaccess.thecvf.com/content/CVPR2024/html/Izquierdo_Optimal_Transport_Aggregation_for_Visual_Place_Recognition_CVPR_2024_paper.html"
tags: []
abstraction_tags: []
verified: verified
source: web WR-036
projects: [.]
status: draft
created: "2026-12-13T18:32:37+08:00"
updated: "2026-12-13T18:32:37+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "WR-036 #087，报告第 36 页。网页端正文选读，图 1 与聚合方法"
depth_gap: needs_fulltext
---

# Optimal Transport Aggregation for Visual Place Recognition

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
地点识别中的基线问题。相关工作与比较对象包括 DINOv2 地点检索。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
使用最优传输聚合局部特征。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
描述符维度与检索协议影响比较。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
使用最优传输聚合局部特征。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
DINOv2 地点检索。
在 DINOv2 上使用最优传输聚合，让与场景无关的特征可被忽略。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #087，报告第 36 页。网页端正文选读，图 1 与聚合方法]
