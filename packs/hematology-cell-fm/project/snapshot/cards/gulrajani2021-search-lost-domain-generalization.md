---
id: "CARD:gulrajani2021-search-lost-domain-generalization"
title: In Search of Lost Domain Generalization
authors: [Ishaan Gulrajani, David Lopez-Paz]
year: 2021
venue: ICLR
arxiv_id: "2007.01434"
url: "https://iclr.cc/virtual/2021/poster/2998"
code_url: "https://github.com/facebookresearch/DomainBed"
tags: []
abstraction_tags: []
verified: verified
source: web WR-027
projects: [.]
status: draft
created: "2026-12-12T20:29:50+08:00"
updated: "2026-12-12T20:29:50+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "§3.1、结果表和 README Model selection criteria"
depth_gap: needs_code_check
---

# In Search of Lost Domain Generalization

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
多源域泛化，留出一个测试域。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
统一实现及资源预算比较 ERM 与域泛化。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
自然图像基准不检查病人、切片或裁图重叠。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
统一实现及资源预算比较 ERM 与域泛化。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/facebookresearch/DomainBed
DomainBed 多数据集，论文版七套，区分训练域、额外留出域与目标域验证。
控制协议下普通 ERM 有竞争力，不是血液任务结论。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-027 · 阅读深度: full-text · 依据: §3.1、结果表和 README Model selection criteria]
