---
id: "CARD:tang2026-extra-tokens-matter-disentangled"
title: "The Extra Tokens Matter: Disentangled Representation Learning with Vision Transformers"
authors: [Maofeng Tang, Hairong Qi]
year: 2026
venue: ICML
url: "https://proceedings.mlr.press/v306/tang26s.html"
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
evidence_loc: "WR-036 #066，报告第 32 页。书目与摘要，PMLR 306 摘要"
depth_gap: needs_fulltext
---

# The Extra Tokens Matter: Disentangled Representation Learning with Vision Transformers

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
通用视觉中的任务粒度问题。相关工作与比较对象包括 ViT 附加 token、DINOv2。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
以多视图约束和多阶段聚合分解附加 token 的语义。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
解耦指标与任务表现应分开解释。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
以多视图约束和多阶段聚合分解附加 token 的语义。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
ImageNet-1K。
额外 token 可承担内部计算，但不保证语义可分。用多视图约束和多阶段聚合检验能否形成部件分工并避免坍塌。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-036 · 阅读深度: abstract-only · 依据: WR-036 #066，报告第 32 页。书目与摘要，PMLR 306 摘要]
