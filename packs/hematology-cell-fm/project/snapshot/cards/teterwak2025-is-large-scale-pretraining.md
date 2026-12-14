---
id: "CARD:teterwak2025-is-large-scale-pretraining"
title: Is Large-scale Pretraining the Secret to Good Domain Generalization?
authors: [Piotr Teterwak, Kuniaki Saito, Theodoros Tsiligkaridis, Bryan A. Plummer, Kate Saenko]
year: 2025
venue: ICLR
arxiv_id: "2412.02856"
url: "https://iclr.cc/virtual/2025/poster/27866"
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
evidence_loc: "§3–5，ICLR版表1及附录C"
depth_gap: null
---

# Is Large-scale Pretraining the Secret to Good Domain Generalization?

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
完整源域上训练，目标留出后再按对齐度分层评估

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
用预训练表示对目标样本难易分层，另查LAION近邻

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
基于目标标签的分层诊断。低对齐不能证明未见，高对齐不等于同图泄漏

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
用预训练表示对目标样本难易分层，另查LAION近邻

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
unknown
DomainBed五项，计算图文对齐并排除极端错标和文本捷径，分层后类别比例改变
正式版表1的CLIPood高对齐84.7、全体78.1、低对齐57.1

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-028 · 阅读深度: full-text · 依据: §3–5，ICLR版表1及附录C]
