---
id: "CARD:tian2025-endomamba-efficient-foundation-model"
title: "EndoMamba: An Efficient Foundation Model for Endoscopic Videos via Hierarchical Pre-training"
authors: [Qingyao Tian, Huai Liao, Xinyan Huang, Bingyu Yang, Dongdong Lei, Sebastien Ourselin, Hongbin Liu]
year: 2025
venue: MICCAI
doi: 10.1007/978-3-032-05114-1_22
url: "https://papers.miccai.org/miccai-2025/0293-Paper2130.html"
tags: []
abstraction_tags: []
verified: verified
source: web WR-036
projects: [.]
status: draft
created: "2026-12-13T18:32:35+08:00"
updated: "2026-12-13T18:32:35+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "WR-036 #033，报告第 14、25 页。本地核对正文选段，图 3，表 5"
depth_gap: null
---

# EndoMamba: An Efficient Foundation Model for Endoscopic Videos via Hierarchical Pre-training

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
内镜中的效率问题。相关工作与比较对象包括 EndoFM、VideoMAE v2。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
采用分层时序预训练和状态空间架构。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
速度依赖硬件及输入，架构与数据同时变化。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
采用分层时序预训练和状态空间架构。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
内镜视频，长度 32 的吞吐量对照。
视频记忆越长，推理瓶颈越明显。表 5 在长度 32 时 EndoFM 9.2 FPS，EndoMamba 46.7 FPS。另比较共享 MIX7 和扩展 MIX12。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
内镜视频，长度 32 的吞吐量对照。

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #033，报告第 14、25 页。本地核对正文选段，图 3，表 5]
