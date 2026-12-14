---
id: "CARD:assran2023-hidden-uniform-cluster-prior"
title: The Hidden Uniform Cluster Prior in Self-Supervised Learning
authors:
- Mahmoud Assran
- Randall Balestriero
- Quentin Duval
- Florian Bordes
- Ishan Misra
- Piotr Bojanowski
- Pascal Vincent
- Michael Rabbat
year: 2023
venue: ICLR
arxiv_id: "2210.07277"
url: "https://iclr.cc/virtual/2023/poster/11302"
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
evidence_loc: WR-035 P12，网页端记录。选读命题4、§5图3和表3、附D.2、J表5，临近叙述误写表6
depth_gap: null
---

# The Hidden Uniform Cluster Prior in Self-Supervised Learning

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
原型均匀使用可能抑制长尾语义

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
SwAV 的 Sinkhorn 目标换幂律，RN50 各100轮，另在合成数据干预 PMSN

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
两自然数据源差异非仅类别频率，原型不是类别

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
SwAV 的 Sinkhorn 目标换幂律，RN50 各100轮，另在合成数据干预 PMSN

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
unknown
iNat18、IN1K 分别自监督训练，冻结线性评测含 iNat18、CLEVR，未独立复核同源重叠
附表5 iNat18 线性均匀→幂律，iNat18 预训33.8→35.3%，IN预训44.4→42.6%，各仅见一跑

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P12，网页端记录。选读命题4、§5图3和表3、附D.2、J表5，临近叙述误写表6]
