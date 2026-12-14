---
id: "CARD:feng2025-evolved-hierarchical-masking-self"
title: Evolved Hierarchical Masking for Self-Supervised Learning
authors: [Zhanzhou Feng, Shiliang Zhang]
year: 2025
venue: TPAMI
doi: 10.1109/tpami.2024.3490776
url: "https://doi.org/10.1109/tpami.2024.3490776"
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
read_depth: abstract-only
evidence_loc: "WR-036 #079，报告第 34 页。书目与摘要，期刊摘要，DOI 10.1109/TPAMI.2024.3490776"
depth_gap: needs_fulltext
---

# Evolved Hierarchical Masking for Self-Supervised Learning

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
通用视觉中的裁剪问题。相关工作与比较对象包括 固定掩码的 MIM。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
让训练掩码随学习进度从纹理过渡到语义。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
优化日程和掩码集合都影响结果。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
让训练掩码随学习进度从纹理过渡到语义。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
掩码图像建模预训练。
模型早、晚期能理解的内容不同。让掩码随模型从纹理到语义层级逐步变化。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-036 · 阅读深度: abstract-only · 依据: WR-036 #079，报告第 34 页。书目与摘要，期刊摘要，DOI 10.1109/TPAMI.2024.3490776]
