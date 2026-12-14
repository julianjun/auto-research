---
id: "CARD:bolo2025-comparison-retfound-supervised-convolut"
title: Comparison of RETFound and a Supervised Convolutional Neural Network for Detection of Referable Glaucoma from Fundus Photographs
authors:
- Kyle A. Bolo
- Tran Huy Nguyen
- Sreenidhi Iyengar
- Zhiwei Li
- Van Nguyen
- Brandon J. Wong
- L. Jiun
- José Luis Ambite
year: 2026
venue: Ophthalmology Science
doi: 10.1016/j.xops.2025.101008
url: "https://doi.org/10.1016/j.xops.2025.101008"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-13T12:13:50+08:00"
updated: "2026-12-13T12:13:50+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: WR-035 P75，网页端正文选读，方法、图 2、表 2–3、局限。2025-11-12 在线，2026-02 卷期，合并题名不同的 medRxiv 版本。Crossref 正式卷期为 2026 年 2 月
depth_gap: needs_fulltext
---

# Comparison of RETFound and a Supervised Convolutional Neural Network for Detection of Referable Glaucoma from Fundus Photographs

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
可转诊青光眼标签的高特异度筛查

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
各架构分别全图与裁剪训练测试，RETFound_mae_meh 默认超参，裁剪后人工复核

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
并非锁定单一阈值。外部病例构成和设备亦变。摘要最佳工作点两指标与表 2 顺序不一致

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
none

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
unknown
LAC DHS 8,996 训练、3,002 验证。内测 500 人千图，USC 203 人 300 图，开发与内测按人分开
表 2–3 固定特异度 .95，裁剪与全图 RETFound 敏感度内测 .614/.412，外测 .193/.460

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
LAC DHS 8,996 训练、3,002 验证。内测 500 人千图，USC 203 人 300 图，开发与内测按人分开

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P75，网页端正文选读，方法、图 2、表 2–3、局限。2025-11-12 在线，2026-02 卷期，合并题名不同的 medRxiv 版本。Crossref 正式卷期为 2026 年 2 月]
