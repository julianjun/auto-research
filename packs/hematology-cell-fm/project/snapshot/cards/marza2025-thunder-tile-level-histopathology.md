---
id: "CARD:marza2025-thunder-tile-level-histopathology"
title: "THUNDER: Tile-level Histopathology image UNDERstanding benchmark"
authors:
- Pierre Marza
- Leo Fillioux
- Sofiène Boutaj
- Kunal Mahatha
- Christian Desrosiers
- Pablo Piantanida
- José Dolz
- Stergios Christodoulidis
year: 2025
venue: NeurIPS Datasets and Benchmarks Track
doi: 10.52202/085713-5181
arxiv_id: "2507.07860"
url: "https://proceedings.neurips.cc/paper_files/paper/2025/hash/e3a2bd22ef74970b2fff74a16f806237-Abstract-Datasets_and_Benchmarks_Track.html"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-13T18:21:50+08:00"
updated: "2026-12-13T18:21:50+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "WR-036 #010，报告第 20 页。本地核对正文选段，图 5、6，补充表 S6"
depth_gap: null
---

# THUNDER: Tile-level Histopathology image UNDERstanding benchmark

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
病理，评价。含 UNI2-h 的 23 个模型

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
THUNDER 以图块为单位对照多种病理编码器和读出头，分别报告判别能力、校准误差与不变性。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
校准依赖下游头，图块上的结论不直接推广到整张切片。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
THUNDER 以图块为单位对照多种病理编码器和读出头，分别报告判别能力、校准误差与不变性。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
none
16 个病理数据集，23 个编码器。
不同模型的判别力、特征一致性和校准排名存在差异，改变读出头也会影响校准。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
16 个病理数据集，23 个编码器。 不同模型的判别力、特征一致性和校准排名存在差异，改变读出头也会影响校准。

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #010，报告第 20 页。本地核对正文选段，图 5、6，补充表 S6]
