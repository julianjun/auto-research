---
id: "CARD:liu2024-lost-middle-how-language"
title: "Lost in the Middle: How Language Models Use Long Contexts"
authors:
- Nelson F. Liu
- Kevin Lin
- John Hewitt
- Ashwin Paranjape
- Michele Bevilacqua
- Fabio Petroni
- Percy Liang
year: 2024
venue: Transactions of the Association for Computational Linguistics
doi: 10.1162/tacl_a_00638
arxiv_id: "2307.03172"
url: "https://aclanthology.org/2024.tacl-1.9/"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-13T12:13:06+08:00"
updated: "2026-12-13T12:13:06+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: WR-035 P57，网页端正文选读， §2–4，表 1、图 7、9，ACL 正式 PDF
depth_gap: needs_fulltext
---

# Lost in the Middle: How Language Models Use Long Contexts

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
长文本内定位证据和回答问题

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
不更新模型，调整证据位置，在数据前后都放查询

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
模型版本固定，不能跨模态直接移植结论

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
不更新模型，调整证据位置，在数据前后都放查询

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
unknown
自然问答 2655 个筛选问题，合成 75、140、300 对键值各 500 例，预训练暴露未知
§4.2 GPT-3.5-Turbo 16K 三百对键值最差位置 45.6%，重复查询后 100%，无区间

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P57，网页端正文选读， §2–4，表 1、图 7、9，ACL 正式 PDF]
