---
id: "CARD:fini2023-semi-supervised-learning-made"
title: Semi-supervised learning made simple with self-supervised clustering
authors:
- Enrico Fini
- Pietro Astolfi
- Karteek Alahari
- Xavier Alameda-Pineda
- Julien Mairal
- Moin Nabi
- Elisa Ricci
year: 2023
venue: CVPR
doi: 10.1109/cvpr52729.2023.00311
arxiv_id: "2306.07483"
url: "https://openaccess.thecvf.com/content/CVPR2023/html/Fini_Semi-Supervised_Learning_Made_Simple_With_Self-Supervised_Clustering_CVPR_2023_paper.html"
code_url: "https://github.com/pietroastolfi/suave-daino"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: complete
created: "2026-12-16T01:16:44+08:00"
updated: "2026-12-16T01:16:44+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text+code
evidence_loc: "CVPR 2023 论文页与作者仓库确认 Daino。正文选读 arXiv:2306.07483v1 第 3.2–3.3、5.2 节、表 2 和附录 A.1。核对 daino/main_daino.py 与 daino/scripts/train_10perc.sh。"
depth_gap: needs_fulltext
---

# Semi-supervised learning made simple with self-supervised clustering

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
Daino 在部分图像有类别标签时，怎样将真实类别与 DINO 自蒸馏目标一起用于训练？

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
当部分样本有标签时，聚类原型是否能直接对应已知类别，让两类样本共用一个输出空间？

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
Daino 对有标签样本使用真实类别，对无标签样本使用动量教师生成的软分布。学生在同一组类别原型上预测两种目标，按权重合并交叉熵。论文中使用 SwAV 的分支叫 Suave。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
两行更新编码器的方式与训练预算不同。表 2 不能单独量化共享原型的贡献。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
共享类别原型，按有无标签切换训练目标。对照时要区分继续训练编码器与冻结后只训练分类器。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/pietroastolfi/suave-daino
ImageNet-1k，ViT-S/16。Daino 从训练 800 轮的 DINO 权重开始，再训练 60 轮。表 2 分列 10% 和 1% 标签。
作者表 2 报告，在 10% 和 1% 标签下，Daino 的 Top-1 准确率分别为 76.6% 和 67.1%，冻结 DINO 后线性评估为 72.2% 和 64.5%。
作者 README 将 Daino 对应到 DINO。训练脚本设置 1,000 个输出与 10% 标签，main_daino.py 按权重合并有标签和无标签损失。仅查代码，未运行。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
这项比较使用图像类别标签。表 2 没有评估检测框、分割掩膜或漏标混用的情况。

## 笔记


[来源: 手动投喂 · 阅读深度: full-text+code · 依据: CVPR 2023 论文页与作者仓库确认 Daino。正文选读 arXiv:2306.07483v1 第 3.2–3.3、5.2 节、表 2 和附录 A.1。核对 daino/main_daino.py 与 daino/scripts/train_10perc.sh。]
