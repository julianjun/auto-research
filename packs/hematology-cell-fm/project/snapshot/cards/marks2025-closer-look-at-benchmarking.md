---
id: "CARD:marks2025-closer-look-at-benchmarking"
title: A Closer Look at Benchmarking Self-supervised Pre-training with Image Classification
authors:
- Markus Marks
- Manuel Knott
- Neehar Kondapaneni
- Elijah Cole
- Thijs Defraeye
- Fernando Perez-Cruz
- Pietro Perona
year: 2025
venue: International Journal of Computer Vision
doi: 10.1007/s11263-025-02402-w
arxiv_id: "2407.12210"
url: "https://link.springer.com/article/10.1007/s11263-025-02402-w"
code_url: "https://github.com/manuelknott/ssl_eval_protocols"
tags: []
abstraction_tags: []
verified: verified
source: web WR-035
projects: [.]
status: draft
created: "2026-12-13T12:12:41+08:00"
updated: "2026-12-13T12:12:41+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: WR-035 P18，网页端记录。选读§3、§4图2、5及代码可用性声明
depth_gap: needs_code_check
---

# A Closer Look at Benchmarking Self-supervised Pre-training with Image Classification

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
研究者需要判断哪些便宜指标足以筛迁移候选

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
归一化后做线性、近邻与不同标注率微调，比较 Spearman 秩相关

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
平均排名不保单次决策，架构与配方可能混杂

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
归一化后做线性、近邻与不同标注率微调，比较 Spearman 秩相关

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/manuelknott/ssl_eval_protocols
26个模型，IN1K 域内与11个迁移集，部分为复刻权重，接触未全排除
图2 线性与近邻的域外平均相关0.85与0.84，仅部分选择做三次重复

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P18，网页端记录。选读§3、§4图2、5及代码可用性声明]
