---
id: "CARD:archit2025-segment-anything-microscopy"
title: Segment Anything for Microscopy
authors:
- Anwai Archit
- Luca Freckmann
- Sushmita Nair
- Nabeel Khalid
- Paul Hilt
- Vikas Rajashekar
- Marei Freitag
- Carolin Teuber
year: 2025
venue: Nature Methods
doi: 10.1038/s41592-024-02580-4
url: "https://doi.org/10.1038/s41592-024-02580-4"
code_url: "https://github.com/computational-cell-analytics/micro-sam"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-13T12:13:24+08:00"
updated: "2026-12-13T12:13:24+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: WR-035 P65，网页端正文选读，图 2、3、6，User studies。勘误 10.1038/s41592-025-02745-9 涉及作者与单位
depth_gap: needs_code_check
---

# Segment Anything for Microscopy

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
分割与跟踪标注能否同时提速并保持质量

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
训练交互分割与自动实例分割，另有用户数据微调及人工修订

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
小样本，自动初始化与手工纠错量有别

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
训练交互分割与自动实例分割，另有用户数据微调及人工修订

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/computational-cell-analytics/micro-sam
LIVECell 官方测试，亮场类器官独立测试，荧光序列每三帧取一，任务间非同一对象
图 6a 五人，微调后两工具时间和质量近似。6c 单人追踪相对 TrackMate 更慢、质量较高

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
LIVECell 官方测试，亮场类器官独立测试，荧光序列每三帧取一，任务间非同一对象

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P65，网页端正文选读，图 2、3、6，User studies。勘误 10.1038/s41592-025-02745-9 涉及作者与单位]
