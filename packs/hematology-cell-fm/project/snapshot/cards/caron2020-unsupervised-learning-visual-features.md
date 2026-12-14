---
id: "CARD:caron2020-unsupervised-learning-visual-features"
title: Unsupervised Learning of Visual Features by Contrasting Cluster Assignments
authors: [Mathilde Caron, Ishan Misra, Julien Mairal, Priya Goyal, Piotr Bojanowski, Armand Joulin]
year: 2020
venue: NeurIPS
arxiv_id: "2006.09882"
url: "https://proceedings.neurips.cc/paper/2020/hash/70feb62b69f16e0238f741fab228fec2-Abstract.html"
code_url: "https://github.com/facebookresearch/swav"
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
read_depth: full-text+code
evidence_loc: WR-035 P11，网页端记录。选读§3–5、图3、表3、附C表8–9，main_swav.py 的 train 和 distributed_sinkhorn
depth_gap: null
---

# Unsupervised Learning of Visual Features by Contrasting Cluster Assignments

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
不能反复遍历的图像流需要在线分配

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
批内平衡分配，跨裁剪预测，联合更新骨干和原型

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
在线优势依数据遍历约束，近似分数不能证明等效

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
批内平衡分配，跨裁剪预测，联合更新骨干和原型

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/facebookresearch/swav
ImageNet 无标注训练，冻结线性验证，另测非策划大数据，跨源重叠未知
§5 800轮八裁剪 DeepCluster-v2 75.2%、SwAV 75.3%，表3小批200轮72.7%，无区间
WR-035 网页端报告所引代码或说明文件，未在本地复跑。选读§3–5、图3、表3、附C表8–9，main_swav.py 的 train 和 distributed_sinkhorn

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text+code · 依据: WR-035 P11，网页端记录。选读§3–5、图3、表3、附C表8–9，main_swav.py 的 train 和 distributed_sinkhorn]
