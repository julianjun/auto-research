---
id: "CARD:kapl2026-are-object-centric-representations"
title: Are Object-Centric Representations Better at Compositional Generalization?
authors:
- Ferdinand Kapl
- Amir Mohammad Karimi-Mamaghan
- Maximilian Seitzer
- K. H. Johansson
- Carsten Marr
- Stefan Bauer
- Andrea Dittadi
year: 2026
venue: ICML
arxiv_id: "2602.16689"
url: "https://proceedings.mlr.press/v306/kapl26b.html"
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
read_depth: abstract-only
evidence_loc: "WR-036 #068，报告第 32 页。书目与摘要，PMLR 306 摘要"
depth_gap: needs_fulltext
---

# Are Object-Centric Representations Better at Compositional Generalization?

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
通用视觉中的评价问题。相关工作与比较对象包括 DINOv2、SigLIP2 和对象中心表征。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
在可控场景中留出未见属性组合。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
场景难度和数据量改变结论。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
在可控场景中留出未见属性组合。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
合成视觉问答，改变训练数据及下游预算。
在可控世界中留出属性组合。简单情形密集表示可能占优，困难组合与低样本时对象中心方案更有优势。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-036 · 阅读深度: abstract-only · 依据: WR-036 #068，报告第 32 页。书目与摘要，PMLR 306 摘要]
