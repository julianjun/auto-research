---
id: "CARD:wang2023-foundation-model-endoscopy-video"
title: Foundation Model for Endoscopy Video Analysis via Large-scale Self-supervised Pre-train
authors: [Zhao Wang, Chang Liu, Shaoting Zhang, Qi Dou]
year: 2023
venue: MICCAI
doi: 10.1007/978-3-031-43996-4_10
arxiv_id: "2306.16741"
url: "https://doi.org/10.1007/978-3-031-43996-4_10"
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
read_depth: abstract-only
evidence_loc: "WR-036 #090，报告第 36 页。arXiv 2306.16741 摘要，另核 MICCAI 2023 出版记录。"
depth_gap: needs_fulltext
---

# Foundation Model for Endoscopy Video Analysis via Large-scale Self-supervised Pre-train

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
内镜中的基线问题。相关工作与比较对象包括 视频教师学生自监督。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
同一视频内构造不同空间和帧率的视图。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
属于视频自蒸馏，未确认加载 DINOv2 权重。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
同一视频内构造不同空间和帧率的视图。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
内镜视频自监督。
同一视频内构造不同空间范围和帧率的视图，用于时空表征学习。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
内镜视频自监督。

## 笔记


[来源: WR-036 · 阅读深度: abstract-only · 依据: WR-036 #090，报告第 36 页。arXiv 2306.16741 摘要，另核 MICCAI 2023 出版记录。]
