---
id: "CARD:scheuplein2025-dino-adapted-x-ray"
title: "DINO Adapted to X-Ray (DAX): Foundation Models for Intraoperative X-Ray Imaging"
authors: [Joshua Scheuplein, Maximilian Rohleder, Andreas Maier, Bjoern Kreher]
year: 2025
venue: MICCAI
doi: 10.1007/978-3-032-05127-1_14
url: "https://papers.miccai.org/miccai-2025/0241-Paper0521.html"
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
read_depth: full-text
evidence_loc: "WR-036 #092，报告第 37 页。本地核对正文选段，图 1，训练配置与下游任务"
depth_gap: null
---

# DINO Adapted to X-Ray (DAX): Foundation Models for Intraoperative X-Ray Imaging

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
放射影像中的基线问题。相关工作与比较对象包括 术中 X 线的 DINO。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
针对术中成像条件从头训练 DINO。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
不能直接外推到胸片或其他采集系统。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
针对术中成像条件从头训练 DINO。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
术中 X 线体位与金属植入物等任务。
针对视野和影像物理条件不同的术中影像，从头训练 DINO，检查体位、金属植入物等多任务迁移。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
术中 X 线体位与金属植入物等任务。

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #092，报告第 37 页。本地核对正文选段，图 1，训练配置与下游任务]
