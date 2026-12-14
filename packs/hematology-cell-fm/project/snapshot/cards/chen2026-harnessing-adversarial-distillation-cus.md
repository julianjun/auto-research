---
id: "CARD:chen2026-harnessing-adversarial-distillation-cus"
title: Harnessing Adversarial Distillation to Customise Debiased, Disease-Specific Pathology Foundation Models for Breast Cancer
authors: [Zhiwei Chen, Yang Hu, Yuxiang Xiao, Yakun Ju, Tianyang Zhang, Yingxue Xu, Wei Li, Hao Chen]
year: 2026
venue: MICCAI
doi: 10.1007/978-3-032-38224-5_20
url: "https://papers.miccai.org/miccai-2026/0447-Paper0753.html"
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
read_depth: abstract-only
evidence_loc: "WR-036 #014，报告第 21 页。书目与摘要，主会摘要与公开评议"
depth_gap: needs_fulltext
---

# Harnessing Adversarial Distillation to Customise Debiased, Disease-Specific Pathology Foundation Models for Breast Cancer

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
病理中的蒸馏问题。相关工作与比较对象包括 多癌种病理教师与乳腺专用学生。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
用干扰属性预测模型辅助对抗蒸馏。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
外部任务表现不足以单独证明站点偏差已消除。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
用干扰属性预测模型辅助对抗蒸馏。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
乳腺癌，三个外部队列。
用边缘等干扰目标的预测模型进行对抗式蒸馏，在三个外部乳腺队列评估学生模型。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
乳腺癌，三个外部队列。

## 笔记


[来源: WR-036 · 阅读深度: abstract-only · 依据: WR-036 #014，报告第 21 页。书目与摘要，主会摘要与公开评议]
