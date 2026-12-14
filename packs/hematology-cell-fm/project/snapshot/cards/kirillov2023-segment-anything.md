---
id: "CARD:kirillov2023-segment-anything"
title: Segment Anything
authors:
- Alexander Kirillov
- Eric Mintun
- Nikhila Ravi
- Hanzi Mao
- Chloe Rolland
- Laura Gustafson
- Tete Xiao
- Spencer Whitehead
year: 2023
venue: 2023 IEEE/CVF International Conference on Computer Vision (ICCV)
doi: 10.1109/iccv51070.2023.00371
arxiv_id: "2304.02643"
url: "https://openaccess.thecvf.com/content/ICCV2023/papers/Kirillov_Segment_Anything_ICCV_2023_paper.pdf"
code_url: "https://github.com/facebookresearch/segment-anything"
tags: []
abstraction_tags: []
verified: verified
source: web WR-027
projects: [.]
status: draft
created: "2026-12-12T20:29:50+08:00"
updated: "2026-12-12T20:29:50+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: 正文 §6.1、图7、补充 E.1 与 E.4 表7
depth_gap: needs_code_check
---

# Segment Anything

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
同权重可单点、自动网格或外部检测框提示。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
MAE 预训练 ViT-H，图像、提示和掩膜解码模块。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
不能据此推断血细胞零交互实例 AP。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
MAE 预训练 ViT-H，图像、提示和掩膜解码模块。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/facebookresearch/segment-anything
SA-1B，单点在多个下游数据集，实例另在 COCO/LVIS。
作者 zero-shot 的边界可止于掩膜组件。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-027 · 阅读深度: full-text · 依据: 正文 §6.1、图7、补充 E.1 与 E.4 表7]
