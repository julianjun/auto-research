---
id: "CARD:scholz2025-mm-dinov2-adapting-foundation"
title: "MM-DINOv2: Adapting Foundation Models for Multi-Modal Medical Image Analysis"
authors:
- Daniel Scholz
- Ayhan Can Erdur
- Viktoria Ehm
- Anke Meyer-Baese
- Jan C. Peeken
- Daniel Rueckert
- Benedikt Wiestler
year: 2025
venue: MICCAI
doi: 10.1007/978-3-032-04984-1_31
url: "https://papers.miccai.org/miccai-2025/0573-Paper1896.html"
tags: []
abstraction_tags: []
verified: verified
source: web WR-036
projects: [.]
status: draft
created: "2026-12-13T18:32:36+08:00"
updated: "2026-12-13T18:32:36+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "WR-036 #037，报告第 26 页。本地核对正文选段，表 2、3"
depth_gap: null
---

# MM-DINOv2: Adapting Foundation Models for Multi-Modal Medical Image Analysis

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
脑 MRI中的缺失模态问题。相关工作与比较对象包括 DINOv2 直接拼接多序列。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
比较整序列遮挡训练前后的缺模态鲁棒性。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
完整模态和缺模态结果分列，随机缺失不等于真实医院的缺失机制。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
比较整序列遮挡训练前后的缺模态鲁棒性。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
半监督胶质瘤分类，测试时随机缺一个序列。
随机缺一个序列时，有无整序列遮挡训练的外测 MCC 为 0.46 与 0.41。整体指标改善，个别亚型的 F1 可能下降。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
半监督胶质瘤分类，测试时随机缺一个序列。

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #037，报告第 26 页。本地核对正文选段，表 2、3]
