---
id: "CARD:zhou2022-ibot-image-bert-pre"
title: "iBOT: Image BERT Pre-Training with Online Tokenizer"
authors: [Jinghao Zhou, Chen Wei, Huiyu Wang, Wei Shen, Cihang Xie, Alan Yuille, Tao Kong]
year: 2022
venue: ICLR
arxiv_id: "2111.07832"
url: "https://iclr.cc/virtual/2022/poster/6156"
code_url: "https://github.com/bytedance/ibot"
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
evidence_loc: WR-035 P07，网页端记录。选读图2–3、表1、页8–9及附表10，题名按官方仓库文本去装饰图符
depth_gap: needs_code_check
---

# iBOT: Image BERT Pre-Training with Online Tokenizer

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
预测视觉符号时需决定是否额外预训分词器

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
移动平均教师提供未遮挡图块软目标，联合分类符号蒸馏

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
不能据一配置否定所有纯掩码训练，教师计算另计

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
移动平均教师提供未遮挡图块软目标，联合分类符号蒸馏

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/bytedance/ibot
IN1K，ViT-S/16 消融300轮，预测率0.3，无多裁剪
第9页 固定 DINO 分词器与联合方案近邻44.3%、69.1%，单独掩码项9.5%，无区间

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P07，网页端记录。选读图2–3、表1、页8–9及附表10，题名按官方仓库文本去装饰图符]
