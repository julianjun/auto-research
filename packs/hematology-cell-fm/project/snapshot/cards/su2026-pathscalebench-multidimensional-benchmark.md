---
id: "CARD:su2026-pathscalebench-multidimensional-benchmark"
title: "PathScaleBench: A Multidimensional Benchmark of Cross-Scale Representation Behavior and Magnification-Shift Robustness in Pathology Foundation Models"
authors: [Fei Su]
year: 2026
venue: Journal of Imaging Informatics in Medicine
doi: 10.1007/s10278-026-02354-8
url: "https://doi.org/10.1007/s10278-026-02354-8"
code_url: "https://github.com/Great-sophie/PathScaleBench"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-13T12:13:40+08:00"
updated: "2026-12-13T12:13:40+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text+code
evidence_loc: WR-035 P69，网页端正文选读，图 8、Mixed-Magnification、Limitations。README 的 Important terminology 和 manifests/sampling 路径
depth_gap: needs_fulltext
---

# PathScaleBench: A Multidimensional Benchmark of Cross-Scale Representation Behavior and Magnification-Shift Robustness in Pathology Foundation Models

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
全局特征相似是否足以选择换倍率仍可用的分类器

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
冻结后均值池化，训练折标准化线性探针，再换测试倍率和配对检索

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
倍率改变视野，器官与癌种共变，模型训练并未对齐。2026-10-07 上线

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
none

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/Great-sophie/PathScaleBench
71 张 TCGA 原生 40× 切片，8 癌种，三倍率同中心，按患者五折重复十次
图 8 及相邻小节，错倍率平衡准确率差距 Virchow .4321、Virchow2 .1812。配对检索与概率稳健性相关 .159，95% CI .059–.264
网页报告记录的查读位置，未本地复跑。选读图 8、Mixed-Magnification、Limitations。README 的 Important terminology 和 manifests/sampling 路径

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
71 张 TCGA 原生 40× 切片，8 癌种，三倍率同中心，按患者五折重复十次

## 笔记


[来源: WR-035 · 阅读深度: full-text+code · 依据: WR-035 P69，网页端正文选读，图 8、Mixed-Magnification、Limitations。README 的 Important terminology 和 manifests/sampling 路径]
