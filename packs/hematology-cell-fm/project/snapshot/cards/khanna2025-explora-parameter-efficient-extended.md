---
id: "CARD:khanna2025-explora-parameter-efficient-extended"
title: "ExPLoRA: Parameter-Efficient Extended Pre-Training to Adapt Vision Transformers under Domain Shifts"
authors: [Samar Khanna, Medhanie Irgau, David B. Lobell, Stefano Ermon]
year: 2025
venue: ICML
url: "https://proceedings.mlr.press/v267/khanna25a.html"
tags: []
abstraction_tags: []
verified: verified
source: web WR-036
projects: [.]
status: draft
created: "2026-12-13T18:33:03+08:00"
updated: "2026-12-13T18:33:03+08:00"
author: codex_coder
card_scope: algo_full
read_depth: abstract-only
evidence_loc: "WR-036 #070，报告第 32 页。书目与摘要，PMLR 267 摘要与 PEFT 消融"
depth_gap: needs_fulltext
---

# ExPLoRA: Parameter-Efficient Extended Pre-Training to Adapt Vision Transformers under Domain Shifts

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
遥感中的效率问题。相关工作与比较对象包括 自然图像 DINOv2、MAE、LoRA。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
在目标域无标注预训练中使用低秩适配并解冻少量层。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
可训练参数量不等于总计算开销。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
在目标域无标注预训练中使用低秩适配并解冻少量层。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
卫星影像线性探测和微调。
把低秩适配提前到目标域无标签继续预训练，释放一至两个 Transformer 块，比较后续线性与微调性能。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-036 · 阅读深度: abstract-only · 依据: WR-036 #070，报告第 32 页。书目与摘要，PMLR 267 摘要与 PEFT 消融]
