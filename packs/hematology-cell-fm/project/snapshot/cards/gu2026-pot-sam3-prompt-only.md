---
id: "CARD:gu2026-pot-sam3-prompt-only"
title: "POT-SAM3: Prompt-Only Tuning for One-Shot Electron Microscopy Segmentation"
authors: [Xuncheng Gu, Li Xiao]
year: 2026
venue: MICCAI
doi: 10.1007/978-3-032-38224-5_58
url: "https://link.springer.com/chapter/10.1007/978-3-032-38224-5_58"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-15T21:28:59+08:00"
updated: "2026-12-15T21:28:59+08:00"
author: codex_coder
card_scope: algo_full
read_depth: abstract-only
evidence_loc: "MICCAI 2026 · 常规主轨（Main） · Springer 会议论文集与 Crossref书目与摘要。中文摘记来自 CellPapers2026.html #044 · 三维分割、神经元与亚细胞结构 · 单切片标注 · POT-SAM3，未经全文核对。"
depth_gap: needs_fulltext
---

# POT-SAM3: Prompt-Only Tuning for One-Shot Electron Microscopy Segmentation

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
【导读摘录】切片连续却需要不断手动提示，通用概念提示在电镜下又不稳定。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
【导读摘录】冻结 SAM3，只在一张已标注切片学习少量目标提示向量，再沿序列传播。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
（待填写）

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
【导读摘录】冻结 SAM3，只在一张已标注切片学习少量目标提示向量，再沿序列传播。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
（待填写）

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
（待填写）

## 笔记


[来源: 手动投喂 · 阅读深度: abstract-only · 依据: MICCAI 2026 · 常规主轨（Main） · Springer 会议论文集与 Crossref书目与摘要。中文摘记来自 CellPapers2026.html #044 · 三维分割、神经元与亚细胞结构 · 单切片标注 · POT-SAM3，未经全文核对。]
