---
id: "CARD:neidlinger2025-benchmarking-foundation-models-as"
title: Benchmarking foundation models as feature extractors for weakly supervised computational pathology
authors:
- Peter Neidlinger
- Omar S. M. El Nahhas
- Hannah Sophie Muti
- Tim Lenz
- Michael Hoffmeister
- Hermann Brenner
- Marko van Treeck
- Rupert Langer
year: 2026
venue: Nature Biomedical Engineering
doi: 10.1038/s41551-025-01516-3
url: "https://doi.org/10.1038/s41551-025-01516-3"
code_url: "https://doi.org/10.5281/zenodo.15749283"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-13T12:13:33+08:00"
updated: "2026-12-13T12:13:33+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: WR-035 P67，网页端正文选读，图 2、Results 对扩展图 3 的报告、Datasets、Image processing、Statistical analysis。2025 年在线，2026 年成卷
depth_gap: needs_code_check
---

# Benchmarking foundation models as feature extractors for weakly supervised computational pathology

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
切块、整片表征是否改善形态、标志物和预后读出

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
STAMP v1.1.1，224 像素约 256 微米。同一聚合器读块，再换 ABMIL

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
2025-10-01 在线，2026-06 成卷。外测泄漏按作者披露，外部私有队列难复核

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
STAMP v1.1.1，224 像素约 256 微米。同一聚合器读块，再换 ABMIL

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://doi.org/10.5281/zenodo.15749283
TCGA 上开发，CPTAC 等外部测试，19 模型、31 任务，五折开发，非五批外部患者
图 2c–d CONCH 五项形态均值 AUROC .77，19 项标志物与 Virchow2 同为 .73。换 ABMIL 平均低 .01

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
TCGA 上开发，CPTAC 等外部测试，19 模型、31 任务，五折开发，非五批外部患者

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P67，网页端正文选读，图 2、Results 对扩展图 3 的报告、Datasets、Image processing、Statistical analysis。2025 年在线，2026 年成卷]
