---
id: "CARD:chen2026-bridging-objective-gap-unified"
title: "Bridging the Objective Gap: A Unified Pre-Training Framework for Few-Shot Medical Image Segmentation"
authors: [Shoupeng Chen, Yiming Miao, Limei Peng, Pin-Han Ho]
year: 2026
venue: IJCAI
doi: 10.24963/ijcai.2026/112
url: "https://www.ijcai.org/proceedings/2026/112"
tags: []
abstraction_tags: []
verified: verified
source: web WR-036
projects: [.]
status: draft
created: "2026-12-13T18:33:02+08:00"
updated: "2026-12-13T18:33:02+08:00"
author: codex_coder
card_scope: algo_full
read_depth: abstract-only
evidence_loc: "WR-036 #053，报告第 29 页。书目与摘要，会议摘要，Drift-Gap"
depth_gap: needs_fulltext
---

# Bridging the Objective Gap: A Unified Pre-Training Framework for Few-Shot Medical Image Segmentation

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
医学分割中的读出问题。相关工作与比较对象包括 少样本分割中的全局对齐或重建。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
区分稠密匹配失配和适配引起的表征漂移。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
证据针对原型匹配流程。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
区分稠密匹配失配和适配引起的表征漂移。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
少样本医学分割。
原型匹配依赖局部边界。将预训练后的稠密匹配失配与适配后的表征漂移分开量化，再对齐训练与使用目标。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
少样本医学分割。

## 笔记


[来源: WR-036 · 阅读深度: abstract-only · 依据: WR-036 #053，报告第 29 页。书目与摘要，会议摘要，Drift-Gap]
