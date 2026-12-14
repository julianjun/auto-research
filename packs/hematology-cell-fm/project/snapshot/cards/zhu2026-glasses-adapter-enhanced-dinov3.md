---
id: "CARD:zhu2026-glasses-adapter-enhanced-dinov3"
title: "Glasses: Adapter-Enhanced DINOv3 with Boundary-Aware Multi-Scale Representations for Medical Image Segmentation"
authors: [Jiahao Zhu, Hengfei Cui, Hanlin Yin, Geng Chen, Yong Xia]
year: 2026
venue: MICCAI
doi: 10.1007/978-3-032-38085-2_22
url: "https://papers.miccai.org/miccai-2026/0429-Paper1781.html"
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
evidence_loc: "WR-036 #041，报告第 27 页。本地核对正文选段，表 3 最后两行"
depth_gap: null
---

# Glasses: Adapter-Enhanced DINOv3 with Boundary-Aware Multi-Scale Representations for Medical Image Segmentation

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
医学分割中的边界问题。相关工作与比较对象包括 DINOv3 与多尺度适配。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
对比独立式和嵌套式边界监督。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
Dice 与 HD 分列，原表未写 HD95。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
对比独立式和嵌套式边界监督。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
Synapse 分割。
Synapse 上将独立边界监督改为嵌套式，Dice 从 82.99 到 83.52，HD 从 19.49 到 12.28 mm。区域均分容易低估边界差异。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
Synapse 分割。

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #041，报告第 27 页。本地核对正文选段，表 3 最后两行]
