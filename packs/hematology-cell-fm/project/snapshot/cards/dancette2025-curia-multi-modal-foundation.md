---
id: "CARD:dancette2025-curia-multi-modal-foundation"
title: "Curia: A Multi-Modal Foundation Model for Radiology"
authors:
- Corentin Dancette
- Julien Khlaut
- Antoine Saporta
- Helene Philippe
- Elodie Ferreres
- Baptiste Callard
- Théo Danielou
- Léo Alberge
year: 2025
venue: arXiv
arxiv_id: "2509.06830"
url: "https://arxiv.org/abs/2509.06830"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-13T18:22:27+08:00"
updated: "2026-12-13T18:22:27+08:00"
author: codex_coder
card_scope: algo_idea
read_depth: full-text
evidence_loc: "WR-036 #094，报告第 37 页。本地核对正文选段，预印本图 1 与训练方法"
depth_gap: null
---

# Curia: A Multi-Modal Foundation Model for Radiology

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
放射影像，基线。CT 与 MRI 的 DINOv2

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
原始 Curia 使用 DINOv2 在放射影像上预训练，CT 和 MRI 按二维图像计数。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
仅核实 arXiv 版本，同一成像检查可包含多张二维图，不能将图像量换算为病例数。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
原始 Curia 使用 DINOv2 在放射影像上预训练，CT 和 MRI 按二维图像计数。

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #094，报告第 37 页。本地核对正文选段，预印本图 1 与训练方法]
