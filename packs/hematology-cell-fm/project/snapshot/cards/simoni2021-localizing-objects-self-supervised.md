---
id: "CARD:simoni2021-localizing-objects-self-supervised"
title: Localizing Objects with Self-Supervised Transformers and no Labels
authors:
- Oriane Siméoni
- Gilles Puy
- Huy V. Vo
- Simon Roburin
- Spyros Gidaris
- Andrei Bursuc
- Patrick Pérez
- Renaud Marlet
year: 2021
venue: BMVC
arxiv_id: "2109.14279"
url: "https://www.bmva-archive.org.uk/bmvc/2021/assets/papers/1339.pdf"
code_url: "https://github.com/valeoai/LOST"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-13T12:14:07+08:00"
updated: "2026-12-13T12:14:07+08:00"
author: codex_coder
card_scope: algo_idea
read_depth: full-text
evidence_loc: WR-035 P20，网页端正文选读。正文选读 §3–4 表1–2，另读作者长版表6
depth_gap: null
---

# Localizing Objects with Self-Supervised Transformers and no Labels

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
无标签图像找一个物体框，种子位置决定扩展区域

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
从 ViT 的 key 正相似图取低度节点，扩展连通域

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
评估每图单物体，不等于多目标检测泛化

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
从 ViT 的 key 正相似图取低度节点，扩展连通域

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P20，网页端正文选读。正文选读 §3–4 表1–2，另读作者长版表6]
