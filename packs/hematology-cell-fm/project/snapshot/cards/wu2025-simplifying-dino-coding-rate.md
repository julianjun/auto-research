---
id: "CARD:wu2025-simplifying-dino-coding-rate"
title: Simplifying DINO via Coding Rate Regularization
authors: [Ziyang Wu, Jingyuan Zhang, Druv Pai, Xudong Wang, Chandan Singh, Jianwei Yang, Jianfeng Gao, Yi Ma]
year: 2025
venue: ICML
arxiv_id: "2502.10385"
url: "https://proceedings.mlr.press/v267/wu25ar.html"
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
evidence_loc: "WR-036 #069，报告第 32 页。书目与摘要，PMLR 267 摘要。WR-043 本地核对。ICML 正文选读，表 1–3、图 4、附录 F。"
depth_gap: needs_fulltext
---

# Simplifying DINO via Coding Rate Regularization

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
通用视觉中的训练稳定性问题。相关工作与比较对象包括 DINO、DINOv2。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
以表征对齐和编码率正则重新设计训练目标，分别和 DINO、DINOv2 对照。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
图 4 的 COCO 训练稳定性比较也用 DINO 与 SimDINO。目标整体替换不单独检验 KoLeo。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
以表征对齐和编码率正则重新设计训练目标，分别和 DINO、DINOv2 对照。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
DINO 与 DINOv2，多种架构及超参数。
表 3，ViT-B/16 的 ADE20K 冻结线性 mIoU 从 32.5 到 36.9。表 2 的 COCO 检测 AP 从 1.8 到 2.5，为 DINO 和 SimDINO。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #069，报告第 32 页。书目与摘要，PMLR 267 摘要。WR-043 本地核对。ICML 正文选读，表 1–3、图 4、附录 F。]
