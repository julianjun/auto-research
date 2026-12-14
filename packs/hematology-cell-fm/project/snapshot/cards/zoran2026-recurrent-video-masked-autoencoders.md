---
id: "CARD:zoran2026-recurrent-video-masked-autoencoders"
title: Recurrent Video Masked Autoencoders
authors: [Daniel Zoran, Nikhil Parthasarathy, Yi Yang, Drew A Hudson, Joao Carreira, Andrew Zisserman]
year: 2026
venue: CVPR
arxiv_id: "2512.13684"
url: "https://openaccess.thecvf.com/content/CVPR2026/html/Zoran_Recurrent_Video_Masked_Autoencoders_CVPR_2026_paper.html"
code_url: "https://rvm-paper.github.io/"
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
evidence_loc: WR-035 P04，网页端记录。选读CVPR §4、表2–3、图4，arXiv v1 附表4及读出协议
depth_gap: needs_code_check
---

# Recurrent Video Masked Autoencoders

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
相似性可传掩码，未必可判细粒度动作

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
从头无蒸馏，顺序聚合源帧并重建未来，冻结编码器训练注意力读出

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
Kinetics 版本文字有冲突，按附录取700。没做等帧时间打乱，后续窗口短

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
从头无蒸馏，顺序聚合源帧并重建未来，冻结编码器训练注意力读出

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://rvm-paper.github.io/
含 SSv2 和 Kinetics-700 的五源预训练混合，未核逐视频去重。读出用16帧和目标标签
表3a 500M例，1/2/4源帧 SSv2 41.02/47.23/52.34%，Kinetics 39.28/39.02/39.72%，未给区间

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P04，网页端记录。选读CVPR §4、表2–3、图4，arXiv v1 附表4及读出协议]
