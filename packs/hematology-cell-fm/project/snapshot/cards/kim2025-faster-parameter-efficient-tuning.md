---
id: "CARD:kim2025-faster-parameter-efficient-tuning"
title: Faster Parameter-Efficient Tuning with Token Redundancy Reduction
authors: [Kwonyoung Kim, Jungin Park, Jin Kim, Hyeongjun Kwon, Kwanghoon Sohn]
year: 2025
venue: 2025 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)
doi: 10.1109/cvpr52734.2025.02810
arxiv_id: "2503.20282"
url: "https://openaccess.thecvf.com/content/CVPR2025/papers/Kim_Faster_Parameter-Efficient_Tuning_with_Token_Redundancy_Reduction_CVPR_2025_paper.pdf"
tags: []
abstraction_tags: []
verified: verified
source: web WR-035
projects: [.]
status: draft
created: "2026-12-13T12:12:41+08:00"
updated: "2026-12-13T12:12:41+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: WR-035 P46，网页端记录。选读 §4–5 表1–4 及补表6
depth_gap: null
---

# Faster Parameter-Efficient Tuning with Token Redundancy Reduction

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
多任务适配，少参数仍有推理瓶颈

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
冻结主干参数，训练适配器和键修正，第六层合并 token

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
训练和推理批次 64、256，未复核旧任务保留或总 GPU 时

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
冻结主干参数，训练适配器和键修正，第六层合并 token

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
unknown
监督 ImageNet-21K ViT-B/16，VTAB-1K 各千例训练加验证，测试三组均值，上游重叠未知
表1、2 单 A6000 LoRA 转合并版 75.7→75.6%，8.4→7.1 GB，2.62→2.10 ms/图，无差值区间

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P46，网页端记录。选读 §4–5 表1–4 及补表6]
