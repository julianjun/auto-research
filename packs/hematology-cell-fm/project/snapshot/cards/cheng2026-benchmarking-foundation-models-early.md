---
id: "CARD:cheng2026-benchmarking-foundation-models-early"
title: "Benchmarking Foundation Models for Early Multi-retinopathy Detection at National Scale: Performance, Generalization, and Bias"
authors: [Wenquan Cheng, Jia Guo, Jinyuan Wang, Yihua Sun, Haojie Han, Fang Chen, Hongen Liao, Tien Yin Wong]
year: 2026
venue: MICCAI
doi: 10.1007/978-3-032-38470-6_3
url: "https://papers.miccai.org/miccai-2026/0094-Paper4580.html"
tags: []
abstraction_tags: []
verified: verified
source: web WR-036
projects: [.]
status: draft
created: "2026-12-13T18:32:34+08:00"
updated: "2026-12-13T18:32:34+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "WR-036 #004，报告第 12、19 页。本地核对正文选段，表 1–3，AMD 行"
depth_gap: null
---

# Benchmarking Foundation Models for Early Multi-retinopathy Detection at National Scale: Performance, Generalization, and Bias

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
眼底中的评价问题。相关工作与比较对象包括 RETFound-DINO、RETFound、MedSigLIP。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
同时报告曲线下面积、固定召回率下的特异度和地域迁移。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
固定召回率不等于共用阈值，RETFound-DINO 和 RETFound 也是不同模型。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
同时报告曲线下面积、固定召回率下的特异度和地域迁移。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
多种视网膜疾病，区分全调、线性探测和跨地域测试。
全量微调后，AMD 的 RETFound-DINO 与 MedSigLIP 的 AUROC 为 88.20 和 87.75，召回 95% 时特异度为 54.99 和 58.29。召回 99% 时次序再变。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
多种视网膜疾病，区分全调、线性探测和跨地域测试。

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #004，报告第 12、19 页。本地核对正文选段，表 1–3，AMD 行]
