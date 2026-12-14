---
id: "CARD:fecso2025-retfiner-vision-language-refinement"
title: "RetFiner: A Vision-Language Refinement Scheme for Retinal Foundation Models"
authors: [Ronald Fecso, José Morano, Ursula Schmidt-Erfurth, Hrvoje Bogunović]
year: 2025
venue: MICCAI
doi: 10.1007/978-3-032-04971-1_51
url: "https://papers.miccai.org/miccai-2025/0775-Paper0660.html"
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
evidence_loc: "WR-036 #019，报告第 22 页。书目与摘要，主会摘要，七项分类任务"
depth_gap: needs_fulltext
---

# RetFiner: A Vision-Language Refinement Scheme for Retinal Foundation Models

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
眼底中的语义问题。相关工作与比较对象包括 RETFound、UrFound、VisionFM。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
以文本为辅助监督细化已有模型。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
额外文本是训练信息，结果针对线性探测。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
以文本为辅助监督细化已有模型。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
三种眼底编码器，七个分类任务。
用文本辅助细化三个已有 OCT 模型。七个分类任务线性探测平均各提高 5.7、3.9、2.1 个百分点。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
三种眼底编码器，七个分类任务。

## 笔记


[来源: WR-036 · 阅读深度: abstract-only · 依据: WR-036 #019，报告第 22 页。书目与摘要，主会摘要，七项分类任务]
