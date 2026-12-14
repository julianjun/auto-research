---
id: "CARD:zhang2025-concerto-joint-2d-3d"
title: "Concerto: Joint 2D-3D Self-Supervised Learning Emerges Spatial Representations"
authors: [Yujia Zhang, Xiaoyang Wu, Yixing Lao, Chengyao Wang, Zhuotao Tian, Naiyan Wang, Hengshuang Zhao]
year: 2025
venue: NeurIPS
doi: 10.52202/085713-2338
url: "https://proceedings.neurips.cc/paper_files/paper/2025/hash/649a31f2cb31a73b92c68b15bbf44442-Abstract-Conference.html"
tags: []
abstraction_tags: []
verified: verified
source: web WR-036
projects: [.]
status: draft
created: "2026-12-13T18:32:35+08:00"
updated: "2026-12-13T18:32:35+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "WR-036 #028，报告第 13、24 页。本地核对正文选段，图 1，表 1，§2"
depth_gap: null
---

# Concerto: Joint 2D-3D Self-Supervised Learning Emerges Spatial Representations

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
三维点云中的互补性问题。相关工作与比较对象包括 Sonata 与投影到点云的 DINOv2。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
比较二维、三维、特征拼接与联合预训练。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
拼接本身已有收益，联合学习相对拼接的增量为 1.41 点。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
比较二维、三维、特征拼接与联合预训练。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
ScanNet 验证集，冻结线性探测。
冻结线性探测的 ScanNet 验证集 mIoU 分别为 DINOv2 63.09、Sonata 72.52、特征拼接 75.91、联合自监督 77.32。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #028，报告第 13、24 页。本地核对正文选段，图 1，表 1，§2]
