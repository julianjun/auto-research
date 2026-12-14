---
id: "CARD:wu2024-voco-simple-yet-effective"
title: "VoCo: A Simple-yet-Effective Volume Contrastive Learning Framework for 3D Medical Image Analysis"
authors: [Linshan Wu, Jiaxin Zhuang, Hao Chen]
year: 2024
venue: CVPR
doi: 10.1109/cvpr52733.2024.02158
arxiv_id: "2402.17300"
url: "https://openaccess.thecvf.com/content/CVPR2024/html/Wu_VoCo_A_Simple-yet-Effective_Volume_Contrastive_Learning_Framework_for_3D_Medical_CVPR_2024_paper.html"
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
evidence_loc: "WR-036 #045，报告第 27 页。网页端正文选读，图 1、方法"
depth_gap: needs_fulltext
---

# VoCo: A Simple-yet-Effective Volume Contrastive Learning Framework for 3D Medical Image Analysis

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
医学分割中的空间先验问题。相关工作与比较对象包括 三维图像对比预训练。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
通过子体积与基准区域的关系学习空间位置。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
依赖相对的位置关系。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
通过子体积与基准区域的关系学习空间位置。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
三维医学影像体积预训练。
不同患者的器官相对位置可作为无需标签的监督。通过裁剪子体积与一组基准区域的关系学习位置。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
三维医学影像体积预训练。

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #045，报告第 27 页。网页端正文选读，图 1、方法]
