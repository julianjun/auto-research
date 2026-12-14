---
id: "CARD:walmer2023-teaching-matters-investigating-role"
title: "Teaching Matters: Investigating the Role of Supervision in Vision Transformers"
authors: [Matthew Walmer, Saksham Suri, Kamal Gupta, Abhinav Shrivastava]
year: 2023
venue: 2023 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)
doi: 10.1109/cvpr52729.2023.00723
arxiv_id: "2212.03862"
url: "https://openaccess.thecvf.com/content/CVPR2023/html/Walmer_Teaching_Matters_Investigating_the_Role_of_Supervision_in_Vision_Transformers_CVPR_2023_paper.html"
code_url: "https://github.com/wmalmer-umd/vit_analysis"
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
evidence_loc: WR-035 P10，网页端记录。选读§4–6、表1、图9–10、补表4–5
depth_gap: needs_code_check
---

# Teaching Matters: Investigating the Role of Supervision in Vision Transformers

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
冻结读取哪一层会改变任务排名

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
逐层取 CLS 或空间特征，局部任务使用稠密提取

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
各任务峰值含选层优势，非等算力预训练

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
逐层取 CLS 或空间特征，局部任务使用稠密提取

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/wmalmer-umd/vit_analysis
公开 ViT-B/16，IN1K 20-NN、ROxford5k、DAVIS 首帧传播、SPair-71k 配对关键点，预训接触不同
表1 DAVIS MoCo v3 0.61第11层，MAE 0.54第12层，SPair CLIP 30.70第8层，未给区间

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P10，网页端记录。选读§4–6、表1、图9–10、补表4–5]
