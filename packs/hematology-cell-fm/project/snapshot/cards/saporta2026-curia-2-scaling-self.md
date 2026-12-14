---
id: "CARD:saporta2026-curia-2-scaling-self"
title: "Curia-2: Scaling Self-Supervised Learning for Radiology Foundation Models"
authors:
- Antoine Saporta
- Baptiste Callard
- Corentin Dancette
- Julien Khlaut
- Charles Corbière
- Leo Butsanets
- Amaury Prat
- Pierre Manceron
year: 2026
venue: MICCAI
doi: 10.1007/978-3-032-38062-3_14
url: "https://papers.miccai.org/miccai-2026/0234-Paper6594.html"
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
evidence_loc: "WR-036 #005，报告第 7、19 页。本地核对正文选段，图 1、2，表 2"
depth_gap: null
---

# Curia-2: Scaling Self-Supervised Learning for Radiology Foundation Models

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
放射影像中的裁剪问题。相关工作与比较对象包括 Curia 与放射影像上的 DINOv2 配方。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
分步改变背景裁剪、KoLeo 与 SigReg，比较损失及不同分辨率的稳定性。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
34.6 点是 256 配置失稳后的恢复，同为 512 的 Curia-B 和 Curia-2-B 是 84.8 和 85.1。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
分步改变背景裁剪、KoLeo 与 SigReg，比较损失及不同分辨率的稳定性。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
放射影像，ViT-B 的 256 和 512 分辨率结果分列。
ViT-B 以 256 分辨率重训失稳。限制背景后多任务均分 46.9→81.5，去掉 KoLeo 为 83.1，再加入 SigReg 仍为 83.1。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
放射影像，ViT-B 的 256 和 512 分辨率结果分列。

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #005，报告第 7、19 页。本地核对正文选段，图 1、2，表 2]
