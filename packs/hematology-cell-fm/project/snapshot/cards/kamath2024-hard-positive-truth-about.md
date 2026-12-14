---
id: "CARD:kamath2024-hard-positive-truth-about"
title: The Hard Positive Truth about Vision-Language Compositionality
authors: [Amita Kamath, Cheng-Yu Hsieh, Kai-Wei Chang, Ranjay Krishna]
year: 2024
venue: Computer Vision – ECCV 2024
doi: 10.1007/978-3-031-72630-9_3
arxiv_id: "2409.17958"
url: "https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/2149_ECCV_2024_paper.php"
code_url: "https://github.com/amitakamath/hard_positives"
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
evidence_loc: WR-035 P29，网页端记录。选读 §2–4、图2、表1–3，补充表4–7
depth_gap: needs_code_check
---

# The Hard Positive Truth about Vision-Language Compositionality

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
改写真句仍要比错句排得高，否则检索者换说法就找不到

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
固定旧图和负例补同义句，再对比只给难负例与同时给难正例的训练

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
新题更严、随机率变，原始关系标签有误，按属性与关系平均

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
固定旧图和负例补同义句，再对比只给难负例与同时给难正例的训练

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/amitakamath/hard_positives
27,443 替换、28,748 交换题，源于 Visual Genome。另用 COCO 591,753 描述构造训练数据
表1 REPLACE 原/增强，CLIP 61.6/46.8，DAC-LLM 87.6/48.9%。人工抽两组各100题，未给模型 CI

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P29，网页端记录。选读 §2–4、图2、表1–3，补充表4–7]
