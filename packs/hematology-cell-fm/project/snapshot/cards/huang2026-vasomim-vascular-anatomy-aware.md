---
id: "CARD:huang2026-vasomim-vascular-anatomy-aware"
title: "VasoMIM: Vascular Anatomy-Aware Masked Image Modeling for Vessel Segmentation"
authors:
- De-Xing Huang
- Xiao-Hu Zhou
- Mei-Jiang Gui
- Xiao-Liang Xie
- Shi-Qi Liu
- Shuangyi Wang
- Tianyu Xiang
- R. Ma
year: 2026
venue: AAAI
doi: 10.1609/aaai.v40i6.42503
arxiv_id: "2508.10794"
url: "https://ojs.aaai.org/index.php/AAAI/article/view/42503"
tags: []
abstraction_tags: []
verified: verified
source: web WR-036
projects: [.]
status: draft
created: "2026-12-13T18:33:02+08:00"
updated: "2026-12-13T18:33:02+08:00"
author: codex_coder
card_scope: algo_full
read_depth: abstract-only
evidence_loc: "WR-036 #051，报告第 29 页。书目与摘要，摘要、图 1"
depth_gap: needs_fulltext
---

# VasoMIM: Vascular Anatomy-Aware Masked Image Modeling for Vessel Segmentation

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
医学分割中的裁剪问题。相关工作与比较对象包括 血管造影通用掩码重建。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
优先遮盖血管前景并约束重建语义。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
依赖前景选择，不能直接推广到任意结构。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
优先遮盖血管前景并约束重建语义。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
血管分割。
前景稀少使背景主导重建。优先掩盖含血管的块，并约束重建前后的血管语义。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
血管分割。

## 笔记


[来源: WR-036 · 阅读深度: abstract-only · 依据: WR-036 #051，报告第 29 页。书目与摘要，摘要、图 1]
