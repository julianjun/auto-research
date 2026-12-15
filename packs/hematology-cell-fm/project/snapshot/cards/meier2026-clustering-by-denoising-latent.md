---
id: "CARD:meier2026-clustering-by-denoising-latent"
title: "Clustering by Denoising: Latent plug-and-play diffusion for single-cell embeddings"
authors: [Dominik Meier, Shixing Yu, Sagnik Nandy, PROMIT GHOSAL, Kyra Gan]
year: 2026
venue: ICLR
url: "https://proceedings.iclr.cc/paper_files/paper/2026/hash/20f4f485d61119eb36418892f9a105e1-Abstract-Conference.html"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-15T21:29:06+08:00"
updated: "2026-12-15T21:29:06+08:00"
author: codex_coder
card_scope: algo_full
read_depth: abstract-only
evidence_loc: "ICLR 2026 · 常规主轨（Main） · ICLR Proceedings书目与摘要。中文摘记来自 CellPapers2026.html #101 · 单细胞注释、聚类与表示 · 潜空间去噪聚类，未经全文核对。"
depth_gap: needs_fulltext
---

# Clustering by Denoising: Latent plug-and-play diffusion for single-cell embeddings

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
【导读摘录】低维嵌入把近似细胞挤在一起，继续在低维空间去噪可能抹去原始差别。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
【导读摘录】把观测与去噪分在两个空间，在低维使用扩散先验，同时回到高维观测校正采样。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
（待填写）

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
【导读摘录】把观测与去噪分在两个空间，在低维使用扩散先验，同时回到高维观测校正采样。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
（待填写）

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
（待填写）

## 笔记


[来源: 手动投喂 · 阅读深度: abstract-only · 依据: ICLR 2026 · 常规主轨（Main） · ICLR Proceedings书目与摘要。中文摘记来自 CellPapers2026.html #101 · 单细胞注释、聚类与表示 · 潜空间去噪聚类，未经全文核对。]
