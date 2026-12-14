---
id: "CARD:lappe2025-register-cls-tokens-induce"
title: Register and [CLS] tokens induce a decoupling of local and global features in large ViTs
authors: [Alexander Lappe, Martin Giese]
year: 2025
venue: NeurIPS
doi: 10.52202/085713-0037
url: "https://proceedings.neurips.cc/paper_files/paper/2025/hash/01bcbd34b02f3da9700a3ddd0480c156-Abstract-Conference.html"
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
read_depth: abstract-only
evidence_loc: "WR-036 #059，报告第 30 页。书目与摘要，主会摘要，局部与全局特征分析"
depth_gap: needs_fulltext
---

# Register and [CLS] tokens induce a decoupling of local and global features in large ViTs

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
通用视觉中的解释问题。相关工作与比较对象包括 带寄存器与不带寄存器的 ViT。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
分析寄存器及 CLS 对局部和全局特征的影响。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
注意力图外观不足以说明局部信息的用途。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
分析寄存器及 CLS 对局部和全局特征的影响。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
不同 ViT 的注意力和 token。
注意力图不一定能揭示局部信息如何进入全局表示。无显式寄存器时 CLS 也能产生类似现象。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-036 · 阅读深度: abstract-only · 依据: WR-036 #059，报告第 30 页。书目与摘要，主会摘要，局部与全局特征分析]
