---
id: "CARD:chi2026-doloris-dual-conditional-diffusion"
title: "Doloris: Dual Conditional Diffusion Implicit Bridges with Sparsity Masking Strategy for Unpaired Single-Cell Perturbation Estimation"
authors: [Changxi Chi, Jun Xia, Yufei Huang, Zhuoli Ouyang, Cheng Tan, Yunfan Liu, Jingbo Zhou, Chang Yu]
year: 2026
venue: ICLR
url: "https://proceedings.iclr.cc/paper_files/paper/2026/hash/568b6cc71889ea0b2aa74152ef9c28db-Abstract-Conference.html"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-15T21:29:11+08:00"
updated: "2026-12-15T21:29:11+08:00"
author: codex_coder
card_scope: algo_full
read_depth: abstract-only
evidence_loc: "ICLR 2026 · 常规主轨（Main） · ICLR Proceedings书目与摘要。中文摘记来自 CellPapers2026.html #133 · 虚拟细胞与响应预测 · 稀疏无配对响应 · Doloris，未经全文核对。"
depth_gap: needs_fulltext
---

# Doloris: Dual Conditional Diffusion Implicit Bridges with Sparsity Masking Strategy for Unpaired Single-Cell Perturbation Estimation

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
【导读摘录】未配对的高维表达里零值占比大，模型容易把容量浪费在预测零上。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
【导读摘录】分别学习对照和响应的扩散过程，借共享高斯空间对齐，再单独预测零值掩码。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
（待填写）

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
【导读摘录】分别学习对照和响应的扩散过程，借共享高斯空间对齐，再单独预测零值掩码。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
（待填写）

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
（待填写）

## 笔记


[来源: 手动投喂 · 阅读深度: abstract-only · 依据: ICLR 2026 · 常规主轨（Main） · ICLR Proceedings书目与摘要。中文摘记来自 CellPapers2026.html #133 · 虚拟细胞与响应预测 · 稀疏无配对响应 · Doloris，未经全文核对。]
