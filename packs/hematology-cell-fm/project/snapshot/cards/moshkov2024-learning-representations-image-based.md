---
id: "CARD:moshkov2024-learning-representations-image-based"
title: Learning representations for image-based profiling of perturbations
authors:
- Nikita Moshkov
- Michael Bornholdt
- Santiago Benoit
- Matthew Smith
- Claire McQuin
- Allen Goodman
- Rebecca A. Senft
- Yu Han
year: 2024
venue: Nature Communications
doi: 10.1038/s41467-024-45999-1
url: "https://doi.org/10.1038/s41467-024-45999-1"
code_url: "https://github.com/cytomining/DeepProfiler"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-13T12:13:16+08:00"
updated: "2026-12-13T12:13:16+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: WR-035 P61，网页端正文选读。正文选读图 2、6、表 1、批次校正及代码可用性段，补图 5 依正文
depth_gap: needs_code_check
---

# Learning representations for image-based profiling of perturbations

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
以单细胞预测处理身份选模型，验证可能高估跨孔价值

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
训练弱监督 CNN，孔级特征据阴性对照作正则白化，再匹配处理

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
预任务和下游指标不同，未证实每种生物信息均保留

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
训练弱监督 CNN，孔级特征据阴性对照作正则白化，再匹配处理

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/cytomining/DeepProfiler
BBBC037、022、036。留细胞或留板，每种处理留两个重复孔，处理类别不隔离
图 2B–D 预任务 F1 明显分离，校正后匹配近似。图 6B 平均 mAP 相对约增 50%，原文概数

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
BBBC037、022、036。留细胞或留板，每种处理留两个重复孔，处理类别不隔离

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P61，网页端正文选读。正文选读图 2、6、表 1、批次校正及代码可用性段，补图 5 依正文]
