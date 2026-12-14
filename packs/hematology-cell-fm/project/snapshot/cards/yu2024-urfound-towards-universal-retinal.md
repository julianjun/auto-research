---
id: "CARD:yu2024-urfound-towards-universal-retinal"
title: "UrFound: Towards Universal Retinal Foundation Models via Knowledge-Guided Masked Modeling"
authors: [Kai Yu, Yang Zhou, Yang Bai, Zhi Da Soh, Xinxing Xu, Rick Siow Mong Goh, Ching-Yu Cheng, Yong Liu]
year: 2024
venue: MICCAI
doi: 10.1007/978-3-031-72390-2_70
url: "https://papers.miccai.org/miccai-2024/825-Paper1942.html"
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
evidence_loc: "WR-036 #022，报告第 23 页。书目与摘要，主会摘要与作者回复"
depth_gap: needs_fulltext
---

# UrFound: Towards Universal Retinal Foundation Models via Knowledge-Guided Masked Modeling

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
眼底中的语义问题。相关工作与比较对象包括 RETFound 等眼底预训练模型。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
用专家知识引导跨模态掩码预训练。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
数据和知识监督共同变化。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
用专家知识引导跨模态掩码预训练。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
眼底照片与 OCT。
用眼底照片、OCT 和专家知识引导掩码学习，检查图像重建之外的语义监督对迁移是否有用。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
眼底照片与 OCT。

## 笔记


[来源: WR-036 · 阅读深度: abstract-only · 依据: WR-036 #022，报告第 23 页。书目与摘要，主会摘要与作者回复]
