---
id: "CARD:wang2021-dense-contrastive-learning-self"
title: Dense Contrastive Learning for Self-Supervised Visual Pre-Training
authors: [Xinlong Wang, Rufeng Zhang, Chunhua Shen, Tao Kong, Lei Li]
year: 2021
venue: 2021 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)
doi: 10.1109/cvpr46437.2021.00304
arxiv_id: "2011.09157"
url: "https://openaccess.thecvf.com/content/CVPR2021/html/Wang_Dense_Contrastive_Learning_for_Self-Supervised_Visual_Pre-Training_CVPR_2021_paper.html"
code_url: "https://github.com/WXinlong/DenseCL"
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
evidence_loc: WR-035 P14，网页端记录。选读§3.1–3.4、表1、3–5、8
depth_gap: needs_code_check
---

# Dense Contrastive Learning for Self-Supervised Visual Pre-Training

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
分类不保证多目标场景中的检测与定位

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
在整图对比项外加入按骨干相似匹配的局部对比项

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
试验次数不等于独立重训数，稠密监督收益不能都归于匹配

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
在整图对比项外加入按骨干相似匹配的局部对比项

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/WXinlong/DenseCL
COCO train2017 800轮或 IN 训练200轮。VOC trainval07+12 调检测，test07 评估，分类另用 train07
表1 VOC AP 54.7→56.7，五次试验均值，无区间，表4 权重0.9分类77.8 mAP

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P14，网页端记录。选读§3.1–3.4、表1、3–5、8]
