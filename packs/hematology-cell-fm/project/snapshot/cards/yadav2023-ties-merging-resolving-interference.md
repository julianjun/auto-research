---
id: "CARD:yadav2023-ties-merging-resolving-interference"
title: "TIES-Merging: Resolving Interference When Merging Models"
authors: [Prateek Yadav, Derek Tam, Leshem Choshen, Colin Raffel, Mohit Bansal]
year: 2023
venue: Advances in Neural Information Processing Systems 36
doi: 10.52202/075280-0310
arxiv_id: "2306.01708"
url: "https://proceedings.neurips.cc/paper_files/paper/2023/hash/1644c9af28ab7916874f6fd6228a9bcf-Abstract-Conference.html"
code_url: "https://github.com/prateeky2806/ties-merging"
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
evidence_loc: WR-035 P44，网页端记录。选读方法及表 1、3，视觉全调与同任务多检查点
depth_gap: needs_code_check
---

# TIES-Merging: Resolving Interference When Merging Models

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
多任务部署尽量少保留独立模型

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
删小更新，按符号一致性合并保留项，原微调仍需执行

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
未证独立底座可合，旧零样本未核

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
删小更新，按符号一致性合并保留项，原微调仍需执行

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/prateeky2806/ties-merging
CLIP 八个分类任务，两种尺寸，分有无验证集，预训练重叠未知
表 1 无验证集 ViT-B/32 直接平均 65.8、本文 72.4，联合训练 88.9，八任务均值，无区间

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P44，网页端记录。选读方法及表 1、3，视觉全调与同任务多检查点]
