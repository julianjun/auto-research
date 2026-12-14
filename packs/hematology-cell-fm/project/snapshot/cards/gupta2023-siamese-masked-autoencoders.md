---
id: "CARD:gupta2023-siamese-masked-autoencoders"
title: Siamese Masked Autoencoders
authors: [Agrim Gupta, Jiajun Wu, Jia Deng, Li Fei-Fei]
year: 2023
venue: NeurIPS
doi: 10.52202/075280-1771
arxiv_id: "2305.14344"
url: "https://proceedings.neurips.cc/paper_files/paper/2023/hash/7ffb9f1b57628932518505b532301603-Abstract-Conference.html"
tags: []
abstraction_tags: []
verified: verified
source: web WR-035
projects: [.]
status: draft
created: "2026-12-13T12:14:36+08:00"
updated: "2026-12-13T12:14:36+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: WR-035 P03，网页端记录。选读§4.1–4.3、表1–3、图6
depth_gap: null
---

# Siamese Masked Autoencoders

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
有首帧标签的视频传播要保留跨帧对应

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
同编码器分帧处理，交叉注意重建被遮未来帧，冻结近邻传播

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
遮挡方式变更也改变可见量，未确认初始化权重

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
同编码器分帧处理，交叉注意重建被遮未来帧，冻结近邻传播

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
unknown
Kinetics-400 帧对预训，间隔4–48帧，DAVIS 2017、JHMDB、VIP，下游视频重叠未排除
表2 400有效轮，对称和非对称90%为51.4、58.4 J&F，表1主实验2000轮62.0，无区间

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P03，网页端记录。选读§4.1–4.3、表1–3、图6]
