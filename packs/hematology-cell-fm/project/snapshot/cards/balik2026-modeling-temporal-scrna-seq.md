---
id: "CARD:balik2026-modeling-temporal-scrna-seq"
title: Modeling Temporal scRNA-seq Data with Latent Gaussian Process and Optimal Transport
authors: [Mehmet Yigit Balik, Harri Lähdesmäki]
year: 2026
venue: ICML
url: "https://proceedings.mlr.press/v306/balik26a.html"
code_url: "https://github.com/YigitBalik/LGP-OT"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-15T21:29:09+08:00"
updated: "2026-12-15T21:29:09+08:00"
author: codex_coder
card_scope: algo_full
read_depth: abstract-only
evidence_loc: "ICML 2026 · 常规主轨（Main） · PMLR 306书目与摘要。中文摘记来自 CellPapers2026.html #123 · 状态轨迹、谱系与调控 · 异步发育建模，未经全文核对。"
depth_gap: needs_fulltext
---

# Modeling Temporal scRNA-seq Data with Latent Gaussian Process and Optimal Transport

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
【导读摘录】同一采样时间的细胞未必处于同一生物阶段，而且无法观测同一细胞的完整轨迹。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
【导读摘录】以异方差高斯过程学习群体趋势，用最优传输对齐分布，另给细胞分配潜在时间。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
（待填写）

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
【导读摘录】以异方差高斯过程学习群体趋势，用最优传输对齐分布，另给细胞分配潜在时间。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/YigitBalik/LGP-OT
链接来自论文页，未核查实现。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
（待填写）

## 笔记


[来源: 手动投喂 · 阅读深度: abstract-only · 依据: ICML 2026 · 常规主轨（Main） · PMLR 306书目与摘要。中文摘记来自 CellPapers2026.html #123 · 状态轨迹、谱系与调控 · 异步发育建模，未经全文核对。]
