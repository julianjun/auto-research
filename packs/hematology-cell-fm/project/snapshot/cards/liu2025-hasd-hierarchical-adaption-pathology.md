---
id: "CARD:liu2025-hasd-hierarchical-adaption-pathology"
title: "HASD: Hierarchical Adaption for Pathology Slide-Level Domain-Shift"
authors:
- Jingsong Liu
- Han Li
- Chen Yang
- Michael Deutges
- Ario Sadafi
- Xin You
- Katharina Breininger
- Nassir Navab
year: 2025
venue: MICCAI
doi: 10.1007/978-3-032-04978-0_32
url: "https://papers.miccai.org/miccai-2025/0402-Paper1963.html"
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
evidence_loc: "WR-036 #007，报告第 6、20 页。本地核对正文选段，表 1、2，图 2"
depth_gap: null
---

# HASD: Hierarchical Adaption for Pathology Slide-Level Domain-Shift

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
病理中的域偏移问题。相关工作与比较对象包括 UNI 图块特征、ABMIL。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
从图块、切片到标签分布进行分层适配。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
使用了目标域特征，属于域适应。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
从图块、切片到标签分布进行分层适配。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
HER2 分级，域内外比较。
同一图块编码器移到另一中心，图块、整张切片及标签分布都可能变。HER2 分级中 ABMIL 的域内外 AUROC 为 85.8／75.8，Reinhard 归一化为 85.3／75.3，HASD 为 86.1／79.9。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
HER2 分级，域内外比较。

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #007，报告第 6、20 页。本地核对正文选段，表 1、2，图 2]
