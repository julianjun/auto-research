---
id: "CARD:weate2026-rapid-multi-species-malaria"
title: Rapid multi-species malaria parasite detection using deep learning
authors: [Frank Weate, Yunchuan Li, David Novotny, Erik Meijering, Jake Baum]
year: 2026
venue: npj Digital Medicine
doi: 10.1038/s41746-026-03307-9
url: "https://www.nature.com/articles/s41746-026-03307-9"
tags: []
abstraction_tags: []
verified: verified
source: web WR-027
projects: [.]
status: draft
created: "2026-12-12T20:29:50+08:00"
updated: "2026-12-12T20:29:50+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: 2026-09-30，表 1–3、7，图 2，Methods 中物镜、聚类及白细胞辅助训练。
depth_gap: null
---

# Rapid multi-species malaria parasite detection using deep learning

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
首先检测所有红细胞，感染分类另作。同一位置换两种物镜并对照人工计数。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
比较 YOLOv8 系和 DETR 等，选 v8n。DINOv2 特征用于构造折。40×试验含原模型、裁图及双峰尺度增强训练。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
非独立测试库之间的框 AP 比较。训练数据部分受限，未核到部署权重。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
比较 YOLOv8 系和 DETR 等，选 v8n。DINOv2 特征用于构造折。40×试验含原模型、裁图及双峰尺度增强训练。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
unknown
五种疟原虫含动物来源，3,102 图、286,264 细胞。按视野嵌入聚为五折，同位重拍 20 组。另加入 Raabin 595 张重标与伪标图。
同库 5 折 YOLOv8n 的 AP50 为 98.77±0.82%。相对人工中位数的细胞计数 MAE 在 100× 为 1.050，40× 原方法为 14.950，40× 双峰增强为 2.000。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
五种疟原虫含动物来源，3,102 图、286,264 细胞。按视野嵌入聚为五折，同位重拍 20 组。另加入 Raabin 595 张重标与伪标图。

## 笔记


[来源: WR-027 · 阅读深度: full-text · 依据: 2026-09-30，表 1–3、7，图 2，Methods 中物镜、聚类及白细胞辅助训练。]
