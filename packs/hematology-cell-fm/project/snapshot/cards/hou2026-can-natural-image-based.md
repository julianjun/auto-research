---
id: "CARD:hou2026-can-natural-image-based"
title: Can a Natural Image-Based Foundation Model Outperform a Retina-Specific Model in Detecting Ocular and Systemic Diseases?
authors:
- Qingshan Hou
- Yukun Zhou
- Jocelyn Hui Lin Goh
- Ke Zou
- Samantha Min Er Yew
- Sahana Srinivasan
- Meng Wang
- Thaddaeus Wai Soon Lo
year: 2026
venue: Ophthalmology Science
doi: 10.1016/j.xops.2025.100923
arxiv_id: "2502.06289"
url: "https://doi.org/10.1016/j.xops.2025.100923"
code_url: "https://github.com/HouQingshan/DINOv2"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-13T12:13:45+08:00"
updated: "2026-12-13T12:13:45+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: WR-035 P74，网页端正文选读，图 2、7、10、11，Fine-Tuning、统计与讨论。2025-08-27 上线，2026-01 卷期
depth_gap: needs_code_check
---

# Can a Natural Image-Based Foundation Model Outperform a Retina-Specific Model in Detecting Ocular and Systemic Diseases?

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
眼病与三年系统疾病风险预测对模型的选择可分离

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
微调 DINOv2-S/B/L 加分类头，验证 AUROC 选模，使用现成 RETFound 任务权重，标签量 10%–100%

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
bootstrap 标准误口径可疑，不能归因于某类纹理。预印本旧题已合并

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
none

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/HouQingshan/DINOv2
八个公开眼病集及 AlzEye，跨眼病集及 UK Biobank 验证，按项目切分
图 2、7 Glaucoma Fundus 的 B 对 RETFound .958/.940，内部心衰 .771/.796。100 次 bootstrap 不是训练种子

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
八个公开眼病集及 AlzEye，跨眼病集及 UK Biobank 验证，按项目切分

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P74，网页端正文选读，图 2、7、10、11，Fine-Tuning、统计与讨论。2025-08-27 上线，2026-01 卷期]
