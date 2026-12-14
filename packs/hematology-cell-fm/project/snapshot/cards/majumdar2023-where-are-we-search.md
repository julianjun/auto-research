---
id: "CARD:majumdar2023-where-are-we-search"
title: Where are we in the search for an Artificial Visual Cortex for Embodied Intelligence?
authors:
- Arjun Majumdar
- Karmesh Yadav
- Sergio Arnaud
- Jason Ma
- Claire Chen
- Sneha Silwal
- Aryan Jain
- Vincent-Pierre Berges
year: 2023
venue: Advances in Neural Information Processing Systems 36
doi: 10.52202/075280-0031
arxiv_id: "2303.18240"
url: "https://proceedings.neurips.cc/paper_files/paper/2023/hash/022ca1bed6b574b962c48a2856eb207b-Abstract.html"
code_url: "https://eai-vc.github.io"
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
evidence_loc: WR-035 P51，网页端记录。选读 §4–6、表 2–4、图 4、附录训练说明
depth_gap: needs_code_check
---

# Where are we in the search for an Artificial Visual Cortex for Embodied Intelligence?

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
依据模拟控制任务选择冻结表征

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
沿用 MAE 配方训练 VC-1，冻结后学策略并比较适配

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
架构、数据和目标不同，平均不代替单动作

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
沿用 MAE 配方训练 VC-1，冻结后学策略并比较适配

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://eai-vc.github.io
Ego4D 加其他视频与 ImageNet，最大 560 万帧，CortexBench，部分同 P50 来源
表 2、4 及正文平均成功率 VC-1 68.7、R3M 58.0、从头训 49.1%，跨基准均值无统一差值区间

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P51，网页端记录。选读 §4–6、表 2–4、图 4、附录训练说明]
