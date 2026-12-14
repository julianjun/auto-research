---
id: "CARD:parodi2026-zero-ablation-overstates-register"
title: Zero-Ablation Overstates Register Content Dependence in DINO Vision Transformers
authors: [Felipe Parodi, Jordan Matelsky, Melanie Segado]
year: 2026
venue: CVPR Workshops (HOW)
arxiv_id: "2604.14433"
url: "https://openaccess.thecvf.com/content/CVPR2026W/HOW/html/Parodi_Zero-Ablation_Overstates_Register_Content_Dependence_in_DINO_Vision_Transformers_CVPRW_2026_paper.html"
code_url: "https://huggingface.co/fparodi/zero-ablation-registers"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-13T12:14:08+08:00"
updated: "2026-12-13T12:14:08+08:00"
author: codex_coder
card_scope: algo_idea
read_depth: full-text
evidence_loc: "WR-035 P25，网页端正文选读， https://arxiv.org/html/2604.14433v1 §3 表1–4、6、9，对应正式 HOW 补表2、5。url 直指官方补充"
depth_gap: null
---

# Zero-Ablation Overstates Register Content Dependence in DINO Vision Transformers

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
置零失分可能夸大输入特有内容的重要性

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
逐层置零，换均值、匹配高斯或跨图交换。冻结模型测探针

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
近似保持统计量不等于删掉位置。网页端选读预印本与正式补充，本地另核 CVF 工作坊详情页。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
逐层置零，换均值、匹配高斯或跨图交换。冻结模型测探针

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P25，网页端正文选读， https://arxiv.org/html/2604.14433v1 §3 表1–4、6、9，对应正式 HOW 补表2、5。url 直指官方补充]
