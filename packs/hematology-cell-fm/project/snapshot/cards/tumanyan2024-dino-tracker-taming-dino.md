---
id: "CARD:tumanyan2024-dino-tracker-taming-dino"
title: "DINO-Tracker: Taming DINO for Self-Supervised Point Tracking in a Single Video"
authors: [Narek Tumanyan, Assaf Singer, Shai Bagon, Tali Dekel]
year: 2024
venue: ECCV
doi: 10.1007/978-3-031-73347-5_21
arxiv_id: "2403.14548"
url: "https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/3799_ECCV_2024_paper.php"
tags: []
abstraction_tags: []
verified: verified
source: web WR-036
projects: [.]
status: draft
created: "2026-12-13T18:32:37+08:00"
updated: "2026-12-13T18:32:37+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "WR-036 #075，报告第 33 页。网页端正文选读，补充材料中 DINO 对应与光流"
depth_gap: needs_fulltext
---

# DINO-Tracker: Taming DINO for Self-Supervised Point Tracking in a Single Video

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
视频跟踪中的局部性问题。相关工作与比较对象包括 DINO 对应与光流。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
联合 DINO 对应和光流进行单视频适配。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
有测试时优化成本。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
联合 DINO 对应和光流进行单视频适配。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
单视频点跟踪。
长时语义对应和亚像素短时精度各有所长。在同一视频中用互补信号适配跟踪。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #075，报告第 33 页。网页端正文选读，补充材料中 DINO 对应与光流]
