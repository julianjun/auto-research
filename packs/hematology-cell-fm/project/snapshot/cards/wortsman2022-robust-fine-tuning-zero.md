---
id: "CARD:wortsman2022-robust-fine-tuning-zero"
title: Robust Fine-Tuning of Zero-Shot Models
authors:
- Mitchell Wortsman
- Gabriel Ilharco
- Jong Wook Kim
- Mike Li
- Simon Kornblith
- Rebecca Roelofs
- Raphael Gontijo Lopes
- Hannaneh Hajishirzi
year: 2022
venue: 2022 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)
doi: 10.1109/cvpr52688.2022.00780
arxiv_id: "2109.01903"
url: "https://arxiv.org/abs/2109.01903"
code_url: "https://github.com/mlfoundations/wise-ft"
tags: []
abstraction_tags: []
verified: verified
source: web WR-028
projects: [.]
status: draft
created: "2026-12-12T20:29:50+08:00"
updated: "2026-12-12T20:29:50+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text+code
evidence_loc: 表1，§4，附录D.2，src/wise_ft.py
depth_gap: null
---

# Robust Fine-Tuning of Zero-Shot Models

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
ImageNet单源，调分类层或端到端，再与原模型权重线性插值

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
固定系数0.5与每列选最优系数分列

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
原始CLIP预训练集未完整公开。五目标标签口径不同

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
固定系数0.5与每列选最优系数分列

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/mlfoundations/wise-ft
V2与Sketch按千类，R/A为200类，ObjectNet有113对应类。WIT与B未逐图排除
L/14@336微调与固定插值在V2分别76.8和79.5，ImageNet验证86.2和86.8

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-028 · 阅读深度: full-text+code · 依据: 表1，§4，附录D.2，src/wise_ft.py]
