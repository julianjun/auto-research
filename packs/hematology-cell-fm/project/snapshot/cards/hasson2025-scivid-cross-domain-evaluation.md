---
id: "CARD:hasson2025-scivid-cross-domain-evaluation"
title: "SciVid: Cross-Domain Evaluation of Video Models in Scientific Applications"
authors:
- Yana Hasson
- Pauline Luc
- Liliane Momeni
- Maks Ovsjanikov
- Guillaume Le Moing
- Alina Kuznetsova
- Sofia Ira Ktena
- Jennifer J. Sun
year: 2025
venue: ICCV
doi: 10.1109/iccv51701.2025.02024
arxiv_id: "2507.03578"
url: "https://openaccess.thecvf.com/content/ICCV2025/html/Hasson_SciVid_Cross-Domain_Evaluation_of_Video_Models_in_Scientific_Applications_ICCV_2025_paper.html"
code_url: "https://github.com/google-deepmind/scivid"
tags: []
abstraction_tags: []
verified: verified
source: web WR-035
projects: [.]
status: draft
created: "2026-12-13T12:14:38+08:00"
updated: "2026-12-13T12:14:38+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: WR-035 P54，网页端记录。选读 §3–5、图 3、表 1、2、5，CVF 正式论文 PDF
depth_gap: needs_code_check
---

# SciVid: Cross-Domain Evaluation of Video Models in Scientific Applications

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
同样视频数据，行为识别与跟踪分别需要多少时序信息

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
按任务固定读出比较冻结底座，4DS-e 另试乱序训练读出

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
不同模型不等算力，乱序实验不可代替每个模型的因果检验

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
按任务固定读出比较冻结底座，4DS-e 另试乱序训练读出

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/google-deepmind/scivid
CalMS21 小鼠行为、FlyVsFly、STIR 等，STIR 无训练集，帧相邻泄漏未全面审计
表 5 DINOv2-L/VideoMAE-L/V-JEPA-L 在 CalMS21 mAP 0.867/0.779/0.829，STIR 0.191/0.456/0.408，无区间

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P54，网页端记录。选读 §3–5、图 3、表 1、2、5，CVF 正式论文 PDF]
