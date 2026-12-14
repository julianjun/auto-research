---
id: "CARD:chao2025-foundation-versus-domain-specific"
title: Foundation versus domain-specific models for left ventricular segmentation on cardiac ultrasound
authors:
- Chieh-Ju Chao
- Yunqi Richard Gu
- Wasan Kumar
- Tiange Xiang
- Lalith Appari
- Justin Wu
- Juan M. Farina
- Rachael Wraith
year: 2025
venue: npj Digital Medicine
doi: 10.1038/s41746-025-01730-y
url: "https://doi.org/10.1038/s41746-025-01730-y"
code_url: "https://github.com/chiehjuchao/SAM-Echo"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-13T12:14:05+08:00"
updated: "2026-12-13T12:14:05+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text+code
evidence_loc: WR-035 P81，网页端正文选读，表 1、4，图 3，人机实验与微调段。仓库 README 对 get_bboxes_from_mask 的说明
depth_gap: needs_fulltext
---

# Foundation versus domain-specific models for left ventricular segmentation on cardiac ultrasound

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
心超左室两期分割，专家与学生能否省时

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
框从掩码生成，统一 1024² 和 70 轮比初始化。真人工作流用 SAM 112 版自行给框修订

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
没有盲法等效性证据，无患者终点，真人实验未比较两种初始化

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
none

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/chiehjuchao/SAM-Echo
EchoNet-Dynamic 7,460 例适配，Mayo 99 人，CAMUS 被 MedSAM 用过。另取内测 100 图三人复标
表 4 对齐后 SAM/MedSAM 内测 .935±.031/.936±.030，图 3 辅助平均省时 50%，质量未检出差异
网页报告记录的查读位置，未本地复跑。选读表 1、4，图 3，人机实验与微调段。仓库 README 对 get_bboxes_from_mask 的说明

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
EchoNet-Dynamic 7,460 例适配，Mayo 99 人，CAMUS 被 MedSAM 用过。另取内测 100 图三人复标

## 笔记


[来源: WR-035 · 阅读深度: full-text+code · 依据: WR-035 P81，网页端正文选读，表 1、4，图 3，人机实验与微调段。仓库 README 对 get_bboxes_from_mask 的说明]
