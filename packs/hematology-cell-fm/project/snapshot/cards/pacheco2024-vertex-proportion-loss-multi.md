---
id: "CARD:pacheco2024-vertex-proportion-loss-multi"
title: Vertex Proportion Loss for Multi-class Cell Detection from Label Proportions
authors: [Carolina Pacheco, Florence Yellin, René Vidal, Benjamin Haeffele]
year: 2024
venue: MICCAI
doi: 10.1007/978-3-031-72390-2_35
url: "https://link.springer.com/chapter/10.1007/978-3-031-72390-2_35"
code_url: "https://github.com/carolina-pacheco/LLP_multiclass_cell_detection"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-15T22:20:27+08:00"
updated: "2026-12-15T22:20:27+08:00"
author: codex_coder
card_scope: algo_full
read_depth: abstract-only
evidence_loc: MICCAI 2024 主会 · Springer 主会论文集书目与摘要。中文摘记来自 BloodCells_2022-2026.html A3 · Vertex Proportion Loss · 检测，数据与表格位置待核对全文。
depth_gap: needs_fulltext
---

# Vertex Proportion Loss for Multi-class Cell Detection from Label Proportions

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
【导读摘录】Vertex Proportion Loss · 弱监督 · 类别比例。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
【导读摘录】用重建学习稀疏细胞位置，再以最优传输由比例推断类别。真实集含 33 位供者，区分粒细胞、淋巴细胞和单核细胞。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
（待填写）

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
【导读摘录】用重建学习稀疏细胞位置，再以最优传输由比例推断类别。真实集含 33 位供者，区分粒细胞、淋巴细胞和单核细胞。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/carolina-pacheco/LLP_multiclass_cell_detection
【导读列举，未核对划分】真实和合成无透镜 WBC 全息图
仓库链接见导读，尚未查证实现。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
【导读列举，未核对划分】真实和合成无透镜 WBC 全息图

## 笔记


[来源: 手动投喂 · 阅读深度: abstract-only · 依据: MICCAI 2024 主会 · Springer 主会论文集书目与摘要。中文摘记来自 BloodCells_2022-2026.html A3 · Vertex Proportion Loss · 检测，数据与表格位置待核对全文。]
