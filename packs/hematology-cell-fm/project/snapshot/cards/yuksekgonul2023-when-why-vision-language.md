---
id: "CARD:yuksekgonul2023-when-why-vision-language"
title: When and why vision-language models behave like bags-of-words, and what to do about it?
authors: [Mert Yuksekgonul, Federico Bianchi, Pratyusha Kalluri, Dan Jurafsky, James Zou]
year: 2023
venue: ICLR
arxiv_id: "2210.01936"
url: "https://iclr.cc/virtual/2023/poster/10875"
code_url: "https://github.com/mertyg/vision-language-models-are-bows"
tags: []
abstraction_tags: []
verified: verified
source: web WR-035
projects: [.]
status: draft
created: "2026-12-13T12:14:37+08:00"
updated: "2026-12-13T12:14:37+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: WR-035 P26，网页端记录。选读 §2–4、图1–3、附表3，按正式 PDF 首页
depth_gap: needs_code_check
---

# When and why vision-language models behave like bags-of-words, and what to do about it?

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
通常检索可能凭关键词成功，忽视属性绑定

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
固定模型打乱语序，再用相似图和改写错句微调 CLIP-B/32

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
有序信息仍有用，打乱还改变自然度

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
固定模型打乱语序，再用相似图和改写错句微调 CLIP-B/32

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/mertyg/vision-language-models-are-bows
Visual Genome、COCO 和 Flickr30k，训练变体用 COCO，基座接触未完全排除
附表3 COCO Text Recall@1 原0.503，打乱全部词0.341±0.001（三次 SD）

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P26，网页端记录。选读 §2–4、图1–3、附表3，按正式 PDF 首页]
