---
id: "CARD:you2026-learning-accurate-segmentation-purely"
title: Learning Accurate Segmentation Purely from Self-Supervision
authors: [Zuyao You, Zuxuan Wu, Yu-Gang Jiang]
year: 2026
venue: ECCV
doi: 10.1007/978-3-032-37152-2_26
arxiv_id: "2602.23759"
url: "https://doi.org/10.1007/978-3-032-37152-2_26"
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
evidence_loc: "WR-036 #096，报告第 38 页。本地核对正文选段（预印本，另核正式出版信息），方法与实验，ECCV 卷 LXVIII"
depth_gap: null
---

# Learning Accurate Segmentation Purely from Self-Supervision

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
图像分割中的边界问题。相关工作与比较对象包括 冻结 DINOv3-7B 的图块亲和图。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
迭代图块聚类并以细化伪标签训练分割头。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
前景显著性不等于小目标检出。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
迭代图块聚类并以细化伪标签训练分割头。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
自监督前景分割。
自监督特征提供粗前景，直接图切割不保证连贯掩膜。迭代优化图块聚类，再用改进的伪掩膜监督分割头。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #096，报告第 38 页。本地核对正文选段（预印本，另核正式出版信息），方法与实验，ECCV 卷 LXVIII]
