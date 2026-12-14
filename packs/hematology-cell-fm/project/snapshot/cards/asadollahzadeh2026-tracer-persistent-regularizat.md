---
id: "CARD:asadollahzadeh2026-tracer-persistent-regularizat"
title: "TRACER: Persistent Regularization for Robust Multimodal Finetuning"
authors: [Hesam Asadollahzadeh, Feng Liu, Christopher Leckie, Sarah M. Erfani]
year: 2026
venue: ICML
arxiv_id: "2605.29380"
url: "https://proceedings.mlr.press/v306/asadollahzadeh26a.html"
code_url: "https://github.com/HesamAsad/TRACER"
tags: []
abstraction_tags: []
verified: verified
source: web WR-035
projects: [.]
status: draft
created: "2026-12-13T12:14:37+08:00"
updated: "2026-12-13T12:14:37+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: WR-035 P45，网页端记录。PMLR 题录，公开稿选读 §5.2 表 1–4、附 E.3
depth_gap: needs_code_check
---

# TRACER: Persistent Regularization for Robust Multimodal Finetuning

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
保留 CLIP 在图像分布变化时的分类能力

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
对比目标叠加按学生历史加权的教师蒸馏

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
LP-FT 两表原域分数不同，权重衰减正文和附录不一，终版 PDF 未逐项核，不据此推断机制

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
对比目标叠加按学生历史加权的教师蒸馏

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/HesamAsad/TRACER
ImageNet 训练，四种常见偏移，另表增 ObjectNet，预训练重叠未知
公开版表 2 B/16 四偏移准确率均值 FT 57.08±0.24、LP-FT 59.38±0.18、随机文本 62.70±0.14%，三种子标准差

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P45，网页端记录。PMLR 题录，公开稿选读 §5.2 表 1–4、附 E.3]
