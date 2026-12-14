---
id: "CARD:zhou2026-understanding-pre-training-data"
title: Understanding pre-training data effects in retinal foundation models using two large fundus cohorts
authors:
- Yukun Zhou
- Zheyuan Wang
- Yilan Wu
- Ariel Yuhan Ong
- Siegfried K. Wagner
- Eden Ruffell
- Mark A. Chia
- Zhouyu Guan
year: 2026
venue: Nature Communications
doi: 10.1038/s41467-026-70077-z
url: "https://doi.org/10.1038/s41467-026-70077-z"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-13T18:21:54+08:00"
updated: "2026-12-13T18:21:54+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "WR-036 #020，报告第 22 页。本地核对正文选段，图 3–4、补充数据 6、讨论"
depth_gap: null
---

# Understanding pre-training data effects in retinal foundation models using two large fundus cohorts

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
眼底，域偏移。医院与社区眼底数据，MAE 与 DINOv2

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
在医院与社区眼底队列分开预训练 MAE 和 DINOv2，按任务、年龄及协议报告表现。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
来源、设备、人群结构与疾病谱同时不同，年龄亚组差值只对应指定评估。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
在医院与社区眼底队列分开预训练 MAE 和 DINOv2，按任务、年龄及协议报告表现。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
none
Moorfields Eye Hospital 和 SDPP 两个来源，眼病与全身疾病任务。
糖网检测线性探针中，FM-SDPP 相对 FM-MEH 的平均 AUROC 在年轻组高 0.073，在高龄组低 0.047。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
Moorfields Eye Hospital 和 SDPP 两个来源，眼病与全身疾病任务。 糖网检测线性探针中，FM-SDPP 相对 FM-MEH 的平均 AUROC 在年轻组高 0.073，在高龄组低 0.047。

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #020，报告第 22 页。本地核对正文选段，图 3–4、补充数据 6、讨论]
