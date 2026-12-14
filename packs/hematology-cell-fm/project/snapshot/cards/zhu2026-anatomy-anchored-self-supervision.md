---
id: "CARD:zhu2026-anatomy-anchored-self-supervision"
title: "Anatomy-Anchored Self-Supervision: Distilling Vision Foundation Models for Invariant Ultrasound Representation"
authors: [Chunzheng Zhu, Yijun Wang, Jianxin Lin, Feng Wang, Hongwei Wang, Lei Zhao, Shengli Li, Kenli Li]
year: 2026
venue: MICCAI
doi: 10.1007/978-3-032-38062-3_4
arxiv_id: "2605.25402"
url: "https://papers.miccai.org/miccai-2026/0053-Paper1980.html"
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
evidence_loc: "WR-036 #054，报告第 29 页。本地核对正文选段，表 2 的 UDIAT-B 组件与扰动分解"
depth_gap: null
---

# Anatomy-Anchored Self-Supervision: Distilling Vision Foundation Models for Invariant Ultrasound Representation

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
超声中的裁剪问题。相关工作与比较对象包括 帧级超声自监督。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
以解剖区域为锚进行蒸馏和局部恢复。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
区域生成器用过图像与掩膜对。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
以解剖区域为锚进行蒸馏和局部恢复。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
超声 UDIAT-B。
表 2 的 UDIAT-B 分割中，完整 AnaUS 的 Dice 为 85.9%，右侧去掉全部 CEP 的对照为 84.7%。区域生成器使用过成对图像和掩膜。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
超声 UDIAT-B。

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #054，报告第 29 页。本地核对正文选段，表 2 的 UDIAT-B 组件与扰动分解]
