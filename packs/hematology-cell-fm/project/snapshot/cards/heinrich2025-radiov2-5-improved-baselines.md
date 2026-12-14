---
id: "CARD:heinrich2025-radiov2-5-improved-baselines"
title: "RADIOv2.5: Improved Baselines for Agglomerative Vision Foundation Models"
authors:
- Greg Heinrich
- Mike Ranzinger
- Hongxu Yin
- Yao Lu
- Jan Kautz
- Andrew Tao
- Bryan Catanzaro
- Pavlo A. Molchanov
year: 2025
venue: CVPR
doi: 10.1109/cvpr52734.2025.02094
arxiv_id: "2412.07679"
url: "https://openaccess.thecvf.com/content/CVPR2025/html/Heinrich_RADIOv2.5_Improved_Baselines_for_Agglomerative_Vision_Foundation_Models_CVPR_2025_paper.html"
code_url: "https://github.com/NVlabs/RADIO"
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
evidence_loc: WR-035 P43，网页端记录。选读 §2.2、§3–4、图 2–5、表 1–2，CVF 正式论文 PDF
depth_gap: needs_code_check
---

# RADIOv2.5: Improved Baselines for Agglomerative Vision Foundation Models

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
高分辨率分类与多教师能力保留

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
多尺寸匹配教师，插值学生或裁教师特征，更新学生与投影

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
A 与三阶段日程不等步数，OpenAI CLIP 清单与 C 行标题有歧义

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
多尺寸匹配教师，插值学生或裁教师特征，更新学生与投影

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/NVlabs/RADIO
DataComp1B，ImageNet 零样本、ADE20K 冻结探针、COCO 等，和 P42 共用数据源
表 1 A→B 零样本 78.35→81.21%，ADE20K 50.03→52.84，未见配对区间

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P43，网页端记录。选读 §2.2、§3–4、图 2–5、表 1–2，CVF 正式论文 PDF]
