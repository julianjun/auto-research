---
id: "CARD:kim2026-brain-specialized-self-supervised"
title: "Brain-Specialized Self-supervised Learning: Neuroanatomy-Aware Spatial Priors for 3D Brain MRI"
authors:
- Kyeong Ho Kim
- Minkyeong Kwon
- Yu-Mi Kim
- Mi Kyung Kim
- Min-Ho Shin
- Insung Chung
- Sang Baek Koh
- Hyeon Chang Kim
year: 2026
venue: MICCAI
doi: 10.1007/978-3-032-38069-2_5
url: "https://papers.miccai.org/miccai-2026/0123-Paper3889.html"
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
read_depth: full-text
evidence_loc: "WR-036 #038，报告第 26 页。本地核对正文选段，表 1、2，图 3"
depth_gap: null
---

# Brain-Specialized Self-supervised Learning: Neuroanatomy-Aware Spatial Priors for 3D Brain MRI

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
脑 MRI中的空间先验问题。相关工作与比较对象包括 三维 iBOT 基线。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
用区域纯度与熵分析空间混合，并使用距离加权去相关。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
不同任务并非一致获益。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
用区域纯度与熵分析空间混合，并使用距离加权去相关。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
三维脑 MRI 与 ADNI。
本研究中的解剖图谱监督降低了部分任务表现。14³ 体素的 token 常横跨多个脑区，距离加权去相关在部分细粒度任务上有增益。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
三维脑 MRI 与 ADNI。

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #038，报告第 26 页。本地核对正文选段，表 1、2，图 3]
