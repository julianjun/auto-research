---
id: "CARD:yu2026-pointcsp-cross-sample-semantic"
title: "PointCSP: Cross-Sample Semantic Propagation and Stability Preservation in Self-Supervised Point Cloud Learning"
authors: [Xinxing Yu, Ajian Liu, Sunyuan Qiang, Hui Ma, Liying Yang, Yuzhong Wang, Zhi Rao, Yanyan Liang]
year: 2026
venue: CVPR
arxiv_id: "2605.01759"
url: "https://openaccess.thecvf.com/content/CVPR2026/html/Yu_PointCSP_Cross-Sample_Semantic_Propagation_and_Stability_Preservation_in_Self-Supervised_Point_CVPR_2026_paper.html"
tags: []
abstraction_tags: []
verified: verified
source: web WR-036
projects: [.]
status: draft
created: "2026-12-13T18:33:01+08:00"
updated: "2026-12-13T18:33:01+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "WR-036 #030，报告第 24 页。网页端正文选读，图 1，点云分割比较"
depth_gap: needs_fulltext
---

# PointCSP: Cross-Sample Semantic Propagation and Stability Preservation in Self-Supervised Point Cloud Learning

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
三维点云中的一致性问题。相关工作与比较对象包括 Sonata 等点云模型。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
跨样本传播语义并约束更新稳定性。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
同一场景的视图一致性不能保证跨场景对应。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
跨样本传播语义并约束更新稳定性。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
跨场景点云表示与分割。
同一场景的不同视图一致，不保证不同场景里的同类区域一致。借助跨样本语义传播并约束更新稳定性。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #030，报告第 24 页。网页端正文选读，图 1，点云分割比较]
