---
id: "CARD:koohbanani2020-nuclick-deep-learning-framework"
title: "NuClick: A deep learning framework for interactive segmentation of microscopic images"
authors: [Navid Alemi Koohbanani, Mostafa Jahanifar, Neda Zamani Tajadin, Nasir Rajpoot]
year: 2020
venue: Medical Image Analysis
doi: 10.1016/j.media.2020.101771
arxiv_id: "2005.14511"
url: "https://wrap.warwick.ac.uk/id/eprint/139218/1/WRAP-nuclick-Rajpoot-2020.pdf"
code_url: "https://github.com/navidstuv/NuClick ，页面所列核分割权重不等同于WBC权重"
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
evidence_loc: "§§3、4.1–4.5，表3、8，官方README"
depth_gap: needs_code_check
---

# NuClick: A deep learning framework for interactive segmentation of microscopic images

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
交互式卷积网络，白细胞评估用真值质心生成正负点图

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
RGB和包含、排除点图输入多尺度编码解码器，细胞块256²

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
未论证原始细胞跨合成划分独立，不能等同自动发现

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
RGB和包含、排除点图输入多尺度编码解码器，细胞块256²

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/navidstuv/NuClick ，页面所列核分割权重不等同于WBC权重
外周血五类11,000个不黏连细胞变形合成2,689张，每图10至30个，训练中留20%验证
表3白细胞Dice 0.983、AJI 0.954、PQ 0.958，IoU大于0.5匹配

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
外周血五类11,000个不黏连细胞变形合成2,689张，每图10至30个，训练中留20%验证

## 笔记


[来源: WR-027 · 阅读深度: full-text · 依据: §§3、4.1–4.5，表3、8，官方README]
