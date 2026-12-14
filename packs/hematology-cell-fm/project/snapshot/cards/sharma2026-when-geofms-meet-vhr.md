---
id: "CARD:sharma2026-when-geofms-meet-vhr"
title: "When GeoFMs Meet VHR: Benchmarking Foundation Models on Very High Resolution Earth Observation Imagery"
authors: [Kshitij Raj Sharma, Pierre Adorni, Minh-Tan Pham, Dirk Tiede, Sébastien Lefèvre]
year: 2026
venue: arXiv
arxiv_id: "2611.08003"
url: "https://arxiv.org/abs/2611.08003"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-13T12:13:08+08:00"
updated: "2026-12-13T12:13:08+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: WR-035 P58，网页端正文选读， §VI–VIII，表 VII–X。仅核预印本，正式版本待核
depth_gap: needs_fulltext
---

# When GeoFMs Meet VHR: Benchmarking Foundation Models on Very High Resolution Earth Observation Imagery

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
高分辨率识别、检测及稠密预测，比较标注预算

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
先冻结 Transformer 1000 步再解冻，DINO 与掩码目标，四项开发集选约 2000 步

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
无等步自然图续训，ImageNet 指标参与选参，新稿缺独立复跑

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
先冻结 Transformer 1000 步再解冻，DINO 与掩码目标，四项开发集选约 2000 步

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
unknown
十库，10% 和全量标注，七源 1018163 个非重叠 RGB 块，按来源地域排查但残留风险
表 IX 续训前后 NZ Cattle mAP@50 59.1±2.0 到 67.0±2.8，表 X 固定解码三次续训综合 64.8±0.2

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P58，网页端正文选读， §VI–VIII，表 VII–X。仅核预印本，正式版本待核]
