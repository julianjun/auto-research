---
id: "CARD:liang2026-bipartite-graph-attention-based"
title: Bipartite Graph Attention-based Clustering for Large-scale scRNA-seq Data
authors: [Zhuomin Liang, Liang Bai, Xian Yang]
year: 2026
venue: ICML
url: "https://proceedings.mlr.press/v306/liang26a.html"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-15T21:29:07+08:00"
updated: "2026-12-15T21:29:07+08:00"
author: codex_coder
card_scope: algo_full
read_depth: abstract-only
evidence_loc: "ICML 2026 · 常规主轨（Main） · PMLR 306书目与摘要。中文摘记来自 CellPapers2026.html #106 · 单细胞注释、聚类与表示 · 大规模聚类 · BGFormer，未经全文核对。"
depth_gap: needs_fulltext
---

# Bipartite Graph Attention-based Clustering for Large-scale scRNA-seq Data

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
【导读摘录】直接计算所有细胞之间的注意力，成本随细胞数平方增长。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
【导读摘录】让每个细胞只与共享的可学习锚点交互，以二部图注意力得到聚类表示。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
（待填写）

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
【导读摘录】让每个细胞只与共享的可学习锚点交互，以二部图注意力得到聚类表示。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
（待填写）

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
（待填写）

## 笔记


[来源: 手动投喂 · 阅读深度: abstract-only · 依据: ICML 2026 · 常规主轨（Main） · PMLR 306书目与摘要。中文摘记来自 CellPapers2026.html #106 · 单细胞注释、聚类与表示 · 大规模聚类 · BGFormer，未经全文核对。]
