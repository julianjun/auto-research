---
id: "CARD:shi2026-vision-transformers-need-more"
title: Vision Transformers Need More Than Registers
authors: [Cheng Shi, Yizhou Yu, Sibei Yang]
year: 2026
venue: CVPR
arxiv_id: "2602.22394"
url: "https://openaccess.thecvf.com/content/CVPR2026/html/Shi_Vision_Transformers_Need_More_Than_Registers_CVPR_2026_paper.html"
code_url: "https://github.com/ChengShiest/LAST-ViT"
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
read_depth: full-text+code
evidence_loc: WR-035 P23，网页端记录。选读 §4–6、表1–3、7–9、图3–4。visualization/evaluate_patch_hit.py 18–68、README 聚合示例
depth_gap: null
---

# Vision Transformers Need More Than Registers

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
高分类分数未保证最高响应位于主体

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
比较局部窗口和全局依赖，在训练时聚合通道稳定度靠前的块

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
PiB 非整框质量。表1和表3的 DINO 起点不同，复评窗口短

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
比较局部窗口和全局依赖，在训练时聚合通道稳定度靠前的块

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/ChengShiest/LAST-ViT
ImageNet 单对象标注验证子集，另测 VOC 等。数据预暴露依底座
表1 OpenCLIP-ViT PiB 39.8→37.6%，表9 K49→7 的 VOC07 15.8→32.1，无多种子区间
WR-035 网页端报告所引代码或说明文件，未在本地复跑。选读 §4–6、表1–3、7–9、图3–4。visualization/evaluate_patch_hit.py 18–68、README 聚合示例

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text+code · 依据: WR-035 P23，网页端记录。选读 §4–6、表1–3、7–9、图3–4。visualization/evaluate_patch_hit.py 18–68、README 聚合示例]
