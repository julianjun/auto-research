---
id: "CARD:chen2026-intervention-aware-multiscale-represent"
title: Intervention-Aware Multiscale Representation Learning from Imaging Phenomics and Perturbation Transcriptomics
authors: [Jiayuan Chen, Ruoqi Liu, Zishan Gu, Ping Zhang]
year: 2026
venue: CVPR
arxiv_id: "2604.22832"
url: "https://openaccess.thecvf.com/content/CVPR2026/html/Chen_Intervention-Aware_Multiscale_Representation_Learning_from_Imaging_Phenomics_and_Perturbation_Transcriptomics_CVPR_2026_paper.html"
tags: []
abstraction_tags: []
verified: verified
source: web WR-035
projects: [.]
status: draft
created: "2026-12-13T12:15:39+08:00"
updated: "2026-12-13T12:15:39+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: WR-035 P72，网页端记录。CVF 正文选读 §4.1–4.5、图 3、表 2–4。首页脚注链接的 README 指向 ICCV 2025 另文
depth_gap: needs_fulltext
---

# Intervention-Aware Multiscale Representation Learning from Imaging Phenomics and Perturbation Transcriptomics

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
图像推理条件下，识别新处理和恢复已知关联的排序可不同

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
训练阶段额外引入分子表征、转录组与处理元数据的教师，视觉学生推理只用图像

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
配对量和图像量联动，目标关联检索不等于证明机制。未核实与该文匹配的源码

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
训练阶段额外引入分子表征、转录组与处理元数据的教师，视觉学生推理只用图像

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
unknown
CPG-Pilot、RxRx3、CPG-12。任务 1 按干预拆，任务 2 用全部特征与已知关联评估，转录组按细胞系和化合物弱配对
表 2 50 次运行，ViT RxRx3 Top-1 为 DINO 4.82%、CL(D) 5.16%、TIDE 5.62%。表 3 报告 100 随机种子，TIDE AP .317

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
CPG-Pilot、RxRx3、CPG-12。任务 1 按干预拆，任务 2 用全部特征与已知关联评估，转录组按细胞系和化合物弱配对

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P72，网页端记录。CVF 正文选读 §4.1–4.5、图 3、表 2–4。首页脚注链接的 README 指向 ICCV 2025 另文]
