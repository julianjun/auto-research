---
id: "CARD:wu2026-cinuseg-class-incremental-nuclei"
title: "CiNuSeg: Class Incremental Nuclei Segmentation via Anchor-driven Consistency Learning with Dual Region Regularization"
authors: [Xuexin Wu, Zhenhui Ding, Huisi Wu, Jing Qin]
year: 2026
venue: AAAI
doi: 10.1609/aaai.v40i13.38055
url: "https://ojs.aaai.org/index.php/AAAI/article/view/38055"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-15T21:28:54+08:00"
updated: "2026-12-15T21:28:54+08:00"
author: codex_coder
card_scope: algo_full
read_depth: abstract-only
evidence_loc: "AAAI 2026 · 常规主轨（Main Track） · AAAI Proceedings书目与摘要。中文摘记来自 CellPapers2026.html #006 · 细胞与细胞核分割 · 增量分割 · CiNuSeg，未经全文核对。"
depth_gap: needs_fulltext
---

# CiNuSeg: Class Incremental Nuclei Segmentation via Anchor-driven Consistency Learning with Dual Region Regularization

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
【导读摘录】新旧核类型外观接近，只保存一个类别原型容易丢失之前学过的细粒度差异。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
【导读摘录】在样本内部构建多层类别锚点，保留结构与纹理，再对不同区域施加约束以减轻新旧类别混淆。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
（待填写）

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
【导读摘录】在样本内部构建多层类别锚点，保留结构与纹理，再对不同区域施加约束以减轻新旧类别混淆。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
（待填写）

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
（待填写）

## 笔记


[来源: 手动投喂 · 阅读深度: abstract-only · 依据: AAAI 2026 · 常规主轨（Main Track） · AAAI Proceedings书目与摘要。中文摘记来自 CellPapers2026.html #006 · 细胞与细胞核分割 · 增量分割 · CiNuSeg，未经全文核对。]
