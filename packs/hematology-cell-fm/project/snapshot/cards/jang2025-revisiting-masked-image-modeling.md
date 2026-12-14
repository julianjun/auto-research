---
id: "CARD:jang2025-revisiting-masked-image-modeling"
title: Revisiting Masked Image Modeling with Standardized Color Space for Domain Generalized Fundus Photography Classification
authors: [Eojin Jang, Myeongkyun Kang, Soopil Kim, Min Sagong, Sang Hyun Park]
year: 2025
venue: MICCAI
doi: 10.1007/978-3-032-04981-0_51
url: "https://papers.miccai.org/miccai-2025/0784-Paper4143.html"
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
evidence_loc: "WR-036 #018，报告第 22 页。本地核对正文选段，图 1，表 1–3"
depth_gap: null
---

# Revisiting Masked Image Modeling with Standardized Color Space for Domain Generalized Fundus Photography Classification

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
眼底中的域偏移问题。相关工作与比较对象包括 RETFound 全调、线性探测、LoRA。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
在标准色空间重建并联合双视图学习。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
包含重建和下游流程差异，各域排序不一致。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
在标准色空间重建并联合双视图学习。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
4DR 留一域眼底分类。
4DR 留一域测试中，RET-FT、RET-LP、RET-LoRA 平均准确率依次为 52.2%、48.7%、60.5%，标准色空间重建与双视图联合学习为 65.0%。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
4DR 留一域眼底分类。

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #018，报告第 22 页。本地核对正文选段，图 1，表 1–3]
