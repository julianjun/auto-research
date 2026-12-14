---
id: "CARD:kmen2026-towards-robust-foundation-models"
title: Towards robust foundation models for digital pathology
authors:
- Jonah Kömen
- Edwin D. de Jong
- Julius Hense
- Hannah Marienwald
- Jonas Dippel
- Philip Naumann
- Eric Marcus
- Lukas Ruff
year: 2026
venue: Nature Communications
doi: 10.1038/s41467-026-73923-2
url: "https://doi.org/10.1038/s41467-026-73923-2"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-13T18:21:45+08:00"
updated: "2026-12-13T18:21:45+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "WR-036 #003，报告第 6、19 页。本地核对正文选段，图 3、4，补充说明 7"
depth_gap: null
---

# Towards robust foundation models for digital pathology

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
病理，捷径。含 UNI2-h、Virchow、Virchow2、HIPT 在内的 20 个编码器

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
PathoROB 在控制训练集混杂强度后测量冻结表征的预测表现，并分解技术干扰。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
完全相关属于人为压力测试，区间横跨模型，无实际医院误诊率含义。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
PathoROB 在控制训练集混杂强度后测量冻结表征的预测表现，并分解技术干扰。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
none
Camelyon 肿瘤检测，20 个病理基础模型，平衡至完全相关为构造分布。
Camelyon 肿瘤检测，训练时医院与标签平衡时各模型准确率均超过 92%，完全相关时为 53%–87%。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
Camelyon 肿瘤检测，20 个病理基础模型，平衡至完全相关为构造分布。 Camelyon 肿瘤检测，训练时医院与标签平衡时各模型准确率均超过 92%，完全相关时为 53%–87%。

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #003，报告第 6、19 页。本地核对正文选段，图 3、4，补充说明 7]
