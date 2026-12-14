---
id: "CARD:wei2024-stronger-fewer-superior-harnessing"
title: "Stronger, Fewer, & Superior: Harnessing Vision Foundation Models for Domain Generalized Semantic Segmentation"
authors: [Zhixiang Wei, Lin Chen, Yi Jin, Xiaoxiao Ma, Tianle Liu, Pengyang Ling, Ben Wang, Huaian Chen]
year: 2024
venue: 2024 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)
doi: 10.1109/cvpr52733.2024.02704
arxiv_id: "2312.04265"
url: "https://openaccess.thecvf.com/content/CVPR2024/papers/Wei_Stronger_Fewer__Superior_Harnessing_Vision_Foundation_Models_for_Domain_CVPR_2024_paper.pdf"
code_url: "https://github.com/w1oves/Rein"
tags: []
abstraction_tags: []
verified: verified
source: web WR-028
projects: [.]
status: draft
created: "2026-12-12T20:29:50+08:00"
updated: "2026-12-12T20:29:50+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text+code
evidence_loc: "§4.1–4.3，表1–9、图4，README与configs/dinov2_citys2acdc/rein_dinov2_mask2former_512x512_bs1x4.py的train_cfg及default_hooks"
depth_gap: null
---

# Stronger, Fewer, & Superior: Harnessing Vision Foundation Models for Domain Generalized Semantic Segmentation

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
作者称DGSS，源像素标注训练适配模块和解码器。没有点框条件。目标验证指标参与选方法。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
Mask2Former搭配CLIP、DINOv2、SAM等图像编码器，加入可训练token与掩膜查询连接。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
读取的是Cityscapes至ACDC配置，未核GTAV全部执行日志，仓库部分数字不同。未见主要外测种子方差。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
Mask2Former搭配CLIP、DINOv2、SAM等图像编码器，加入可训练token与掩膜查询连接。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/w1oves/Rein
GTAV单源及叠加Synthia、UrbanSyn到Cityscapes、BDD100K、Mapillary验证集。Cityscapes到真实ACDC与人工Cityscapes-C。上游近重复未知。
表2固定DINOv2-L由冻结到Rein三目标均值61.1至64.3。表5三合成源到C为78.4，加1/16的C标注后82.5。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-028 · 阅读深度: full-text+code · 依据: §4.1–4.3，表1–9、图4，README与configs/dinov2_citys2acdc/rein_dinov2_mask2former_512x512_bs1x4.py的train_cfg及default_hooks]
