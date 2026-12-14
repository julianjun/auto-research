---
id: "CARD:zhou2026-understanding-geometric-representations"
title: Understanding Geometric Representations in Self-Supervised Vision Transformers via Subspace Intervention
authors: [Weichen Zhou, Yawen Zou, Chunzhi Gu, Ran Dong, Haoran Xie, Chao Zhang]
year: 2026
venue: ECCV
doi: 10.1007/978-3-032-37627-5_20
arxiv_id: "2607.01987"
url: "https://doi.org/10.1007/978-3-032-37627-5_20"
tags: []
abstraction_tags: []
verified: verified
source: web WR-036
projects: [.]
status: draft
created: "2026-12-13T18:33:03+08:00"
updated: "2026-12-13T18:33:03+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "WR-036 #095，报告第 37 页。本地核对正文选段（预印本，另核正式出版信息），图 5、6，表 1，ECCV 卷 XXIX"
depth_gap: null
---

# Understanding Geometric Representations in Self-Supervised Vision Transformers via Subspace Intervention

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
通用视觉中的读出问题。相关工作与比较对象包括 DINOv2 与 MAE。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
在线性探针上截断奇异方向，比较不同层。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
峰值层编号限于特定模型和任务。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
在线性探针上截断奇异方向，比较不同层。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
24 层 DINOv2，法线、深度和语义分割。
先训练线性探针，再按奇异方向截断并测任务性能。论文所测 24 层 DINOv2 中，法线、深度与语义分割分别在第 18、21、24 层达到峰值。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #095，报告第 37 页。本地核对正文选段（预印本，另核正式出版信息），图 5、6，表 1，ECCV 卷 XXIX]
