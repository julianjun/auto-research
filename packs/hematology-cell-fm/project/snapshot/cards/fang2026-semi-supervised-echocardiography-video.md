---
id: "CARD:fang2026-semi-supervised-echocardiography-video"
title: Semi-supervised Echocardiography Video Segmentation via Anchor Semantic Awareness and Continuous Pseudo-label Reforging
authors: [Yunpeng Fang, Yimu Sun, Jingxing Guo, Huisi Wu, Jing Qin]
year: 2026
venue: CVPR
url: "https://openaccess.thecvf.com/content/CVPR2026/html/Fang_Semi-supervised_Echocardiography_Video_Segmentation_via_Anchor_Semantic_Awareness_and_Continuous_CVPR_2026_paper.html"
code_url: "https://github.com/YunPeng-Fang/EchoForge"
tags: []
abstraction_tags: []
verified: verified
source: web WR-035
projects: [.]
status: draft
created: "2026-12-13T12:14:38+08:00"
updated: "2026-12-13T12:14:38+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: WR-035 P83，网页端记录。CVF 论文选读 §4.1–4.4、表 1、3、6
depth_gap: needs_code_check
---

# Semi-supervised Echocardiography Video Segmentation via Anchor Semantic Awareness and Continuous Pseudo-label Reforging

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
只标两端能否改善序列中间帧学习

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
从预训练 ResNet50 开始，融合锚帧信息并筛选伪标签，监督与未标帧联合优化

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
作者仓库仅见待发布说明。原 P82 测试范围不同，未见相同分组和提示再复跑的外部核查

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
从预训练 ResNet50 开始，融合锚帧信息并筛选伪标签，监督与未标帧联合优化

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/YunPeng-Fang/EchoForge
CAMUS 和 EchoNet-Dynamic 均 7/1/2，10 帧、端点已知，Semi 仅评两端、Full 测全帧
表 1 CAMUS-Semi 本文 94.89，MemSAM 93.26。表 3 第 III 至 IV 行 93.43→94.89，无跨种子区间

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
CAMUS 和 EchoNet-Dynamic 均 7/1/2，10 帧、端点已知，Semi 仅评两端、Full 测全帧

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P83，网页端记录。CVF 论文选读 §4.1–4.4、表 1、3、6]
