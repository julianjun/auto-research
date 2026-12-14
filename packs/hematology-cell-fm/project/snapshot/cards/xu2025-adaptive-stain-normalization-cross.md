---
id: "CARD:xu2025-adaptive-stain-normalization-cross"
title: Adaptive Stain Normalization for Cross-Domain Medical Histology
authors: [Tianyue Xu, Yanlin Wu, Abhai K. Tripathi, Matthew M. Ippolito, Benjamin D. Haeffele]
year: 2025
venue: Medical Image Computing and Computer Assisted Intervention – MICCAI 2025
doi: 10.1007/978-3-032-04981-0_3
arxiv_id: "2510.06592"
url: "https://papers.miccai.org/miccai-2025/paper/4658_paper.pdf"
code_url: "https://github.com/xutianyue/BeerLaNet"
tags: []
abstraction_tags: []
verified: verified
source: web WR-027
projects: [.]
status: draft
created: "2026-12-12T20:29:50+08:00"
updated: "2026-12-12T20:29:50+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text+code
evidence_loc: 第 7–8 页表 1；官方仓 README、train.py 的 train_model 与 test.py 的 inference 和 main。
depth_gap: null
---

# Adaptive Stain Normalization for Cross-Domain Medical Histology

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
BCCD 训练，Aslan 的 BCDD 测试。凡需模板则从训练库随机抽取一图。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
BeerLaNet 借 Beer-Lambert 分解和展开优化学习染色表示，接 YOLOv8。检测 50 轮，三个种子。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
所查公开脚本是分类训练推理，未核到 YOLO 选模、三类到两类映射、框匹配、权重与离散度。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
BeerLaNet 借 Beer-Lambert 分解和展开优化学习染色表示，接 YOLOv8。检测 50 轮，三个种子。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/xutianyue/BeerLaNet
论文和代码 README 写 366 张 BCCD，原仓列 364。目标 100 张 256×256，仅红白两类。患者级独立未知。
表 1 Whole Blood Cells 的 mAP50 / mAP50–95 基线 65.20 / 36.70%，BeerLaNet 86.80 / 51.33%，StainGAN 89.60 / 53.97%。不与寄生虫列混用。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
论文和代码 README 写 366 张 BCCD，原仓列 364。目标 100 张 256×256，仅红白两类。患者级独立未知。

## 笔记


[来源: WR-027 · 阅读深度: full-text+code · 依据: 第 7–8 页表 1；官方仓 README、train.py 的 train_model 与 test.py 的 inference 和 main。]
