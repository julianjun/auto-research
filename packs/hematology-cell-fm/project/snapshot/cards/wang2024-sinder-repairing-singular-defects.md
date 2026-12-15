---
id: "CARD:wang2024-sinder-repairing-singular-defects"
title: "SINDER: Repairing the Singular Defects of DINOv2"
authors: [Haoqi Wang, Tong Zhang, Mathieu Salzmann]
year: 2024
venue: ECCV
doi: 10.1007/978-3-031-72667-5_2
url: "https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/1055_ECCV_2024_paper.php"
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
evidence_loc: "WR-036 #061，报告第 31 页。书目与摘要，摘要、奇异方向分析与下游验证。WR-043 本地核对。ECCV 正文选读，算法 1、§5、表 2–4。"
depth_gap: needs_fulltext
---

# SINDER: Repairing the Singular Defects of DINOv2

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
通用视觉中的局部性问题。相关工作与比较对象包括 已有 DINOv2 权重。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
通过受约束的微调削弱异常特征方向，评估冻结修复后骨干的分类、分割与深度估计。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
需要微调，作者报告 V100 约 6 小时。不能外推到小骨干和血细胞。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
通过受约束的微调削弱异常特征方向，评估冻结修复后骨干的分类、分割与深度估计。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
DINOv2 表征及下游任务。
表 2，DINOv2-giant 上 CAUSE 无监督分割，VOC2012 不加和加 CRF 时 mIoU 分别提高 7.1 和 6.3 点。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #061，报告第 31 页。书目与摘要，摘要、奇异方向分析与下游验证。WR-043 本地核对。ECCV 正文选读，算法 1、§5、表 2–4。]
