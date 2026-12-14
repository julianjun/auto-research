---
id: "CARD:li2025-pathvq-reforming-computational-pathology"
title: "PathVQ: Reforming Computational Pathology Foundation Model for Whole Slide Image Analysis via Vector Quantization"
authors: [Honglin Li, Zhongyi Shui, Yunlong Zhang, Chenglu Zhu, Lin Yang]
year: 2025
venue: NeurIPS
doi: 10.52202/085713-2086
url: "https://proceedings.neurips.cc/paper_files/paper/2025/hash/59f278de1619bdb6b53fd04e8e0976e0-Abstract-Conference.html"
tags: []
abstraction_tags: []
verified: verified
source: web WR-036
projects: [.]
status: draft
created: "2026-12-13T18:32:34+08:00"
updated: "2026-12-13T18:32:34+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "WR-036 #001，报告第 4、19 页。本地核对正文选段，图 1、4，表 1"
depth_gap: null
---

# PathVQ: Reforming Computational Pathology Foundation Model for Whole Slide Image Analysis via Vector Quantization

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
病理中的读出问题。相关工作与比较对象包括 UNI、UNI-2、ABMIL。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
向量量化图块内部的局部 token，再卷积重组并做多实例聚合。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
还改变了信息重组和训练过程，不能把全部 AUC 增益归给保留局部特征。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
向量量化图块内部的局部 token，再卷积重组并做多实例聚合。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
BRACS，UNI、UNI-2 与 ABMIL。
全切片通常只存每个图块的 CLS。先测能否重建空间 token，再测 BRACS。UNI + ABMIL 的 AUC 为 0.875，换 UNI-2 为 0.887，保留并量化 UNI 局部特征为 0.902。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
BRACS，UNI、UNI-2 与 ABMIL。

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #001，报告第 4、19 页。本地核对正文选段，图 1、4，表 1]
