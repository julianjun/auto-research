---
id: "CARD:zhao2026-learning-sparse-visual-representations"
title: Learning Sparse Visual Representations via Spatial-Semantic Factorization
authors:
- Theodore Zhengde Zhao
- Sid Kiblawi
- Jianwei Yang
- Naoto Usuyama
- Reuben Tan
- Noel C Codella
- Tristan Naumann
- Hoifung Poon
year: 2026
venue: ICML
arxiv_id: "2602.01905"
url: "https://proceedings.mlr.press/v306/zhao26t.html"
tags: []
abstraction_tags: []
verified: verified
source: web WR-036
projects: [.]
status: draft
created: "2026-12-13T18:33:02+08:00"
updated: "2026-12-13T18:33:02+08:00"
author: codex_coder
card_scope: algo_full
read_depth: abstract-only
evidence_loc: "WR-036 #067，报告第 32 页。书目与摘要，PMLR 306 摘要"
depth_gap: needs_fulltext
---

# Learning Sparse Visual Representations via Spatial-Semantic Factorization

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
通用视觉中的不变性问题。相关工作与比较对象包括 DINO 式不变对齐与 MAE 式重建。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
以低秩分解区分语义身份和空间分布。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
结果依赖容量和读出协议。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
以低秩分解区分语义身份和空间分布。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
图像重建与语义迁移。
全局语义需要对变换稳定，局部重建需要保留空间布局。用低秩分解把概念与空间分布分开处理。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-036 · 阅读深度: abstract-only · 依据: WR-036 #067，报告第 32 页。书目与摘要，PMLR 306 摘要]
