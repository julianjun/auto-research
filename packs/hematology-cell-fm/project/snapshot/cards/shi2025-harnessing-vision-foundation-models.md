---
id: "CARD:shi2025-harnessing-vision-foundation-models"
title: Harnessing Vision Foundation Models for High-Performance, Training-Free Open Vocabulary Segmentation
authors: [Yuheng Shi, Minjing Dong, Chang Xu]
year: 2025
venue: 2025 IEEE/CVF International Conference on Computer Vision (ICCV)
doi: 10.1109/iccv51701.2025.02180
arxiv_id: "2411.09219"
url: "https://openaccess.thecvf.com/content/ICCV2025/papers/Shi_Harnessing_Vision_Foundation_Models_for_High-Performance_Training-Free_Open_Vocabulary_Segmentation_ICCV_2025_paper.pdf"
code_url: "https://github.com/YuHengsss/Trident"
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
evidence_loc: WR-035 P40，网页端记录。选读表 1、3–5 与实现设置，CVF 正式论文 PDF
depth_gap: needs_code_check
---

# Harnessing Vision Foundation Models for High-Performance, Training-Free Open Vocabulary Segmentation

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
大图分窗处理导致像素预测退步

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
冻结三套模型，拼接特征后按 SAM 相关性聚合，用预测点框掩码精修

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
分辨率按库设定，多模型多窗推理，无同预算端到端速度复核

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
冻结三套模型，拼接特征后按 SAM 相关性聚合，用预测点框掩码精修

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/YuHengsss/Trident
VOC、Context 等八口径验证集，标签背景口径重复，预训练接触未知
表 1 固定 336 窗，短边 336→688 无背景 mIoU 79.7→70.0，表 3 同 Cos 34.1→40.6，未报区间

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P40，网页端记录。选读表 1、3–5 与实现设置，CVF 正式论文 PDF]
