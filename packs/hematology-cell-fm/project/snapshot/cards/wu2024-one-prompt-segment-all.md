---
id: "CARD:wu2024-one-prompt-segment-all"
title: One-Prompt to Segment All Medical Images
authors: [Junde Wu, Min Xu]
year: 2024
venue: 2024 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)
doi: 10.1109/cvpr52733.2024.01074
arxiv_id: "2305.10300"
url: "https://openaccess.thecvf.com/content/CVPR2024/papers/Wu_One-Prompt_to_Segment_All_Medical_Images_CVPR_2024_paper.pdf"
code_url: "https://github.com/ImprintLab/one-prompt"
tags: []
abstraction_tags: []
verified: verified
source: web WR-027
projects: [.]
status: draft
created: "2026-12-12T20:29:50+08:00"
updated: "2026-12-12T20:29:50+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "§§4.1–4.5，图3–4、7–8，表1，官方README"
depth_gap: needs_code_check
---

# One-Prompt to Segment All Medical Images

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
64个医学数据集训练，14任务留出，自动模式评11库

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
共享编码器融合模板、查询及提示，自动模式在模板铺前景点阵

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
任务未对齐，不能当作同任务源库到目标库的权重消融

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
共享编码器融合模板、查询及提示，自动模式在模板铺前景点阵

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/ImprintLab/one-prompt
血细胞来自Zheng等的WBC，具体子集与去重未核实
表1自动模式WBC Dice百分数One-Prompt 72.5、MedSAM 67.8、SAM-Med2D 52.6、TransUNet 49.1

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
血细胞来自Zheng等的WBC，具体子集与去重未核实

## 笔记


[来源: WR-027 · 阅读深度: full-text · 依据: §§4.1–4.5，图3–4、7–8，表1，官方README]
