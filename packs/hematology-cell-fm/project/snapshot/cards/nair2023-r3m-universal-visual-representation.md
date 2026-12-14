---
id: "CARD:nair2023-r3m-universal-visual-representation"
title: "R3M: A Universal Visual Representation for Robot Manipulation"
authors: [Suraj Nair, Aravind Rajeswaran, Vikash Kumar, Chelsea Finn, Abhinav Gupta]
year: 2023
venue: CoRL
arxiv_id: "2203.12601"
url: "https://proceedings.mlr.press/v205/nair23a.html"
code_url: "https://github.com/facebookresearch/r3m"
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
read_depth: full-text
evidence_loc: WR-035 P50，网页端记录。选读行为克隆协议、图 4–5、表 1–2，CoRL 2022 届按 PMLR 205 正式出版 2023 记年
depth_gap: needs_code_check
---

# R3M: A Universal Visual Representation for Robot Manipulation

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
少演示条件下从图像和本体信息预测动作

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
时间对比、视频语言对齐和稀疏惩罚，冻结后训行为克隆

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
任务、预算、视角混合汇总，反复在线取优难搬到实机

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
时间对比、视频语言对齐和稀疏惩罚，冻结后训行为克隆

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/facebookresearch/r3m
Ego4D 预训练，Franka 和 Adroit 等，演示与训练视角分组，预训练重叠未知
表 2 Franka 成功率 R3M 53.1 (2.7)、MoCo-Ego4D 42.0 (2.8)%，三策略种子，括号按原表

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P50，网页端记录。选读行为克隆协议、图 4–5、表 1–2，CoRL 2022 届按 PMLR 205 正式出版 2023 记年]
