---
id: "CARD:yang2024-depth-anything-v2"
title: Depth Anything V2
authors: [Lihe Yang, Bingyi Kang, Zilong Huang, Zhen Zhao, Xiaogang Xu, Jiashi Feng, Hengshuang Zhao]
year: 2024
venue: NeurIPS
doi: 10.52202/079017-0688
arxiv_id: "2406.09414"
url: "https://proceedings.neurips.cc/paper_files/paper/2024/hash/26cfdcd8fe6fd75cc53e92963a656c58-Abstract-Conference.html"
tags: []
abstraction_tags: []
verified: verified
source: web WR-036
projects: [.]
status: draft
created: "2026-12-13T18:33:01+08:00"
updated: "2026-12-13T18:33:01+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "WR-036 #031，报告第 9、25 页。本地核对正文选段，图 3–4，表 6，附录 B.5 表 12"
depth_gap: null
---

# Depth Anything V2

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
单目深度中的监督质量问题。相关工作与比较对象包括 DINOv2 骨干的 Depth Anything V1。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
对比真实标签和教师监督，另测透明及反光表面。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
完整版本还改变教师规模与数据来源。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
对比真实标签和教师监督，另测透明及反光表面。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
DIML 同图监督对照、DA-2K 及透明表面挑战。
回查透明、反光和细结构的深度真值。用同一批 DIML 图像换监督，DA-2K 准确率 80.2%→89.7%。透明表面挑战零样本 δ1 由 V1 的 0.535 到 V2 的 0.836。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #031，报告第 9、25 页。本地核对正文选段，图 3–4，表 6，附录 B.5 表 12]
