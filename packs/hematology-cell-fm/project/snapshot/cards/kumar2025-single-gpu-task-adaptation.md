---
id: "CARD:kumar2025-single-gpu-task-adaptation"
title: Single GPU Task Adaptation of Pathology Foundation Models for Whole Slide Image Analysis
authors: [Neeraj Kumar, Chad Vanderbilt]
year: 2025
venue: NeurIPS
doi: 10.52202/085713-0378
url: "https://proceedings.neurips.cc/paper_files/paper/2025/hash/10a3b1c30b8cceb507b9e8ddcc9a1a6a-Abstract-Conference.html"
tags: []
abstraction_tags: []
verified: verified
source: web WR-036
projects: [.]
status: draft
created: "2026-12-13T18:32:34+08:00"
updated: "2026-12-13T18:32:34+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "WR-036 #008，报告第 20 页。本地核对正文选段，表 1、2，附录图 5 的训练稳定性对照"
depth_gap: null
---

# Single GPU Task Adaptation of Pathology Foundation Models for Whole Slide Image Analysis

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
病理中的弱监督问题。相关工作与比较对象包括 UNI、GigaPath、H-Optimus-0 加 MIL。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
分开计算聚合器和图块编码器的梯度。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
聚合方式和采样也影响结果。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
分开计算聚合器和图块编码器的梯度。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
整片弱监督，含院内膀胱癌 FGFR3 五折评估。
整片弱标签让编码器更新依赖图块抽样和聚合权重。把聚合器与骨干的计算图分开。院内膀胱癌 FGFR3 任务中 H-Optimus-0 + ABMIL 冻结、微调、TAPFM 的 AUC 依次为 0.8412、0.8512、0.8837。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
整片弱监督，含院内膀胱癌 FGFR3 五折评估。

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #008，报告第 20 页。本地核对正文选段，表 1、2，附录图 5 的训练稳定性对照]
