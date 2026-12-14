---
id: "CARD:krul2026-imagenet-radiologynet-or-radimagenet"
title: ImageNet, RadiologyNET, or RadImageNet? Evaluating Pretraining Across CT, MRI, and X-Ray Classification
authors: [Luka Kršul, Dominik Vičević, Franko Hržić, Ivan Štajduhar, Mateja Napravnik]
year: 2026
venue: Journal of Imaging
doi: 10.3390/jimaging12100501
url: "https://doi.org/10.3390/jimaging12100501"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-13T12:14:33+08:00"
updated: "2026-12-13T12:14:33+08:00"
author: codex_coder
card_scope: algo_idea
read_depth: full-text
evidence_loc: WR-035 P84，网页端正文选读， §2.1–3.2、讨论与局限，表格值按结果段
depth_gap: null
---

# ImageNet, RadiologyNET, or RadImageNet? Evaluating Pretraining Across CT, MRI, and X-Ray Classification

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
自然图和影像专用初始化在二维切片迁移时哪种更稳

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
固定架构全量微调，验证损失选模，比较随机、ImageNet、RadiologyNET、RadImageNet

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
图像级切分，优化适配、数据与来源相关性未充分排除

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
固定架构全量微调，验证损失选模，比较随机、ImageNet、RadiologyNET、RadImageNet

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P84，网页端正文选读， §2.1–3.2、讨论与局限，表格值按结果段]
