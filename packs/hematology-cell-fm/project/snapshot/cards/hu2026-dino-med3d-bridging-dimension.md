---
id: "CARD:hu2026-dino-med3d-bridging-dimension"
title: "DINO-Med3D: Bridging Dimension and Domain Gaps in Volumetric Segmentation via Progressive Adaptation"
authors: [Haoyu Hu, Xiyao Ma, Shiqi Liu, Linsen Zhang, Xiaoliang Xie, Xiaohu Zhou, Zeng-Guang Hou]
year: 2026
venue: MICCAI
doi: 10.1007/978-3-032-38072-2_14
url: "https://papers.miccai.org/miccai-2026/0283-Paper3353.html"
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
evidence_loc: "WR-036 #036，报告第 15、26 页。本地核对正文选段，表 2、3"
depth_gap: null
---

# DINO-Med3D: Bridging Dimension and Domain Gaps in Volumetric Segmentation via Progressive Adaptation

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
医学分割中的空间上下文问题。相关工作与比较对象包括 DINOv3 从逐片到多切片输入。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
逐步适配二维特征并改变输入切片数。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
不同器官、层厚和视野下切片数的作用不同。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
逐步适配二维特征并改变输入切片数。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
MSD-Colon 与 BraTS。
MSD-Colon 上输入 1、3、5 张切片的 DSC 分别为 44.26、53.28、33.10。BraTS 的变化小得多。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
MSD-Colon 与 BraTS。

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #036，报告第 15、26 页。本地核对正文选段，表 2、3]
