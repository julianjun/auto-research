---
id: "CARD:wu2025-sonata-self-supervised-learning"
title: "Sonata: Self-Supervised Learning of Reliable Point Representations"
authors:
- Xiaoyang Wu
- Daniel DeTone
- Duncan Frost
- Tianwei Shen
- Chris Xie
- Nan Yang
- Jakob Engel
- Richard Newcombe
year: 2025
venue: CVPR
doi: 10.1109/cvpr52734.2025.02067
arxiv_id: "2503.16429"
url: "https://openaccess.thecvf.com/content/CVPR2025/html/Wu_Sonata_Self-Supervised_Learning_of_Reliable_Point_Representations_CVPR_2025_paper.html"
tags: []
abstraction_tags: []
verified: verified
source: web WR-036
projects: [.]
status: draft
created: "2026-12-13T18:32:37+08:00"
updated: "2026-12-13T18:32:37+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "WR-036 #088，报告第 36 页。网页端正文选读，正文动机与 CVPR 主会目录"
depth_gap: needs_fulltext
---

# Sonata: Self-Supervised Learning of Reliable Point Representations

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
三维点云中的捷径问题。相关工作与比较对象包括 点云教师学生自蒸馏。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
分析高度、法向及监督尺度产生的捷径。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
原生点云训练，不能等同于直接迁移图像权重。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
分析高度、法向及监督尺度产生的捷径。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
点云自监督、线性探测与全量微调。
全调好仍可能只学到高度、法向等捷径。用线性探测、扰乱空间线索和改变监督尺度检验表征。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #088，报告第 36 页。网页端正文选读，正文动机与 CVPR 主会目录]
