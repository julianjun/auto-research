---
id: "CARD:ma2024-segment-anything-medical-images"
title: Segment anything in medical images
authors: [Jun Ma, Yuting He, Feifei Li, Lin Han, Chenyu You, Bo Wang]
year: 2024
venue: Nature Communications
doi: 10.1038/s41467-024-44824-z
arxiv_id: "2304.12306"
url: "https://doi.org/10.1038/s41467-024-44824-z"
code_url: "https://github.com/bowang-lab/MedSAM"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-13T12:14:01+08:00"
updated: "2026-12-13T12:14:01+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: WR-035 P79，网页端正文选读，图 3–4 和 Methods 训练、分组及专用模型比较
depth_gap: needs_code_check
---

# Segment anything in medical images

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
给框的多模态分割，交互条件决定能否复用

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
SAM-B 起步，冻结提示编码器，训练图像与掩码模块 150 轮，训练框由专家标注随机扰动 0–20 像素

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
体素相邻性按扫描隔离，不保证所有任务患者跨源无重合。模拟框非实际交互

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
SAM-B 起步，冻结提示编码器，训练图像与掩码模块 150 轮，训练框由专家标注随机扰动 0–20 像素

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/bowang-lab/MedSAM
1,570,263 图像掩码对含开发验证，内部 8/1/1，按扫描、视频或切片分割，另 60 项外部任务
图 3 原 SAM 息肉中位 Dice 91.3% [IQR 81.2–95.1]，图 4 外测 T1 右肾 SAM 90.1% 超两专用对手

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
1,570,263 图像掩码对含开发验证，内部 8/1/1，按扫描、视频或切片分割，另 60 项外部任务

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P79，网页端正文选读，图 3–4 和 Methods 训练、分组及专用模型比较]
