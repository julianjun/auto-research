---
id: "CARD:zarlenga2025-avoiding-leakage-poisoning-concept"
title: "Avoiding Leakage Poisoning: Concept Interventions Under Distribution Shifts"
authors: [Mateo Espinosa Zarlenga, Gabriele Dominici, Pietro Barbiero, Zohreh Shams, Mateja Jamnik]
year: 2025
venue: ICML
arxiv_id: "2504.17921"
url: "https://proceedings.mlr.press/v267/espinosa-zarlenga25a.html"
code_url: "https://github.com/mateoespinosa/cem"
tags: [cross-domain, cross-domain]
abstraction_tags: []
verified: verified
source: web WR-001
projects: [.]
status: complete
created: "2026-12-11T22:34:19+08:00"
updated: "2026-12-11T22:36:55+08:00"
author: codex_coder
evidence: full-text｜正文选读，PMLR 摘要、原稿方法、表1、图4–5及讨论和资源段，未通读证明和全部实验。
bibliography_evidence: ["https://proceedings.mlr.press/v267/espinosa-zarlenga25a.html"]
card_scope: algo_full
read_depth: full-text
evidence_loc: full-text｜正文选读，PMLR 摘要、原稿方法、表1、图4–5及讨论和资源段，未通读证明和全部实验。
depth_gap: needs_code_check
---

# Avoiding Leakage Poisoning: Concept Interventions Under Distribution Shifts

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
解释为什么人工改对属性后，模型在新环境仍可能给错类别。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
【推断】属性预测的不确定程度能反映样本特有信息是否值得保留。

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
把属性表示拆成共用部分和样本残差，用预测熵调节残差。逐步替换为真属性，观察最终分类是否恢复。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
作者指出属性不可读或标注不完备时无法完全恢复。自信但错误的属性可能不触发抑制。文中泄漏指属性之外的信息，区别于病人跨集合。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
在属性预测中区分共享部分与样本残差，并做属性真值替换。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/mateoespinosa/cem
附录 Resources，共享集群 4×NVIDIA Titan Xp，含开发、消融和基线合计约 500 计算小时，非单模型。
CUB、AwA2 及其概念不全版本、CIFAR10、CelebA、TravelingBirds 等。
表1 CUB 域内 MixCEM 任务准确率/平均属性 ROC-AUC（%）=76.54±0.14/88.00±0.44，Vanilla CBM=70.97±0.76/89.80±0.14。外域干预见图4–5。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-001 · 阅读深度: full-text · 依据: full-text｜正文选读，PMLR 摘要、原稿方法、表1、图4–5及讨论和资源段，未通读证明和全部实验。]
