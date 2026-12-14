---
id: "CARD:song2025-dino-reg-efficient-multimodal"
title: "DINO-Reg: Efficient Multimodal Image Registration With Distilled Features"
authors: [Xinrui Song, Xuanang Xu, Jiajin Zhang, Diego Machado Reyes, Pingkun Yan]
year: 2025
venue: IEEE TMI
doi: 10.1109/tmi.2025.3567247
url: "https://doi.org/10.1109/tmi.2025.3567247"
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
read_depth: full-text
evidence_loc: "WR-036 #043，报告第 27 页。本地核对正文选段，图 1(b) 与可变形配准前的特征蒸馏小节"
depth_gap: null
---

# DINO-Reg: Efficient Multimodal Image Registration With Distilled Features

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
配准中的效率问题。相关工作与比较对象包括 二维 DINOv2 特征逐片用于三维配准。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
先提取二维表征、逐对做 PCA，再蒸馏到三维学生。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
时间只针对特征提取，蒸馏另需训练。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
先提取二维表征、逐对做 PCA，再蒸馏到三维学生。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
多模态三维配准。
为稠密配准上采样提特征、按配对做 PCA，形成时间与显存瓶颈。将特征蒸馏给三维学生网络，作者报告特征提取时间节省约 99%。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
多模态三维配准。

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #043，报告第 27 页。本地核对正文选段，图 1(b) 与可变形配准前的特征蒸馏小节]
