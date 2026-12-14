---
id: "CARD:yang2024-depth-anything-unleashing-power"
title: "Depth Anything: Unleashing the Power of Large-Scale Unlabeled Data"
authors: [Lihe Yang, Bingyi Kang, Zilong Huang, Xiaogang Xu, Jiashi Feng, Hengshuang Zhao]
year: 2024
venue: CVPR
doi: 10.1109/cvpr52733.2024.00987
arxiv_id: "2401.10891"
url: "https://openaccess.thecvf.com/content/CVPR2024/html/Yang_Depth_Anything_Unleashing_the_Power_of_Large-Scale_Unlabeled_Data_CVPR_2024_paper.html"
tags: []
abstraction_tags: []
verified: verified
source: web WR-036
projects: [.]
status: draft
created: "2026-12-13T18:33:03+08:00"
updated: "2026-12-13T18:33:03+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "WR-036 #089，报告第 36 页。网页端正文选读，方法中教师初始化与语义辅助"
depth_gap: needs_fulltext
---

# Depth Anything: Unleashing the Power of Large-Scale Unlabeled Data

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
单目深度中的基线问题。相关工作与比较对象包括 DINOv2 初始化的深度模型。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
以标注和无标注数据学习单目深度。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
使用 DINOv2 作骨干，与纯自监督模型分开。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
以标注和无标注数据学习单目深度。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
半监督深度估计。
将真实标注和大规模无标签影像用于单目深度估计，V2 回看真值系统误差。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #089，报告第 36 页。网页端正文选读，方法中教师初始化与语义辅助]
