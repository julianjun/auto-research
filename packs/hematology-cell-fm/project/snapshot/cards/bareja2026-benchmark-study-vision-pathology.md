---
id: "CARD:bareja2026-benchmark-study-vision-pathology"
title: A benchmark study of vision and pathology foundation models for computational pathology
authors:
- Rohan Bareja
- Francisco Carrillo-Perez
- Yuanning Zheng
- Marija Pizurica
- Tarak Nath Nandi
- Lu Tian
- Jeanne Shen
- Ravi Madduri
year: 2026
venue: Nature Communications
doi: 10.1038/s41467-026-76004-6
url: "https://doi.org/10.1038/s41467-026-76004-6"
code_url: "https://github.com/gevaertlab/benchmarking-path-models"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-13T12:13:39+08:00"
updated: "2026-12-13T12:13:39+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: WR-035 P68，网页端正文选读，表 1–4、图 3、Methods 评估、代码声明
depth_gap: needs_code_check
---

# A benchmark study of vision and pathology foundation models for computational pathology

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
领域预训练在冻结线性迁移时是否普遍更可靠

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
32 模型，20× 256 像素再适配原输入，冻结加线性头 30 轮

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
未显著不证明等效。各队列有目标标签，不是跨院直接测试

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
32 模型，20× 256 像素再适配原输入，冻结加线性头 30 轮

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/gevaertlab/benchmarking-path-models
TCGA、CPTAC 和域外切片按人 70/30，外部八项切块依既有划分。部分权重曾用 TCGA 或 CPTAC
图 3a–c 病理和通用视觉组无显著 AUROC 差，通用 DINO 在域外 MGMT 居首。1,000 次 bootstrap

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
TCGA、CPTAC 和域外切片按人 70/30，外部八项切块依既有划分。部分权重曾用 TCGA 或 CPTAC

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P68，网页端正文选读，表 1–4、图 3、Methods 评估、代码声明]
