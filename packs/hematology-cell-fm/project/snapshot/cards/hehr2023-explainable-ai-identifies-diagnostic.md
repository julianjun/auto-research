---
id: "CARD:hehr2023-explainable-ai-identifies-diagnostic"
title: Explainable AI identifies diagnostic cells of genetic AML subtypes
authors:
- Matthias Hehr
- Ario Sadafi
- Christian Matek
- Peter Lienemann
- Christian Pohlkamp
- Torsten Haferlach
- Karsten Spiekermann
- Carsten Marr
year: 2023
venue: PLOS Digital Health
doi: 10.1371/journal.pdig.0000187
url: "https://doi.org/10.1371/journal.pdig.0000187"
code_url: "https://github.com/marrlab/SCEMILA"
tags: []
abstraction_tags: []
verified: verified
source: web WR-001
projects: [.]
status: draft
created: "2026-12-12T01:55:17+08:00"
updated: "2026-12-12T01:55:17+08:00"
author: human
card_scope: algo_idea
read_depth: full-text
evidence_loc: full-text｜主文通读，重点核对 Results、Fig. 1–3、Data cleaning、Training、Follow-up annotations 及官方仓库 §2.1。补充材料未逐项通读。
depth_gap: null
---

# Explainable AI identifies diagnostic cells of genetic AML subtypes

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
只知道病人的白血病遗传分型，能否找出涂片里真正提示分型的少数细胞？

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
【推断】经质控且可疑细胞较多的涂片上学到的分型线索，对临床难例仍有用。

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
用另训的 ResNet34 将每个细胞编码，再按疾病类别分别计算注意力并汇总为病人预测。专家复核每型各一例正确分类患者的细胞。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
单中心患者级五折，排除原始粒、早幼粒和中幼粒细胞合计不足 20% 的 AML 样本。专家复核只含四例优质且已判对的病例。【核查】官方仓库称 TCIA 去掉了原始预提取特征，公开原图可用，替换编码器属于改版。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
用类别特定的细胞注意力聚合患者级证据。

## 笔记


[来源: WR-001 · 阅读深度: full-text · 依据: full-text｜主文通读，重点核对 Results、Fig. 1–3、Data cleaning、Training、Follow-up annotations 及官方仓库 §2.1。补充材料未逐项通读。]
