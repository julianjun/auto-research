---
id: "CARD:marsocci2026-pangaea-assessing-geospatial-founda"
title: "PANGAEA: Assessing Geospatial Foundation Models Capabilities through a Global and Inclusive Benchmark"
authors:
- Valerio Marsocci
- Yuru Jia
- Georges Le Bellier
- David Kerekes
- Liang Zeng
- Sebastian Hafner
- Sebastian Gerard
- Eric Brune
year: 2026
venue: IEEE Geoscience and Remote Sensing Magazine
doi: 10.1109/mgrs.2025.3628194
arxiv_id: "2412.04204"
url: "https://doi.org/10.1109/mgrs.2025.3628194"
code_url: "https://github.com/VMarsocci/pangaea-bench"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-13T12:13:00+08:00"
updated: "2026-12-13T12:13:00+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: WR-035 P48，网页端正文选读， 2024 公开稿 §4、附表 A3–A5，核官方仓库 README 题录与 2.0 修复项
depth_gap: needs_code_check
---

# PANGAEA: Assessing Geospatial Foundation Models Capabilities through a Global and Inclusive Benchmark

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
作物分割有光学与雷达，需选用传感器和时间融合

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
冻结编码器，切换模态与时间融合，接 UPerNet

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
IEEE 落地页验证受限，卷期与 DOI 交叉核作者仓库及期刊索引，2025 上线、2026 卷期，未逐格比对终版

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
冻结编码器，切换模态与时间融合，接 UPerNet

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/VMarsocci/pangaea-bench
PASTIS-R 法国 2433 影像块，每序列留六时相，具体地点泄漏未排除
公开稿表 A3 L-TAE 光学 38.51、联合 32.32、雷达 21.61 mIoU，表 A5 10% 光学 37.24、联合 32.80，无区间

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P48，网页端正文选读， 2024 公开稿 §4、附表 A3–A5，核官方仓库 README 题录与 2.0 修复项]
