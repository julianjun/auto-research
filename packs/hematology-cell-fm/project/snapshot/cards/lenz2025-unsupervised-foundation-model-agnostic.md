---
id: "CARD:lenz2025-unsupervised-foundation-model-agnostic"
title: Unsupervised Foundation Model-Agnostic Slide-Level Representation Learning
authors: [Tim Lenz, Peter Neidlinger, Marta Ligero, Georg Wölflein, Marko Van Treeck, Jakob N. Kather]
year: 2025
venue: CVPR
doi: 10.1109/cvpr52734.2025.02869
arxiv_id: "2411.13623"
url: "https://openaccess.thecvf.com/content/CVPR2025/html/Lenz_Unsupervised_Foundation_Model-Agnostic_Slide-Level_Representation_Learning_CVPR_2025_paper.html"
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
evidence_loc: "WR-036 #009，报告第 20 页。本地核对正文选段，§4.5–4.6"
depth_gap: null
---

# Unsupervised Foundation Model-Agnostic Slide-Level Representation Learning

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
病理中的尺度问题。相关工作与比较对象包括 UNI、Virchow 系等冻结图块编码器与切片模型。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
以同张切片的不同倍率和编码器构造特征视图。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
比较位于整片聚合层，多编码器推理增加计算。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
以同张切片的不同倍率和编码器构造特征视图。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
冻结图块编码器，测试不同倍率及未见编码器。
图块模型可能已对常规像素增强不敏感。改用同片不同编码器和倍率构造特征视图。多编码器推理时，三种倍率预训练相对单一 0.5 MPP 平均 AUC 提高约 1.73 点，还测试未见编码器。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
冻结图块编码器，测试不同倍率及未见编码器。

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #009，报告第 20 页。本地核对正文选段，§4.5–4.6]
