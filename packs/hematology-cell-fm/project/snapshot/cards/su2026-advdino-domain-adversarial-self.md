---
id: "CARD:su2026-advdino-domain-adversarial-self"
title: "AdvDINO: Domain-Adversarial Self-Supervised Representation Learning for Spatial Proteomics."
authors: [Stella Su, Marc Harary, R. D. Scott, William E. Lotter]
year: 2026
venue: MIDL
url: "https://proceedings.mlr.press/v315/su26a.html"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-13T18:22:04+08:00"
updated: "2026-12-13T18:22:04+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "WR-036 #055，报告第 29 页。本地核对正文选段，数据集说明、表 1 及跨队列分析"
depth_gap: null
---

# AdvDINO: Domain-Adversarial Self-Supervised Representation Learning for Spatial Proteomics.

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
病理，捷径。多重免疫荧光上的 DINOv2

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
AdvDINO 在 DINOv2 中引入梯度反转，抑制切片来源信息，分别检查表型聚类、迁移和弱监督预后。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
切片与患者身份可能相关。表 1 的均值与标准差不足以证明单独的生存获益。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
AdvDINO 在 DINOv2 中引入梯度反转，抑制切片来源信息，分别检查表型聚类、迁移和弱监督预后。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
none
多重免疫荧光，肺癌队列 414 位患者的 435 个原发灶样本，另考察乳腺队列。
表 1 报告 AdvDINO 和 DINOv2 的预后 C-index 分别为 0.799±0.034 与 0.789±0.028。另报告肺癌表型聚类和乳腺队列迁移。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
多重免疫荧光，肺癌队列 414 位患者的 435 个原发灶样本，另考察乳腺队列。 表 1 报告 AdvDINO 和 DINOv2 的预后 C-index 分别为 0.799±0.034 与 0.789±0.028。另报告肺癌表型聚类和乳腺队列迁移。

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #055，报告第 29 页。本地核对正文选段，数据集说明、表 1 及跨队列分析]
