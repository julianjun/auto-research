---
id: "CARD:kim2026-laguadia-language-guided-adaptive"
title: "LaGuadia: Language-Guided Adaptive Distillation from Pathology Foundation Models"
authors: [Gangsu Kim, Won-Ki Jeong]
year: 2026
venue: MICCAI
doi: 10.1007/978-3-032-38062-3_30
url: "https://papers.miccai.org/miccai-2026/0542-Paper6364.html"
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
read_depth: full-text
evidence_loc: "WR-036 #013，报告第 21 页。本地核对正文选段，表 4"
depth_gap: null
---

# LaGuadia: Language-Guided Adaptive Distillation from Pathology Foundation Models

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
病理中的蒸馏问题。相关工作与比较对象包括 UNI、GigaPath 等多教师。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
根据临床关键词调整多教师蒸馏权重。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
单队列消融，引入了文本信息。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
根据临床关键词调整多教师蒸馏权重。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
THCA 的描述与生存分析。
THCA 上均匀蒸馏使描述 METEOR 从 0.2699 到 0.2739，生存任务表列分数却从 0.5425 降到 0.5180。用临床关键词调整教师权重后为 0.5843。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
THCA 的描述与生存分析。

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #013，报告第 21 页。本地核对正文选段，表 4]
