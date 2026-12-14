---
id: "CARD:radford2021-learning-transferable-visual-models"
title: Learning Transferable Visual Models From Natural Language Supervision
authors:
- Alec Radford
- Jong Wook Kim
- Chris Hallacy
- Aditya Ramesh
- Gabriel Goh
- Sandhini Agarwal
- Girish Sastry
- Amanda Askell
year: 2021
venue: ICML
arxiv_id: "2103.00020"
url: "https://proceedings.mlr.press/v139/radford21a/radford21a.pdf"
code_url: "https://github.com/openai/CLIP"
tags: []
abstraction_tags: []
verified: verified
source: web WR-028
projects: [.]
status: draft
created: "2026-12-12T20:29:50+08:00"
updated: "2026-12-12T20:29:50+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "§2–4，数据重叠分析"
depth_gap: needs_code_check
---

# Learning Transferable Visual Models From Natural Language Supervision

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
四亿图文对预训练，文本类别提示或另训线性探针

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
对比学习对齐图文向量

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
语料不可逐张审计，提示选择依赖具体任务

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
对比学习对齐图文向量

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/openai/CLIP
35个评价集做重叠分析，非逐模型逐目标的无泄漏证明
报告重叠比例中位2.2%，平均3.2%，不能套到某一个新目标集

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-028 · 阅读深度: full-text · 依据: §2–4，数据重叠分析]
