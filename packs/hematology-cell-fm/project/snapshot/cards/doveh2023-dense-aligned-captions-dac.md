---
id: "CARD:doveh2023-dense-aligned-captions-dac"
title: Dense and Aligned Captions (DAC) Promote Compositional Reasoning in VL Models
authors:
- Sivan Doveh
- Assaf Arbelle
- Sivan Harary
- Roei Herzig
- Donghyun Kim
- Paola Cascante-Bonilla
- Amit Alfassy
- Rameswar Panda
year: 2023
venue: Advances in Neural Information Processing Systems 36
doi: 10.52202/075280-3327
arxiv_id: "2305.19595"
url: "https://proceedings.nips.cc/paper_files/paper/2023/hash/efe406d6d2674d176cdcd958ce605d17-Abstract-Conference.html"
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
evidence_loc: WR-035 P28，网页端记录。选读 §3.7、表1、2、4–5
depth_gap: null
---

# Dense and Aligned Captions (DAC) Promote Compositional Reasoning in VL Models

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
稀疏的配对描述不能直接教会局部关系区分

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
BLIP2 补描述，再用语言模型或分割增加密度，加入负例与多实例信号

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
额外教师、文本、训练批量联动。不可用此表证明全局组合理解

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
BLIP2 补描述，再用语言模型或分割增加密度，加入负例与多实例信号

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
unknown
CC3M 微调，VL-Checklist 与 ARO 等测试，五轮，训练预算随配置变
表1 Relation 63.05→86.41%，ARO COCO 47.9→94.47%，未给该格种子区间

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P28，网页端记录。选读 §3.7、表1、2、4–5]
