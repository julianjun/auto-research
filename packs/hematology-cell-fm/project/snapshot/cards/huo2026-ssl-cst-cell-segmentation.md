---
id: "CARD:huo2026-ssl-cst-cell-segmentation"
title: "SSL-CST: Cell Segmentation for Single-Cell Spatial Transcriptome Based on Self-Supervised Learning"
authors: [Weiliang Huo, Shilin Zhang, Suixue Wang, Qingchen Zhang]
year: 2026
venue: AAAI
doi: 10.1609/aaai.v40i21.38804
url: "https://ojs.aaai.org/index.php/AAAI/article/view/38804"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-15T21:28:55+08:00"
updated: "2026-12-15T21:28:55+08:00"
author: codex_coder
card_scope: algo_full
read_depth: abstract-only
evidence_loc: "AAAI 2026 · 常规主轨（Main Track） · AAAI Proceedings书目与摘要。中文摘记来自 CellPapers2026.html #011 · 细胞与细胞核分割 · 空间组学分割 · SSL-CST，未经全文核对。"
depth_gap: needs_fulltext
---

# SSL-CST: Cell Segmentation for Single-Cell Spatial Transcriptome Based on Self-Supervised Learning

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
【导读摘录】空间转录本能否分配到正确细胞，取决于初始轮廓，噪声会放大边界误差。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
【导读摘录】先用预训练模型提取轮廓，去噪后以自监督网络校正边界，再据此汇总单细胞表达。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
（待填写）

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
【导读摘录】先用预训练模型提取轮廓，去噪后以自监督网络校正边界，再据此汇总单细胞表达。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
（待填写）

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
（待填写）

## 笔记


[来源: 手动投喂 · 阅读深度: abstract-only · 依据: AAAI 2026 · 常规主轨（Main Track） · AAAI Proceedings书目与摘要。中文摘记来自 CellPapers2026.html #011 · 细胞与细胞核分割 · 空间组学分割 · SSL-CST，未经全文核对。]
