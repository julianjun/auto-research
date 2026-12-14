---
id: "CARD:wei2026-rein-efficient-generalization-adaptation"
title: "Rein++: Efficient Generalization and Adaptation for Semantic Segmentation With Vision Foundation Models"
authors: [Zhixiang Wei, Xiaoxiao Ma, Ruishen Yan, Tao Tu, Huaian Chen, Jinjin Zheng, Yi Jin, Enhong Chen]
year: 2026
venue: IEEE Transactions on Pattern Analysis and Machine Intelligence
doi: 10.1109/tpami.2026.3681631
arxiv_id: "2508.01667"
url: "https://arxiv.org/abs/2508.01667"
code_url: "https://github.com/w1oves/Rein"
tags: []
abstraction_tags: []
verified: verified
source: web WR-028
projects: [.]
status: draft
created: "2026-12-12T20:29:50+08:00"
updated: "2026-12-12T20:29:50+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: 公开稿§V、§VI-A3/A10–11/B，表II–IV及VIII–XI。PubMed 41950134核期刊，仓库2026-10-30公告
depth_gap: needs_code_check
---

# Rein++: Efficient Generalization and Adaptation for Semantic Segmentation With Vision Foundation Models

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
先用源域标签训练Rein-G。Rein-A用无标签目标训练，分开计。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
冻结FM，训练参数高效模块和分割头。适应期用教师伪标签、掩膜训练、跨域混合、SAM2掩膜语义迁移。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
数字取2025-08-03公开稿，期刊正文差异未知。表II和III个别数值不同，训练代码及权重发布不全。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
冻结FM，训练参数高效模块和分割头。适应期用教师伪标签、掩膜训练、跨域混合、SAM2掩膜语义迁移。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/w1oves/Rein
GTAV到Cityscapes验证，另有多源及Cityscapes到真实恶劣天气。GTAV单源和多源不同，Cityscapes测试分辨率较S3改变。上游暴露未知。
表II与IX GTAV到Cityscapes，DINOv2-L 70.7至76.9，Radio-G 71.9至78.2，后者各自使用无标签目标。表XI同一适应方案SAM1 75.5，SAM2 76.9。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-028 · 阅读深度: full-text · 依据: 公开稿§V、§VI-A3/A10–11/B，表II–IV及VIII–XI。PubMed 41950134核期刊，仓库2026-10-30公告]
