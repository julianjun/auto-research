---
id: "CARD:simoni2025-dinov3"
title: DINOv3
authors:
- Oriane Siméoni
- Huy V. Vo
- Maximilian Seitzer
- Federico Baldassarre
- Maxime Oquab
- Cijo Jose
- Vasil Khalidov
- Marc Szafraniec
year: 2026
venue: TMLR
arxiv_id: "2508.10104"
url: "https://jmlr.org/tmlr/papers/"
code_url: "https://github.com/facebookresearch/dinov3"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-13T12:12:49+08:00"
updated: "2026-12-13T12:12:49+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "WR-035 P09，网页端正文选读，2025-08-13 v1 §3–5图5–11及2026期刊补件§B图20、§C.5图21及训练配置，送审稿图10b与表3。TMLR 目录 2026-05 核对 https://jmlr.org/tmlr/papers/ （OpenReview 2NlGyqNjns）"
depth_gap: needs_code_check
---

# DINOv3

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
长训后分类改善但冻结分割退化，影响交付时点

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
7B 主训后按早期教师图块 Gram 关系继续优化，另做分辨率适配与蒸馏

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
同期改损失权重，额外教师成本，未见同规格独立复跑

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
7B 主训后按早期教师图块 Gram 关系继续优化，另做分辨率适配与蒸馏

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/facebookresearch/dinov3
LVD-1689M 训练，IN1K、VOC、ADE20K、NYU，不主张全池逐图可复核
v1图9b ADE 50.3→53.6→55.7，IN1K 88.2→88.0→88.0%，无区间

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P09，网页端正文选读，2025-08-13 v1 §3–5图5–11及2026期刊补件§B图20、§C.5图21及训练配置，送审稿图10b与表3。TMLR 目录 2026-05 核对 https://jmlr.org/tmlr/papers/ （OpenReview 2NlGyqNjns）]
