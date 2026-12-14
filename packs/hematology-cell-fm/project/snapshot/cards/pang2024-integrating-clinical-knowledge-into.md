---
id: "CARD:pang2024-integrating-clinical-knowledge-into"
title: Integrating Clinical Knowledge into Concept Bottleneck Models
authors: [Winnie Pang, Xueyi Ke, Satoshi Tsutsui, Bihan Wen]
year: 2024
venue: MICCAI
doi: 10.1007/978-3-031-72083-3_23
url: "https://papers.miccai.org/miccai-2024/415-Paper1786.html"
code_url: "https://github.com/PangWinnie0219/align_concept_cbm"
tags: [collision, same-track]
abstraction_tags: []
verified: verified
source: web WR-001
projects: [.]
status: complete
created: "2026-12-11T22:34:19+08:00"
updated: "2026-12-11T22:36:55+08:00"
author: codex_coder
evidence: full-text｜主文通读，图2、§2–4、表1–3，补表4–5与补图4。
bibliography_evidence:
- "https://papers.miccai.org/miccai-2024/415-Paper1786.html"
- "https://doi.org/10.1007/978-3-031-72083-3_23"
card_scope: algo_full
read_depth: full-text
evidence_loc: full-text｜主文通读，图2、§2–4、表1–3，补表4–5与补图4。
depth_gap: needs_code_check
---

# Integrating Clinical Knowledge into Concept Bottleneck Models

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
让模型判断细胞时，更重视专家认为对该类有用的形态。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
【推断】将一组属性概率置零引起的输出变化能代表模型对该属性的依赖。

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
每类分别给属性排重要性。训练时删除一项，按分类概率的变化量约束模型符合专家排序。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
白细胞排序来自一名专家对 50 张图的评价。域外考察类型，未证明中间属性正确，删除概率组还会产生非常规输入。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
用属性删除前后分类概率的变化约束模型符合专家的类内属性排序。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/PangWinnie0219/align_concept_cbm
PBC/WBCAtt→Scirep、RaabinWBC，Fitzpatrick 17k/SkinCon→DDI。
表1 ViT-B/16+MLP(128) 基线→加知识，宏 F1（%）PBC 99.72±0.02→99.63±0.04，Scirep 76.39±4.54→80.15±3.19，RaabinWBC 43.64±6.67→49.75±2.39。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
研究比较了 PBC 训练后的外部分类表现。

## 笔记


[来源: WR-001 · 阅读深度: full-text · 依据: full-text｜主文通读，图2、§2–4、表1–3，补表4–5与补图4。]
