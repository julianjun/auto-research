---
id: "CARD:xu2025-specialized-foundation-models-struggle"
title: Specialized Foundation Models Struggle to Beat Supervised Baselines
authors:
- Zongzhe Xu
- Ritvik Gupta
- Wenduo Cheng
- Alexander Shen
- Junhong Shen
- Ameet Talwalkar
- Mikhail Khodak
year: 2025
venue: ICLR
arxiv_id: "2411.02796"
url: "https://proceedings.iclr.cc/paper_files/paper/2025/hash/ffa1301939cc707d6e986e6c4124340b-Abstract-Conference.html"
code_url: "https://github.com/ritvikgupta199/DASHA"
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
evidence_loc: WR-035 P59，网页端记录。选读 §4.2、§5、表 2、18、19
depth_gap: needs_code_check
---

# Specialized Foundation Models Struggle to Beat Supervised Baselines

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
要决定标注充足或较少时是否采用大底座

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
对监督网络搜索卷积核与膨胀率，并对基础模型微调选参

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
调参时数有估算，不含上游训练，非分割验证

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
对监督网络搜索卷积核与膨胀率，并对基础模型微调选参

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/ritvikgupta199/DASHA
GeoBench 五项加四项卫星分类，20% 子集与全量，部分上游重叠未排除
表 2 监督 77.85、CROMA-L 78.03、DOFA-L 78.80，准确率与 mAP 聚合，未给统一差值区间

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P59，网页端记录。选读 §4.2、§5、表 2、18、19]
