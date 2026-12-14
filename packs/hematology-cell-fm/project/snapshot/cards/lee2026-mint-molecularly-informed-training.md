---
id: "CARD:lee2026-mint-molecularly-informed-training"
title: "MINT: Molecularly Informed Training with Spatial Transcriptomics Supervision for Pathology Foundation Models"
authors: [Minsoo Lee, Jonghyun Kim, Juseung Yun, Sunwoo Yu, Jongseong Jang]
year: 2026
venue: MICCAI
doi: 10.1007/978-3-032-38059-3_38
url: "https://papers.miccai.org/miccai-2026/0658-Paper5167.html"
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
evidence_loc: "WR-036 #002，报告第 5、19 页。本地核对正文选段，表 1–3，重点看表 3"
depth_gap: null
---

# MINT: Molecularly Informed Training with Spatial Transcriptomics Supervision for Pathology Foundation Models

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
病理中的遗忘问题。相关工作与比较对象包括 H-optimus-0、UNI2-h。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
比较直接监督 CLS、蒸馏及单独分子 token 的等维融合。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
表 3 的七任务均值与表 2 的九任务均值口径不同，使用配对转录组。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
比较直接监督 CLS、蒸馏及单独分子 token 的等维融合。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
HEST 与 EVA-CLS 的七项分类和整片任务。
对 H-optimus-0 直接监督 CLS 预测基因且不加特征蒸馏，HEST 相关从 0.415 到 0.424，EVA-CLS 从 0.830 降至 0.811。分开 token 后等维相加为 0.431 和 0.837。UNI2-h 也有同向现象。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
HEST 与 EVA-CLS 的七项分类和整片任务。

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #002，报告第 5、19 页。本地核对正文选段，表 1–3，重点看表 3]
