---
id: "CARD:cuttano2026-insid3-training-free-context"
title: "INSID3: Training-Free In-Context Segmentation with DINOv3"
authors: [Claudia Cuttano, Gabriele Trivigno, Christoph Reich, Daniel Cremers, Carlo Masone, Stefan Roth]
year: 2026
venue: CVPR
arxiv_id: "2603.28480"
url: "https://openaccess.thecvf.com/content/CVPR2026/html/Cuttano_INSID3_Training-Free_In-Context_Segmentation_with_DINOv3_CVPR_2026_paper.html"
tags: []
abstraction_tags: []
verified: verified
source: web WR-036
projects: [.]
status: draft
created: "2026-12-13T18:33:02+08:00"
updated: "2026-12-13T18:33:02+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "WR-036 #062，报告第 31 页。本地核对正文选段，补充材料 A.1 与表 4，SPair-71k"
depth_gap: null
---

# INSID3: Training-Free In-Context Segmentation with DINOv3

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
通用视觉中的空间先验问题。相关工作与比较对象包括 DINOv3 与 DINOv2 特征。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
用噪声输入估计位置子空间并去偏。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
对伪影训练来源的解释仍属假说。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
用噪声输入估计位置子空间并去偏。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
上下文分割、语义对应与两代 DINO 对照。
SPair-71k 上去除位置偏差后，DINOv2 的 PCK@0.10 从 50.5% 到 50.8%，DINOv3 从 45.0% 到 50.0%。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #062，报告第 31 页。本地核对正文选段，补充材料 A.1 与表 4，SPair-71k]
