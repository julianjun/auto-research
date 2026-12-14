---
id: "CARD:xiao2020-what-should-not-be"
title: What Should Not Be Contrastive in Contrastive Learning
authors: [Tete Xiao, Xiaolong Wang, Alexei A. Efros, Trevor Darrell]
year: 2021
venue: ICLR
arxiv_id: "2008.05659"
url: "https://iclr.cc/virtual/2021/poster/2809"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-13T12:19:14+08:00"
updated: "2026-12-13T12:19:14+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: 本地正文选读。ICLR 官方海报条目 2809，arXiv 2008.05659v2 第 3–4 节、图 2、表 1、4–5 与表 5 后的消融讨论，未核代码。
depth_gap: needs_fulltext
---

# What Should Not Be Contrastive in Contrastive Learning

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
在不同下游任务对颜色、纹理和方向的需求不同时，预训练对增强一概做不变处理会损失什么？

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
LooC 共享主干，为不同增强构造分别保留一种变化的表示空间，与共同不变表示并行。LooC++ 比较使用不同表示组合的结果。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
仅自然图像任务。表 5 拼接会改变特征维度，不能单独证明某个纹理因素的因果效应。主列未给区间。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
对同一特征因素同时查看细粒度分类与扰动稳健性，辨别该因素何时有益、何时有害。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
none
IN-100 子集预训练，冻结特征后用线性分类等方式评估 IN-100、iNat-1k、Flowers-102 与受扰动的 IN-C-100。
表 5 从全不变特征改为额外拼接纹理相关特征，iNat-1k top-1 从 38.5% 到 43.0%，IN-C-100 all-top-1 从 48.0% 到 44.1%。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: 手动投喂 · 阅读深度: full-text · 依据: 本地正文选读。ICLR 官方海报条目 2809，arXiv 2008.05659v2 第 3–4 节、图 2、表 1、4–5 与表 5 后的消融讨论，未核代码。]
