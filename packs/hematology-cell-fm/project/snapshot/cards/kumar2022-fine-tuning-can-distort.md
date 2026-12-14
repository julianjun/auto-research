---
id: "CARD:kumar2022-fine-tuning-can-distort"
title: Fine-Tuning can Distort Pretrained Features and Underperform Out-of-Distribution
authors: [Ananya Kumar, Aditi Raghunathan, Robbie Jones, Tengyu Ma, Percy Liang]
year: 2022
venue: ICLR
arxiv_id: "2202.10054"
url: "https://iclr.cc/virtual/2022/poster/5945"
code_url: "https://github.com/AnanyaKumar/transfer_learning"
tags: []
abstraction_tags: []
verified: verified
source: web WR-035
projects: [.]
status: draft
created: "2026-12-13T12:14:37+08:00"
updated: "2026-12-13T12:14:37+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: WR-035 P37，网页端记录。选读 §3–4、附 B.2、表 4，另核官方 README 的 Living-17 启动与汇总示例
depth_gap: needs_code_check
---

# Fine-Tuning can Distort Pretrained Features and Underperform Out-of-Distribution

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
本地验证选出的分类器在新子类出错

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
冻骨干训头后全量解冻，与直接全调和只训头比

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
ImageNet 每配置一次，学习率网格、增强与解冻时长有别，ICLR 海报页受限，以正式 OpenReview 论文页眉及原表核对

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
冻骨干训头后全量解冻，与直接全调和只训头比

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/AnanyaKumar/transfer_learning
Living-17 同源 ImageNet 无标注预训练，子类隔离，另含九种偏移，按原域验证集选参
表 1–2 Living-17 原域 FT 97.1±0.2、LP 96.5±0.2，偏移域 77.8±0.7、82.2±0.2%，三次，90% CI

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P37，网页端记录。选读 §3–4、附 B.2、表 4，另核官方 README 的 Living-17 启动与汇总示例]
