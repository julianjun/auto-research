---
id: "CARD:wang2021-improving-self-supervised-learning"
title: Improving Self-supervised Learning with Automated Unsupervised Outlier Arbitration
authors: [Yu Wang, Jingyang Lin, Jingjing Zou, Yingwei Pan, Ting Yao, Tao Mei]
year: 2021
venue: NeurIPS
arxiv_id: "2112.08132"
url: "https://proceedings.neurips.cc/paper/2021/hash/e8855b3528cb03d1def9803220bd3cb9-Abstract.html"
code_url: "https://github.com/ssl-codelab/uota"
tags: []
abstraction_tags: []
verified: verified
source: web WR-035
projects: [.]
status: draft
created: "2026-12-13T12:14:37+08:00"
updated: "2026-12-13T12:14:37+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: WR-035 P13，网页端记录。选读图1、§4表1–6及第9页训练时间
depth_gap: needs_code_check
---

# Improving Self-supervised Learning with Automated Unsupervised Outlier Arbitration

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
多裁剪可能引入内容偏离视图，是否应等权

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
以多视图中心及协方差计算权重，训练中减弱偏离样本

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
IN100 反复调参，没证实破坏语义的样本比例

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
以多视图中心及协方差计算权重，训练中减弱偏离样本

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/ssl-codelab/uota
IN100 的 RN18、IN1K 的 RN50 均200轮，线性测试，后者4张V100
表1 IN100 SwAV 10次预训练均值±标准差81.1±0.2→82.2±0.2%，表6 IN1K 72.7→73.5%

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P13，网页端记录。选读图1、§4表1–6及第9页训练时间]
