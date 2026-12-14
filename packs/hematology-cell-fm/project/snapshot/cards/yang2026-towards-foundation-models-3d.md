---
id: "CARD:yang2026-towards-foundation-models-3d"
title: "Towards Foundation Models for 3D Scene Understanding: Instance-Aware Self-Supervised Learning for Point Clouds"
authors: [Bin Yang, Mohamed Abdelsamad, Miao Zhang, Alexandru Paul Condurache]
year: 2026
venue: CVPR
arxiv_id: "2603.25165"
url: "https://openaccess.thecvf.com/content/CVPR2026/html/Yang_Towards_Foundation_Models_for_3D_Scene_Understanding_Instance-Aware_Self-Supervised_Learning_CVPR_2026_paper.html"
tags: []
abstraction_tags: []
verified: verified
source: web WR-036
projects: [.]
status: draft
created: "2026-12-13T18:33:03+08:00"
updated: "2026-12-13T18:33:03+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "WR-036 #029，报告第 24 页。网页端正文选读，图 1，室内及室外分割表"
depth_gap: needs_fulltext
---

# Towards Foundation Models for 3D Scene Understanding: Instance-Aware Self-Supervised Learning for Point Clouds

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
三维点云中的任务粒度问题。相关工作与比较对象包括 Sonata、DOS 等三维 SSL。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
用几何偏移预测强化同类物体的实例区分。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
解码器和聚类也影响实例分割。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
用几何偏移预测强化同类物体的实例区分。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
室内外点云，实例与全景分割。
语义分割表现好，却不一定能把相邻同类物体分开。按线性探测、解码器训练和全调分开测实例与全景分割，引入几何偏移预测。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #029，报告第 24 页。网页端正文选读，图 1，室内及室外分割表]
