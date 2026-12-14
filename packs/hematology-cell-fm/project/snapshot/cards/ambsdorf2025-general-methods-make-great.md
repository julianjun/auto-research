---
id: "CARD:ambsdorf2025-general-methods-make-great"
title: "General Methods Make Great Domain-specific Foundation Models: A Case-study on Fetal Ultrasound"
authors:
- Jakob Ambsdorf
- Asbjørn Munk
- Sebastian Llambias
- Anders N. Christensen
- Kamil Mikolaj
- Randall Balestriero
- Martin G. Tolsgaard
- Aasa Feragen
year: 2025
venue: MICCAI
doi: 10.1007/978-3-032-04981-0_26
url: "https://papers.miccai.org/miccai-2025/0370-Paper4487.html"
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
evidence_loc: "WR-036 #091，报告第 37 页。本地核对正文选段，摘要，图 1"
depth_gap: null
---

# General Methods Make Great Domain-specific Foundation Models: A Case-study on Fetal Ultrasound

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
超声中的基线问题。相关工作与比较对象包括 领域 DINOv2 与通用、超声预训练模型。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
用已有 DINOv2 配方进行领域预训练。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
整套配方的成绩不能分解单个增强或正则贡献。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
用已有 DINOv2 配方进行领域预训练。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
胎儿超声分类、分割及少样本任务。
作者评估了领域预训练 DINOv2 在胎儿超声分类、分割和少样本任务中的表现。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
胎儿超声分类、分割及少样本任务。

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #091，报告第 37 页。本地核对正文选段，摘要，图 1]
