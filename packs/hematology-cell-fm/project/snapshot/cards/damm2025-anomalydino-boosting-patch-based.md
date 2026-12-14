---
id: "CARD:damm2025-anomalydino-boosting-patch-based"
title: "AnomalyDINO: Boosting Patch-based Few-Shot Anomaly Detection with DINOv2"
authors: [Simon Damm, Mike Laszkiewicz, Johannes Lederer, Asja Fischer]
year: 2025
venue: WACV
doi: 10.1109/wacv61041.2025.00136
arxiv_id: "2405.14529"
url: "https://openaccess.thecvf.com/content/WACV2025/html/Damm_AnomalyDINO_Boosting_Patch-Based_Few-Shot_Anomaly_Detection_with_DINOv2_WACV_2025_paper.html"
code_url: "https://github.com/dammsi/AnomalyDINO"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-13T12:13:05+08:00"
updated: "2026-12-13T12:13:05+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: WR-035 P55，网页端正文选读， §3–4、表 2–3、补表 6 及补图 11、13
depth_gap: needs_code_check
---

# AnomalyDINO: Boosting Patch-based Few-Shot Anomaly Detection with DINOv2

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
少量合格图，方向可能本身就是缺陷标签

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
冻结 DINOv2-S，旋转正常参照并按局部最近邻距离聚合

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
单张漏检不能估计频率，缺生产阈值

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
冻结 DINOv2-S，旋转正常参照并按局部最近邻距离聚合

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/dammsi/AnomalyDINO
MVTec-AD、VisA 按产品类别取正常参照，测试图共用，预训练接触未知
附录 C 图 11 螺丝单参照 448 像素旋转 AUROC 65.6→89.2%，三次，图 13 错位晶体管方向相反

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P55，网页端正文选读， §3–4、表 2–3、补表 6 及补图 11、13]
