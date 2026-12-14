---
id: "CARD:miranda2024-bivlc-extending-vision-language"
title: "BiVLC: Extending Vision-Language Compositionality Evaluation with Text-to-Image Retrieval"
authors: [Imanol Miranda, Ander Salaberria, Eneko Agirre, Gorka Azkune]
year: 2024
venue: NeurIPS Datasets and Benchmarks Track
doi: 10.52202/079017-3232
arxiv_id: "2406.09952"
url: "https://proceedings.neurips.cc/paper_files/paper/2024/hash/b8b93c48f5bfa385d071342089d70422-Abstract-Datasets_and_Benchmarks_Track.html"
code_url: "https://github.com/IMirandaM/BiVLC"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-13T12:12:57+08:00"
updated: "2026-12-13T12:12:57+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: WR-035 P30，网页端正文选读， §4–6 表1–5、附录数据与代码说明
depth_gap: needs_code_check
---

# BiVLC: Extending Vision-Language Compositionality Evaluation with Text-to-Image Retrieval

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
单向图找文通过不能保证双向关系一致

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
两图两句双向联合判对，增加额外图训练，测合成识别捷径

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
合成图、任务与口径改变，未检验 P29 全部变体

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
两图两句双向联合判对，增加额外图训练，测合成识别捷径

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/IMirandaM/BiVLC
由 SugarCrepe 扩充图文，11,732 个方向性检索例，含合成图，非独立组数
表2 同为151M，CLIPCOCO/NegCLIP 的 SugarCrepe 84.66/85.64，Group 60.96/58.75%，未见区间

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P30，网页端正文选读， §4–6 表1–5、附录数据与代码说明]
