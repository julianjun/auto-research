---
id: "CARD:he2023-geometric-visual-similarity-learning"
title: Geometric Visual Similarity Learning in 3D Medical Image Self-Supervised Pre-Training
authors: [Yuting He, Guanyu Yang, Rongjun Ge, Yang Chen, Jean-Louis Coatrieux, Boyu Wang, Shuo Li]
year: 2023
venue: CVPR
doi: 10.1109/cvpr52729.2023.00920
arxiv_id: "2303.00874"
url: "https://openaccess.thecvf.com/content/CVPR2023/html/He_Geometric_Visual_Similarity_Learning_in_3D_Medical_Image_Self-Supervised_Pre-Training_CVPR_2023_paper.html"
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
read_depth: abstract-only
evidence_loc: "WR-036 #046，报告第 28 页。书目与摘要，摘要与几何匹配头"
depth_gap: needs_fulltext
---

# Geometric Visual Similarity Learning in 3D Medical Image Self-Supervised Pre-Training

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
医学分割中的一致性问题。相关工作与比较对象包括 跨体积相似度学习。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
联合学习局部和全局几何匹配。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
几何和强度差异可能同时影响匹配。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
联合学习局部和全局几何匹配。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
跨体积医学图像。
强度与几何差异会扰乱同解剖结构的相似度，联合学习全局和局部几何匹配。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
跨体积医学图像。

## 笔记


[来源: WR-036 · 阅读深度: abstract-only · 依据: WR-036 #046，报告第 28 页。书目与摘要，摘要与几何匹配头]
