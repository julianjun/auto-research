---
id: "CARD:moutakanni2024-you-don-t-need"
title: You Don’t Need Domain-Specific Data Augmentations When Scaling Self-Supervised Learning
authors: [Théo Moutakanni, Maxime Oquab, Marc Szafraniec, Maria Vakalopoulou, Piotr Bojanowski]
year: 2024
venue: NeurIPS
doi: 10.52202/079017-3686
url: "https://proceedings.neurips.cc/paper_files/paper/2024/hash/d2964af7bd4e891297a39dc9085fa754-Abstract-Conference.html"
tags: []
abstraction_tags: []
verified: verified
source: web WR-036
projects: [.]
status: draft
created: "2026-12-13T18:32:36+08:00"
updated: "2026-12-13T18:32:36+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "WR-036 #072，报告第 33 页。书目与摘要，主会摘要。WR-043 本地核对。NeurIPS 正文选读，§1、图 1–3、表 1–4、§5。"
depth_gap: needs_fulltext
---

# You Don’t Need Domain-Specific Data Augmentations When Scaling Self-Supervised Learning

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
通用视觉中的不变性问题。相关工作与比较对象包括 DINOv2 标准增强组。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
区分独立增强、共享增强、仅裁剪缩放和仅裁剪，并核查数据规模与训练时间对结果的影响。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
引言中的至少 10 分援引旧工作。Shared 与删除全部增强不同，不能推出血细胞短训的方向。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
区分独立增强、共享增强、仅裁剪缩放和仅裁剪，并核查数据规模与训练时间对结果的影响。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
大规模视觉自监督。
表 1 的 ViT-L/14 在 ImageNet-22k 用无缩放裁剪加掩码，ImageNet-1k 线性准确率 84.0%，ADE20K mIoU 43.5。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #072，报告第 33 页。书目与摘要，主会摘要。WR-043 本地核对。NeurIPS 正文选读，§1、图 1–3、表 1–4、§5。]
