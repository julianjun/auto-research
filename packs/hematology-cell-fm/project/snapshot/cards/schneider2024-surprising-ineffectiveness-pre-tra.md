---
id: "CARD:schneider2024-surprising-ineffectiveness-pre-tra"
title: The Surprising Ineffectiveness of Pre-Trained Visual Representations for Model-Based Reinforcement Learning
authors: [Moritz Schneider, Robert Krug, Narunas Vaskevicius, Luigi Palmieri, Joschka Boedecker]
year: 2024
venue: Advances in Neural Information Processing Systems 37
doi: 10.52202/079017-1036
arxiv_id: "2411.10175"
url: "https://proceedings.neurips.cc/paper_files/paper/2024/hash/39b1126cdba0a37986fa14f568471ae8-Abstract-Conference.html"
tags: []
abstraction_tags: []
verified: verified
source: web WR-035
projects: [.]
status: draft
created: "2026-12-13T12:12:41+08:00"
updated: "2026-12-13T12:12:41+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: WR-035 P60，网页端记录。选读图 1–4、实验协议与附录 A.1，NeurIPS 正式 PDF
depth_gap: null
---

# The Surprising Ineffectiveness of Pre-Trained Visual Representations for Model-Based Reinforcement Learning

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
可在模拟器交互时冻结视觉底座能否节省样本

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
DreamerV3、TD-MPC2 接冻结编码器，对照从头学卷积表征

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
无实机闭环，同步训练与冻结的容量和信息不同

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
DreamerV3、TD-MPC2 接冻结编码器，对照从头学卷积表征

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
unknown
DMC、ManiSkill2 与 Miniworld，ManiSkill2 对象与位置配置 80/20，DMC 三百万步
图 3 DMC 从头训练的样本效率高于被测冻结特征，DreamerV3 每组合六种子附标准差带，未从图估读值

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P60，网页端记录。选读图 1–4、实验协议与附录 A.1，NeurIPS 正式 PDF]
