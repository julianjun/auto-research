---
id: "CARD:taori2020-measuring-robustness-natural-distribut"
title: Measuring Robustness to Natural Distribution Shifts in Image Classification
authors: [Rohan Taori, Achal Dave, Vaishaal Shankar, Nicholas Carlini, Benjamin Recht, Ludwig Schmidt]
year: 2020
venue: NeurIPS
arxiv_id: "2007.00644"
url: "https://proceedings.neurips.cc/paper_files/paper/2020/hash/d8330f857a17c53d217014ee776bfd50-Abstract.html"
code_url: "https://modestyachts.github.io/imagenet-testbed/"
tags: []
abstraction_tags: []
verified: verified
source: web WR-028
projects: [.]
status: draft
created: "2026-12-12T20:29:50+08:00"
updated: "2026-12-12T20:29:50+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "§2–4，图1–3"
depth_gap: needs_code_check
---

# Measuring Robustness to Natural Distribution Shifts in Image Classification

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
比较现有ImageNet模型在自然偏移集的表现

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
在基准模型上拟合域内到域外准确率的预测关系，求残差

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
依赖基准族和变换，不能代替外测或用于跨任务换算

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
在基准模型上拟合域内到域外准确率的预测关系，求残差

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://modestyachts.github.io/imagenet-testbed/
204个模型，自然重采集、风格、对象、视频一致性等，协议异质
§2有效稳健性为外测减给定域内性能时预测的外测

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-028 · 阅读深度: full-text · 依据: §2–4，图1–3]
