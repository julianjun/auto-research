---
id: "CARD:kang2023-benchmarking-self-supervised-learning"
title: Benchmarking Self-Supervised Learning on Diverse Pathology Datasets
authors: [Mingu Kang, Heon Song, Seonwook Park, Donggeun Yoo, Sérgio Pereira]
year: 2023
venue: CVPR
arxiv_id: "2212.04690"
url: "https://openaccess.thecvf.com/content/CVPR2023/html/Kang_Benchmarking_Self-Supervised_Learning_on_Diverse_Pathology_Datasets_CVPR_2023_paper.html"
code_url: "https://github.com/lunit-io/benchmark-ssl-pathology"
tags: []
abstraction_tags: []
verified: verified
source: web WR-043
projects: [.]
status: draft
created: "2026-12-15T16:51:10+08:00"
updated: "2026-12-15T16:51:10+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: WR-043 本地核对。CVPR 正文选读，§3–5、训练配置与分类和实例分割对照。
depth_gap: needs_code_check
---

# Benchmarking Self-Supervised Learning on Diverse Pathology Datasets

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
在组织病理上，改变自监督方法和改变训练来源的作用能否区分？

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
用组织病理切片预训练多种骨干，比较线性读出、微调、少标签条件和实例分割。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
骨干和训练配置有别，等效轮次不保证计算量相同。病理结果仅用来界定类比。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
用组织病理切片预训练多种骨干，比较线性读出、微调、少标签条件和实例分割。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/lunit-io/benchmark-ssl-pathology
TCGA 切片与多个下游病理任务。训练轮次按 ImageNet 等效口径表达。
作者按 200 个 ImageNet 等效轮次比较多种自监督方法，线性读出和微调的优胜者不一致。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
TCGA 切片与多个下游病理任务。训练轮次按 ImageNet 等效口径表达。

## 笔记


[来源: WR-043 · 阅读深度: full-text · 依据: WR-043 本地核对。CVPR 正文选读，§3–5、训练配置与分类和实例分割对照。]
