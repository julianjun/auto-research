---
id: "CARD:gadre2023-datacomp-search-next-generation"
title: "DataComp: In search of the next generation of multimodal datasets"
authors:
- Samir Yitzhak Gadre
- Gabriel Ilharco
- Alex Fang
- Jonathan Hayase
- Georgios Smyrnis
- Thao Nguyen
- Ryan Marten
- Mitchell Wortsman
year: 2023
venue: NeurIPS (Datasets and Benchmarks Track)
doi: 10.52202/075280-1179
arxiv_id: "2304.14108"
url: "https://proceedings.neurips.cc/paper_files/paper/2023/hash/56332d41d55ad7ad8024aac625881be7-Abstract-Datasets_and_Benchmarks.html"
code_url: "https://github.com/mlfoundations/datacomp"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-13T12:12:52+08:00"
updated: "2026-12-13T12:12:52+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: WR-035 P15，网页端正文选读，正式特殊轨道详情页、§3–5、表2–3、图2
depth_gap: needs_code_check
---

# DataComp: In search of the next generation of multimodal datasets

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
预算给定时比较图文数据筛选，避免把抽样次数当独立图像量

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
固定每档 CLIP 配方，改变选入子集，反复采满预算

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
跨档网络或总采样变，数据教师成本另计

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
固定每档 CLIP 配方，改变选入子集，反复采满预算

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/mlfoundations/datacomp
Common Crawl 至12.8B候选，评测近重过滤，38测试集，筛选利用 ImageNet 训练图
表3 medium累计128M，38集均值0.258/0.328/0.328，ImageNet后两者0.273/0.297，主表无区间

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P15，网页端正文选读，正式特殊轨道详情页、§3–5、表2–3、图2]
