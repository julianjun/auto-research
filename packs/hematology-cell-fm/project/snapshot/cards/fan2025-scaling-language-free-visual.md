---
id: "CARD:fan2025-scaling-language-free-visual"
title: Scaling Language-Free Visual Representation Learning
authors:
- David Fan
- Shengbang Tong
- Jiachen Zhu
- Koustuv Sinha
- Zhuang Liu
- Xinlei Chen
- Michael Rabbat
- Nicolas Ballas
year: 2025
venue: ICCV
doi: 10.1109/iccv51701.2025.00042
arxiv_id: "2504.01017"
url: "https://openaccess.thecvf.com/content/ICCV2025/html/Fan_Scaling_Language-Free_Visual_Representation_Learning_ICCV_2025_paper.html"
code_url: "https://github.com/facebookresearch/webssl"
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
evidence_loc: WR-035 P17，网页端记录。选读§2–4、图3–4、7、表1–2
depth_gap: needs_code_check
---

# Scaling Language-Free Visual Representation Learning

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
问答差距有多少属于视觉预训练阶段的语言监督

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
按图像池和容量训练对比视觉自监督与 CLIP，扫描累计样本

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
同曝光未等计算，表2分辨率行不能当数据消融

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
按图像池和容量训练对比视觉自监督与 CLIP，扫描累计样本

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/facebookresearch/webssl
MC-2B 图像池自带文本策划，视觉端冻结后同 Llama-3 8B Instruct 流程，跨源重复未排除
图4 累计1B至8B，OCR与图表持续提升，表2 Web-DINO 7B 224及518分辨率对应39.4与55.1，未给区间

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P17，网页端记录。选读§2–4、图3–4、7、表1–2]
