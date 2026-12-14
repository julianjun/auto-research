---
id: "CARD:shu2022-test-time-prompt-tuning"
title: Test-Time Prompt Tuning for Zero-Shot Generalization in Vision-Language Models
authors: [Manli Shu, Weili Nie, De-An Huang, Zhiding Yu, Tom Goldstein, Anima Anandkumar, Chaowei Xiao]
year: 2022
venue: NeurIPS
arxiv_id: "2209.07511"
url: "https://proceedings.neurips.cc/paper_files/paper/2022/hash/5bf2b802e24106064dc547ae9283bb0c-Abstract-Conference.html"
code_url: "https://github.com/azshue/TPT"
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
evidence_loc: "§3–4，表1–2"
depth_gap: needs_code_check
---

# Test-Time Prompt Tuning for Zero-Shot Generalization in Vision-Language Models

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
CLIP固定提示或ImageNet上每类16样本的源提示，再单图做一次梯度更新

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
63个裁剪加原图，取低熵10%视图，最小化边缘熵优化提示

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
使用B即时更新，逐图重置也不是固定模型。未排除预训练重叠

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
63个裁剪加原图，取低熵10%视图，最小化边缘熵优化提示

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/azshue/TPT
表1的ImageNet偏移与表2换类细粒度任务分开
ViT-B/16的CoOp到CoOp加TPT在V2上64.20到66.83

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-028 · 阅读深度: full-text · 依据: §3–4，表1–2]
