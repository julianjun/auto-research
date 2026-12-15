---
id: "CARD:palla2026-scalable-single-cell-gene"
title: Scalable Single-Cell Gene Expression Generation with Latent Diffusion Models
authors:
- Giovanni Palla
- Sudarshan Babu
- Payam Dibaeinia
- James D Pearce
- Donghui Li
- Aly A Khan
- Theofanis Karaletsos
- Jakub M. Tomczak
year: 2026
venue: ICML
url: "https://proceedings.mlr.press/v306/palla26a.html"
code_url: "https://github.com/czi-ai/scldm"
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
evidence_loc: "ICML 2026 · 常规主轨（Main） · PMLR 306书目与摘要。中文摘记来自 CellPapers2026.html #103 · 单细胞注释、聚类与表示 · 大规模表达生成 · scLDM，未经全文核对。"
depth_gap: needs_fulltext
---

# Scalable Single-Cell Gene Expression Generation with Latent Diffusion Models

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
【导读摘录】基因集合没有天然排列顺序，直接在高维表达上扩散还会增加计算负担。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
【导读摘录】以交叉注意力把无序输入汇聚为定长潜变量，在潜空间生成，再以对排列等变的方式解码。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
（待填写）

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
【导读摘录】以交叉注意力把无序输入汇聚为定长潜变量，在潜空间生成，再以对排列等变的方式解码。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/czi-ai/scldm
链接来自论文页，未核查实现。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
（待填写）

## 笔记


[来源: 手动投喂 · 阅读深度: abstract-only · 依据: ICML 2026 · 常规主轨（Main） · PMLR 306书目与摘要。中文摘记来自 CellPapers2026.html #103 · 单细胞注释、聚类与表示 · 大规模表达生成 · scLDM，未经全文核对。]
