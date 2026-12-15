---
id: "CARD:gao2026-towards-scalable-context-aware"
title: Towards Scalable Context-Aware Single-Cell Spatial Transcriptomics Prediction from Histology Images
authors: [Zijun Gao, Chunbin Gu, Jinxi Xiang, Xiangde Luo, Pheng-Ann Heng]
year: 2026
venue: NeurIPS
url: "https://neurips.cc/virtual/2026/poster/151537"
code_url: "https://github.com/zjgao02/CELLO"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-15T21:29:04+08:00"
updated: "2026-12-15T21:29:04+08:00"
author: codex_coder
card_scope: algo_full
read_depth: abstract-only
evidence_loc: "NeurIPS 2026 · 常规主轨（Main） · NeurIPS 官方日程书目与摘要。中文摘记来自 CellPapers2026.html #087 · 空间组学与组织微环境 · 单细胞空间表达 · CELLO，未经全文核对。"
depth_gap: needs_fulltext
---

# Towards Scalable Context-Aware Single-Cell Spatial Transcriptomics Prediction from Histology Images

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
【导读摘录】给每个细胞重复运行一次病理编码器成本很高，孤立裁剪还丢失邻域。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
【导读摘录】整图只编码一次，在细胞位置采样特征，再以距离衰减交叉注意力吸收周围信息。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
（待填写）

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
【导读摘录】整图只编码一次，在细胞位置采样特征，再以距离衰减交叉注意力吸收周围信息。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/zjgao02/CELLO
链接来自论文页，未核查实现。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
（待填写）

## 笔记


[来源: 手动投喂 · 阅读深度: abstract-only · 依据: NeurIPS 2026 · 常规主轨（Main） · NeurIPS 官方日程书目与摘要。中文摘记来自 CellPapers2026.html #087 · 空间组学与组织微环境 · 单细胞空间表达 · CELLO，未经全文核对。]
