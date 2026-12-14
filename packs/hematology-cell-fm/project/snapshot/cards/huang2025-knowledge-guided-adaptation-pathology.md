---
id: "CARD:huang2025-knowledge-guided-adaptation-pathology"
title: Knowledge-guided adaptation of pathology foundation models effectively improves cross-domain generalization and demographic fairness
authors: [Yanyan Huang, Weiqin Zhao, Zhengyu Zhang, Yihang Chen, Yu Fu, Feng Wu, Yuming Jiang, Li Liang]
year: 2025
venue: Nature Communications
doi: 10.1038/s41467-025-66300-y
url: "https://doi.org/10.1038/s41467-025-66300-y"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-13T18:21:59+08:00"
updated: "2026-12-13T18:21:59+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "WR-036 #025，报告第 23 页。本地核对正文选段，图 2，站点保留交叉验证"
depth_gap: null
---

# Knowledge-guided adaptation of pathology foundation models effectively improves cross-domain generalization and demographic fairness

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
病理，捷径。以 CONCH + ABMIL 为核心，病理视觉语言路线

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
FLEX 用视觉和文本知识引导任务相关信息瓶颈，考察站点和人口学因素。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
核心对照为 CONCH 与 ABMIL，不能据此认定为 DINO 特有问题。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
FLEX 用视觉和文本知识引导任务相关信息瓶颈，考察站点和人口学因素。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
none
TCGA 的 16 个任务，按站点保留评估形态、分子标志物及基因突变。
TCGA 留站点评估的形态任务平均 AUROC 从 0.918 降至 0.853。染色标准化未完全消除中心线索。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
TCGA 的 16 个任务，按站点保留评估形态、分子标志物及基因突变。 TCGA 留站点评估的形态任务平均 AUROC 从 0.918 降至 0.853。染色标准化未完全消除中心线索。

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #025，报告第 23 页。本地核对正文选段，图 2，站点保留交叉验证]
