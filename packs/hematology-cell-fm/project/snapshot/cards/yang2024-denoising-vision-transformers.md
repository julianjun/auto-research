---
id: "CARD:yang2024-denoising-vision-transformers"
title: Denoising Vision Transformers
authors:
- Jiawei Yang
- Katie Z Luo
- Jiefeng Li
- Congyue Deng
- Leonidas Guibas
- Dilip Krishnan
- Kilian Q Weinberger
- Yonglong Tian
year: 2024
venue: Computer Vision – ECCV 2024
doi: 10.1007/978-3-031-73013-9_26
arxiv_id: "2401.02957"
url: "https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/11504_ECCV_2024_paper.php"
code_url: "https://github.com/Jiawei-Yang/Denoising-ViT"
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
evidence_loc: WR-035 P24，网页端记录。选读 图2–3、§5 表1–6，补充 A/B、表S1–S3、图S8。WR-043 本地核对。ECCV 正文选读，图 1，表 2–4。
depth_gap: needs_code_check
---

# Denoising Vision Transformers

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
网格干扰局部相似性，影响分割与物体发现

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
多视图分解坐标与语义，冻结 ViT 拟合一个新块

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
多视图信号、额外参数与平滑作用未完全分解 图 1 的 32.75 到 54.32 为目标发现 CorLoc。去噪器需要另行学习。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
多视图分解坐标与语义，冻结 ViT 拟合一个新块

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/Jiawei-Yang/Denoising-ViT
VOC07/12 去验证图抽一万训练去噪器。ADE20K、NYUv2 等另测，读出用标签
表2 公开 DINOv2-reg-B 的 ADE mIoU 48.22→49.34，未报 CI DINOv2 在 VOC2012 语义分割 mIoU 由 83.60 到 84.84，VOC 检测 mAP 由 81.4 到 81.9。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P24，网页端记录。选读 图2–3、§5 表1–6，补充 A/B、表S1–S3、图S8。WR-043 本地核对。ECCV 正文选读，图 1，表 2–4。]
