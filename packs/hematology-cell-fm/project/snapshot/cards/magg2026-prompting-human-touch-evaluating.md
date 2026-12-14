---
id: "CARD:magg2026-prompting-human-touch-evaluating"
title: "Prompting with the human-touch: evaluating model-sensitivity of foundation models for musculoskeletal CT segmentation"
authors:
- Caroline Magg
- Maaike A. ter Wee
- Johannes G. G. Dobbe
- Geert J. Streekstra
- Leendert Blankevoort
- Clara I. Sánchez
- Hoel Kervadec
year: 2026
venue: arXiv
arxiv_id: "2603.10541"
url: "https://arxiv.org/abs/2603.10541"
code_url: "https://github.com/CarolineMagg/segmentation-FM-benchmark/"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-13T12:14:02+08:00"
updated: "2026-12-13T12:14:02+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: WR-035 P80，网页端正文选读。2026-03-11 预印本正文选读 §3.1–4.4、表 4–5，附表 18 只核正文转述。仅核预印本，正式版本待核
depth_gap: needs_code_check
---

# Prompting with the human-touch: evaluating model-sensitivity of foundation models for musculoskeletal CT segmentation

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
骨科 CT 的理想点框能否预测人的单轮交互

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
按参考提示筛 Pareto 模型，再换人点框并测耗时和一致性，无目标训练

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
先按理想提示筛选，观察人群与部位有限，未核正式发表

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
none

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/CarolineMagg/segmentation-FM-benchmark/
Amsterdam UMC 与 TotalSegmentator，49 扫描、404 轴位片、20 位医学生。公开数据预训练暴露不明
二维 MedicoSAM2D 框 90.74±7.7%→86.12±13.6%，SAM2.1 B+ 90.60±8.1%→87.86±12.8%，点框平均 4.22/11.37 秒

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
Amsterdam UMC 与 TotalSegmentator，49 扫描、404 轴位片、20 位医学生。公开数据预训练暴露不明

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P80，网页端正文选读。2026-03-11 预印本正文选读 §3.1–4.4、表 4–5，附表 18 只核正文转述。仅核预印本，正式版本待核]
