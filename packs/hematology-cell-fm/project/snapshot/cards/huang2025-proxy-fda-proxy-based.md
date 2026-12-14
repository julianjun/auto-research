---
id: "CARD:huang2025-proxy-fda-proxy-based"
title: "Proxy-FDA: Proxy-based Feature Distribution Alignment for Fine-tuning Vision Foundation Models without Forgetting"
authors:
- Chen Huang
- Skyler Seto
- Hadi Pouransari
- Mehrdad Farajtabar
- Raviteja Vemulapalli
- Fartash Faghri
- Oncel Tuzel
- Barry-John Theobald
year: 2025
venue: ICML
arxiv_id: "2505.24088"
url: "https://proceedings.mlr.press/v267/huang25ac.html"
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
evidence_loc: WR-035 P39，网页端记录。选读 §3–4、表 1、图 3、附表 5，PMLR 原文及正式镜像
depth_gap: null
---

# Proxy-FDA: Proxy-based Feature Distribution Alignment for Fine-tuning Vision Foundation Models without Forgetting

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
单任务优化后仍需给其他任务提供视觉特征

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
更新视觉编码器，约束原近邻结构并生成代理特征，另试少样本提示微调

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
朴素与其他行头初始化不同，重新训头用到目标监督

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
更新视觉编码器，约束原近邻结构并生成代理特征，另试少样本提示微调

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
unknown
十任务轮换，附表 5 ImageNet 微调后在另外五库训探针，预训练重叠未知
附表 5 DINOv2-B 的五任务均值变化，普通 −2.71、LP-FT −1.86、加完整约束 +0.85 点，未列差值区间

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P39，网页端记录。选读 §3–4、表 1、图 3、附表 5，PMLR 原文及正式镜像]
