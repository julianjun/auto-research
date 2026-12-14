---
id: "CARD:taher2024-representing-part-whole-hierarchies"
title: Representing Part-Whole Hierarchies in Foundation Models by Learning Localizability, Composability, and Decomposability from Anatomy via Self-Supervision
authors: [Mohammad Reza Hosseinzadeh Taher, Michael B. Gotway, Jianming Liang]
year: 2024
venue: CVPR
doi: 10.1109/cvpr52733.2024.01071
arxiv_id: "2404.15672"
url: "https://openaccess.thecvf.com/content/CVPR2024/html/Taher_Representing_Part-Whole_Hierarchies_in_Foundation_Models_by_Learning_Localizability_Composability_CVPR_2024_paper.html"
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
evidence_loc: "WR-036 #048，报告第 28 页。书目与摘要，摘要、三个自监督分支"
depth_gap: needs_fulltext
---

# Representing Part-Whole Hierarchies in Foundation Models by Learning Localizability, Composability, and Decomposability from Anatomy via Self-Supervision

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
医学影像中的任务粒度问题。相关工作与比较对象包括 Adam 自监督表征。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
联合训练定位、部分组合和整体分解。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
与本批 049 共享方法路线，不作独立复评。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
联合训练定位、部分组合和整体分解。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
自监督解剖层级表征。
多层特征不会自动编码器官与局部的关系。分别训练定位、由部分组成整体和由整体分解部分三个目标。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
自监督解剖层级表征。

## 笔记


[来源: WR-036 · 阅读深度: abstract-only · 依据: WR-036 #048，报告第 28 页。书目与摘要，摘要、三个自监督分支]
