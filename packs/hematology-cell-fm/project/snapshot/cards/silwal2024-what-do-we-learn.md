---
id: "CARD:silwal2024-what-do-we-learn"
title: What Do We Learn from a Large-Scale Study of Pre-Trained Visual Representations in Sim and Real Environments?
authors:
- Sneha Silwal
- Karmesh Yadav
- Tingfan Wu
- Jay Vakil
- Arjun Majumdar
- Sergio Arnaud
- Claire Chen
- Vincent-Pierre Berges
year: 2024
venue: ICRA
doi: 10.1109/icra57147.2024.10610218
arxiv_id: "2310.02219"
url: "https://doi.org/10.1109/icra57147.2024.10610218"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-13T12:12:28+08:00"
updated: "2026-12-13T12:12:28+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: WR-035 P52，网页端正文选读，公开稿 §III–IV、表 I、图 3–4，以 2024 IEEE ICRA 论文集目录核题名及作者，IEEE 落地页验证受限。另核 IEEE ICRA 会议录在 Crossref 的 DOI 元数据
depth_gap: needs_fulltext
---

# What Do We Learn from a Large-Scale Study of Pre-Trained Visual Representations in Sim and Real Environments?

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
实机不能反复挑选策略，模拟测试能否选对底座

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
冻结视觉学策略，对齐演示数和末检查点，匹配仿真任务

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
引言另报 0.929，口径未定，多个条件一起调整

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
冻结视觉学策略，对齐演示数和末检查点，匹配仿真任务

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
unknown
三平台五任务，四任务有人类实机演示，导航单列，Franka 每任务三种子各十次
表 I 取瓶 VC-1 Base/Large 83/43%，图 3 和 §IV-B 仿真与实机相关系数 −0.475 到 0.895，无区间

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P52，网页端正文选读，公开稿 §III–IV、表 I、图 3–4，以 2024 IEEE ICRA 论文集目录核题名及作者，IEEE 落地页验证受限。另核 IEEE ICRA 会议录在 Crossref 的 DOI 元数据]
