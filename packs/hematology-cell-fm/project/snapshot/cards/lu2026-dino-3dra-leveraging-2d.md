---
id: "CARD:lu2026-dino-3dra-leveraging-2d"
title: "DINO-3DRA: Leveraging 2D Foundation Model Semantics for 3D Cerebral Aneurysm Segmentation"
authors: [Jiayang Lu, Fengming Lin, Alejandro F. Frangi, Ali Sarrami-Foroushani]
year: 2026
venue: MICCAI
doi: 10.1007/978-3-032-38085-2_13
url: "https://papers.miccai.org/miccai-2026/0282-Paper2993.html"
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
evidence_loc: "WR-036 #035，报告第 15、25 页。本地核对正文选段，表 2，a1、a2、a4 行"
depth_gap: null
---

# DINO-3DRA: Leveraging 2D Foundation Model Semantics for 3D Cerebral Aneurysm Segmentation

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
医学分割中的负迁移问题。相关工作与比较对象包括 3D U-Net 与冻结 DINOv3-S。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
比较二维特征直接拼接、空间混合和校准。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
该表和摘要中的跨队列数据口径不同。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
比较二维特征直接拼接、空间混合和校准。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
三维动脉瘤分割，表 2 的架构消融。
表 2 中动脉瘤 Dice 从纯 3D 的 0.871 降到朴素拼接的 0.850，空间混合及校准为 0.899。多方向输入也未自然占优。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
三维动脉瘤分割，表 2 的架构消融。

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #035，报告第 15、25 页。本地核对正文选段，表 2，a1、a2、a4 行]
