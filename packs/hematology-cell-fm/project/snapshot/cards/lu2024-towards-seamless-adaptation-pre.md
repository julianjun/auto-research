---
id: "CARD:lu2024-towards-seamless-adaptation-pre"
title: Towards Seamless Adaptation of Pre-trained Models for Visual Place Recognition
authors: [Feng Lu, Lijun Zhang, Xiangyuan Lan, Shuting Dong, Yaowei Wang, Chun Yuan]
year: 2024
venue: ICLR
url: "https://iclr.cc/virtual/2024/poster/18569"
tags: []
abstraction_tags: []
verified: verified
source: web WR-036
projects: [.]
status: draft
created: "2026-12-13T18:33:04+08:00"
updated: "2026-12-13T18:33:04+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "WR-036 #086，报告第 36 页。网页端正文选读，图 1、附录图 6"
depth_gap: needs_fulltext
---

# Towards Seamless Adaptation of Pre-trained Models for Visual Place Recognition

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
地点识别中的基线问题。相关工作与比较对象包括 DINOv2 适配器。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
将全局地点检索和局部匹配结合。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
有监督适配，另有重排开销。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
将全局地点检索和局部匹配结合。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
地点识别和地标重排。
把全局检索与局部地标匹配结合，附录可见预训练局部匹配与任务适配后的差异。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #086，报告第 36 页。网页端正文选读，图 1、附录图 6]
