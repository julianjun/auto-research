---
id: "CARD:venkataramanan2026-franca-nested-matryoshka-clus"
title: "Franca: Nested Matryoshka Clustering for Scalable Visual Representation Learning"
authors:
- Shashanka Venkataramanan
- Valentinos Pariza
- Mohammadreza Salehi
- Lukas Knobel
- Spyros Gidaris
- Elias Ramzi
- Andrei Bursuc
- Yuki M. Asano
year: 2026
venue: CVPR
arxiv_id: "2507.14137"
url: "https://openaccess.thecvf.com/content/CVPR2026/html/Venkataramanan_Franca_Nested_Matryoshka_Clustering_for_Scalable_Visual_Representation_Learning_CVPR_2026_paper.html"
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
evidence_loc: "WR-036 #073，报告第 33 页。网页端正文选读，图 4，压缩分析"
depth_gap: needs_fulltext
---

# Franca: Nested Matryoshka Clustering for Scalable Visual Representation Learning

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
通用视觉中的效率问题。相关工作与比较对象包括 DINOv2 的低维读出。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
通过嵌套聚类监督不同长度的特征前缀。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
原始 DINOv2 未针对直接截断训练。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
通过嵌套聚类监督不同长度的特征前缀。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
视觉表征压缩。
考察压缩后语义是否保留，用嵌套聚类让不同前缀维度都可用，比较精度随维度下降曲线。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #073，报告第 33 页。网页端正文选读，图 4，压缩分析]
