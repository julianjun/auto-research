---
id: "CARD:agrawal2026-satellite-pretraining-is-not"
title: "Satellite Pretraining Is Not One Thing: A Matched-Pair Study of Generic and Earth-Observation Foundation Models for Scene Classification"
authors: [Sandarbh Agrawal, Rakshith Sathish, Ashwathi Nambiar]
year: 2026
venue: arXiv
arxiv_id: "2611.13849"
url: "https://arxiv.org/abs/2611.13849"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-13T12:14:29+08:00"
updated: "2026-12-13T12:14:29+08:00"
author: codex_coder
card_scope: algo_idea
read_depth: full-text
evidence_loc: WR-035 P49，网页端正文选读， §3、表 2–6、§5.1。仅核预印本，正式版本待核
depth_gap: null
---

# Satellite Pretraining Is Not One Thing: A Matched-Pair Study of Generic and Earth-Observation Foundation Models for Scene Classification

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
少标签场景分类，读出方式能改变选型

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
冻结编码器改池化、近邻与有监督探针

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
非地理隔离，版本新，架构接近不等于训练预算匹配

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
冻结编码器改池化、近邻与有监督探针

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P49，网页端正文选读， §3、表 2–6、§5.1。仅核预印本，正式版本待核]
