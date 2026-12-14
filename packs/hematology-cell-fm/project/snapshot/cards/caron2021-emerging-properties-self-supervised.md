---
id: "CARD:caron2021-emerging-properties-self-supervised"
title: Emerging Properties in Self-Supervised Vision Transformers
authors:
- Mathilde Caron
- Hugo Touvron
- Ishan Misra
- Hervé Jégou
- Julien Mairal
- Piotr Bojanowski
- Armand Joulin
year: 2021
venue: ICCV
doi: 10.1109/iccv48922.2021.00951
arxiv_id: "2104.14294"
url: "https://openaccess.thecvf.com/content/ICCV2021/html/Caron_Emerging_Properties_in_Self-Supervised_Vision_Transformers_ICCV_2021_paper.html"
code_url: "https://github.com/facebookresearch/dino"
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
evidence_loc: WR-035 P05，网页端记录。选读图1–2、§4–5、表2/5/7
depth_gap: needs_code_check
---

# Emerging Properties in Self-Supervised Vision Transformers

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
无像素监督的整图特征意外支持场景定位和检索

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
学生预测跨视图教师分布，教师由移动平均更新，近邻读出

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
注意图主体不等于像素标注，跨方法未等成本

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
学生预测跨视图教师分布，教师由移动平均更新，近邻读出

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/facebookresearch/dino
IN1K 预训，验证分类，DAVIS 2017 视频传播，跨源近重复未知
表2 ViT-S 近邻74.5%、线性77.0%，同表 SwAV 近邻66.3%，无区间

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P05，网页端记录。选读图1–2、§4–5、表2/5/7]
