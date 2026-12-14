---
id: "CARD:abdelmoula2026-advancing-morphological-profiling"
title: Advancing morphological profiling with self-supervised learning through comparative insights into representation learning of cellular perturbations
authors:
- Walid M. Abdelmoula
- Tomé Albuquerque
- Steffen Jaensch
- Pushpak Pati
- Michiel Van Dyck
- Samantha J. Allen
- Litao Zhang
- Tommaso Mansi
year: 2026
venue: Nature Methods
doi: 10.1038/s41592-026-03270-z
url: "https://doi.org/10.1038/s41592-026-03270-z"
code_url: "https://github.com/johnsonandjohnson/DeepCellMorpho"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-13T12:13:22+08:00"
updated: "2026-12-13T12:13:22+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: WR-035 P64，网页端正文选读，图 1–4、表 1、Methods 的 Experimental settings 与 PNSB、NSCB 段。补充消融只据正文
depth_gap: needs_code_check
---

# Advancing morphological profiling with self-supervised learning through comparative insights into representation learning of cellular perturbations

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
跨批找同药和找同靶异药，对选模要求不同

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
基准 ViT-B/16 400 轮，另测跨批正对和增强，冻结后对照白化、按板 MAD、Harmony

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
未控制全部孔位。单源九视野、多源一视野，同轮数不同总采样。2026-10-29 上线

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
基准 ViT-B/16 400 轮，另测跨批正对和增强，冻结后对照白化、按板 MAD、Harmony

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/johnsonandjohnson/DeepCellMorpho
7 个来源 353,607 孔、119,876 种化合物预训练，来源 6 整体留出（246 块板、13 批）。JUMP–Target2 另测同靶。HepG2 跨站点
表 1 留来源 6 两重复 669 种，DINOv2-B/16 mAP 3.03%→13.72%，跨批训练校正后 15.39%，未给种子区间

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
7 个来源 353,607 孔、119,876 种化合物预训练，来源 6 整体留出（246 块板、13 批）。JUMP–Target2 另测同靶。HepG2 跨站点

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P64，网页端正文选读，图 1–4、表 1、Methods 的 Experimental settings 与 PNSB、NSCB 段。补充消融只据正文]
