---
id: "CARD:lee2026-soft-equivariance-regularization-invaria"
title: Soft Equivariance Regularization for Invariant Self-Supervised Learning
authors: [Joohyung Lee, Changhun Kim, Hyunsu Kim, Kwanhyung Lee, Juho Lee]
year: 2026
venue: ICLR
url: "https://proceedings.iclr.cc/paper_files/paper/2026/file/3be6511c8f56d0dca4b5ed59fdf9b2f4-Paper-Conference.pdf"
code_url: "https://github.com/aitrics-chris/SER"
tags: []
abstraction_tags: []
verified: verified
source: web WR-043
projects: [.]
status: draft
created: "2026-12-15T16:51:41+08:00"
updated: "2026-12-15T16:51:41+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: WR-043 本地核对。ICLR 2026 正文选读，§3–4、表 2、10–11，报告幻灯片 16–18。
depth_gap: needs_code_check
---

# Soft Equivariance Regularization for Invariant Self-Supervised Learning

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
如何保留位置和方向线索，同时让整体分类对几何变换稳定？

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
在中间层约束空间特征随已知几何变换而变，另测全局表示的分类性能。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
显式几何变换和真实染色变化的语义不同。该研究不构成光度不变性对血细胞有害的证据。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
在中间层约束空间特征随已知几何变换而变，另测全局表示的分类性能。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/aitrics-chris/SER
ImageNet-1k 预训练，报告线性分类、分布偏移和空间任务。
表 2，同为双视图，DINO 与加 SER 的 ImageNet-1k 线性 Top-1 为 67.37% 和 67.63%，ImageNet-Sketch 为 17.13% 和 18.07%。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-043 · 阅读深度: full-text · 依据: WR-043 本地核对。ICLR 2026 正文选读，§3–4、表 2、10–11，报告幻灯片 16–18。]
