---
id: "CARD:wang2024-sinder-repairing-singular-defects"
title: "SINDER: Repairing the Singular Defects of DINOv2"
authors: [Haoqi Wang, Tong Zhang, Mathieu Salzmann]
year: 2024
venue: ECCV
doi: 10.1007/978-3-031-72667-5_2
url: "https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/1055_ECCV_2024_paper.php"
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
evidence_loc: "WR-036 #061，报告第 31 页。书目与摘要，摘要、奇异方向分析与下游验证"
depth_gap: needs_fulltext
---

# SINDER: Repairing the Singular Defects of DINOv2

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
通用视觉中的局部性问题。相关工作与比较对象包括 已有 DINOv2 权重。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
分析权重中的奇异方向并微调修复。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
结果针对所分析的模型及修复方式。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
分析权重中的奇异方向并微调修复。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
DINOv2 表征及下游任务。
从权重主奇异方向解释异常 token，尝试用微调修复，而无需从头训练带寄存器模型。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-036 · 阅读深度: abstract-only · 依据: WR-036 #061，报告第 31 页。书目与摘要，摘要、奇异方向分析与下游验证]
