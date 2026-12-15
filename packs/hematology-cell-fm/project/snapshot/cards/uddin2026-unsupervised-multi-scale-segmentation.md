---
id: "CARD:uddin2026-unsupervised-multi-scale-segmentation"
title: Unsupervised Multi-Scale Segmentation of 3D Subcellular World with Stable Diffusion Foundation Model
authors: [Mostofa Rafid Uddin, HM Shadman Tabib, Thanh-Huy Nguyen, Kashish Gandhi, Min Xu]
year: 2026
venue: CVPR
url: "https://openaccess.thecvf.com/content/CVPR2026/html/Uddin_Unsupervised_Multi-Scale_Segmentation_of_3D_Subcellular_World_with_Stable_Diffusion_CVPR_2026_paper.html"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-15T21:28:59+08:00"
updated: "2026-12-15T21:28:59+08:00"
author: codex_coder
card_scope: algo_full
read_depth: abstract-only
evidence_loc: "CVPR 2026 · 常规主轨（Main） · CVF Open Access书目与摘要。中文摘记来自 CellPapers2026.html #047 · 三维分割、神经元与亚细胞结构 · 无监督亚细胞分割，未经全文核对。"
depth_gap: needs_fulltext
---

# Unsupervised Multi-Scale Segmentation of 3D Subcellular World with Stable Diffusion Foundation Model

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
【导读摘录】冷冻电镜断层图噪声大，亚细胞结构跨度大，逐体素标注困难。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
【导读摘录】在少量代表性子体积上聚合 Stable Diffusion 多层特征，阈值化并拆分粘连区域，用所得伪标签训练体分割模型。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
（待填写）

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
【导读摘录】在少量代表性子体积上聚合 Stable Diffusion 多层特征，阈值化并拆分粘连区域，用所得伪标签训练体分割模型。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
（待填写）

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
（待填写）

## 笔记


[来源: 手动投喂 · 阅读深度: abstract-only · 依据: CVPR 2026 · 常规主轨（Main） · CVF Open Access书目与摘要。中文摘记来自 CellPapers2026.html #047 · 三维分割、神经元与亚细胞结构 · 无监督亚细胞分割，未经全文核对。]
