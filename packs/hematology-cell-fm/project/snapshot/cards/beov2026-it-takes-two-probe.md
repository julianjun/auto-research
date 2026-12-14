---
id: "CARD:beov2026-it-takes-two-probe"
title: "It Takes Two to Probe, Thousands to Retrieve: Putting Vision--Language Probes to the Retrieval Test"
authors: [Ivana Beňová, Michal Gregor, Marián Šimko]
year: 2026
venue: arXiv
doi: 10.48550/arxiv.2610.40124
arxiv_id: "2610.40124"
url: "https://arxiv.org/abs/2610.40124"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-13T12:14:19+08:00"
updated: "2026-12-13T12:14:19+08:00"
author: codex_coder
card_scope: algo_idea
read_depth: full-text
evidence_loc: WR-035 P31，网页端正文选读， 2026-10-29 版 表1–5，重点表3、裁判分析。仅核预印本，正式版本待核
depth_gap: null
---

# It Takes Two to Probe, Thousands to Retrieve: Putting Vision--Language Probes to the Retrieval Test

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
二选一结论不一定适用检索候选库

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
固定查询换负例来源，拆自身与其他系统召回，bootstrap 及 Holm 校正

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
新预印本，依赖池深、评审者和查询覆盖。未见独立复跑

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
固定查询换负例来源，拆自身与其他系统召回，bootstrap 及 Holm 校正

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P31，网页端正文选读， 2026-10-29 版 表1–5，重点表3、裁判分析。仅核预印本，正式版本待核]
