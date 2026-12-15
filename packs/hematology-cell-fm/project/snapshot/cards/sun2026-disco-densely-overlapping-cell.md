---
id: "CARD:sun2026-disco-densely-overlapping-cell"
title: "Disco: Densely-overlapping Cell Instance Segmentation via Adjacency-aware Collaborative Coloring"
authors: [Rui Sun, Yiwen Yang, Kaiyu Guo, Chen Jiang, Dongli Xu, Zhaonan Liu, Tan Pan, LIMEI HAN]
year: 2026
venue: ICLR
url: "https://proceedings.iclr.cc/paper_files/paper/2026/hash/2aee1c4159e48407d68fe16ae8e6e49e-Abstract-Conference.html"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-15T21:28:54+08:00"
updated: "2026-12-15T21:28:54+08:00"
author: codex_coder
card_scope: algo_full
read_depth: abstract-only
evidence_loc: "ICLR 2026 · 常规主轨（Main） · ICLR Proceedings书目与摘要。中文摘记来自 CellPapers2026.html #001 · 细胞与细胞核分割 · 密集重叠 · Disco，未经全文核对。"
depth_gap: needs_fulltext
---

# Disco: Densely-overlapping Cell Instance Segmentation via Adjacency-aware Collaborative Coloring

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
【导读摘录】紧挨的三个细胞常形成三角形，只有两种颜色就无法让相邻实例都异色。增加颜色又引入冗余。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
【导读摘录】递归分解邻接图，把难以二着色的冲突区单独标出，再让不同实例在冲突区的特征彼此远离。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
（待填写）

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
【导读摘录】递归分解邻接图，把难以二着色的冲突区单独标出，再让不同实例在冲突区的特征彼此远离。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
（待填写）

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
（待填写）

## 笔记


[来源: 手动投喂 · 阅读深度: abstract-only · 依据: ICLR 2026 · 常规主轨（Main） · ICLR Proceedings书目与摘要。中文摘记来自 CellPapers2026.html #001 · 细胞与细胞核分割 · 密集重叠 · Disco，未经全文核对。]
