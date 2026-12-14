---
id: "CARD:lv2026-kongnet-multi-headed-deep"
title: "KongNet: A multi-headed deep learning model for detection and classification of nuclei in histopathology images"
authors:
- Jiaqi Lv
- Esha Sadia Nasir
- Kesi Xu
- Mostafa Jahanifar
- Brinder Singh Chohan
- Behnaz Elhaminia
- Shan E Ahmed Raza
year: 2026
venue: Medical Image Analysis
doi: 10.1016/j.media.2026.104233
url: "https://doi.org/10.1016/j.media.2026.104233"
code_url: "https://github.com/Jiaqi-Lv/KongNet_Inference_Main 和 https://huggingface.co/TIACentre/KongNet_pretrained_weights"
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
evidence_loc: "§§3.1.5、3.4、3.6、4.5，表7，inference_MIDOG.py 入口及权重清单"
depth_gap: null
---

# KongNet: A multi-headed deep learning model for detection and classification of nuclei in histopathology images

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
中心定位，内部验证，外部决赛盲测。其余任务不并入

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
常规 ImageNet EfficientNetV2-L 全量训练，KongNet-Det 只预测中心，不需辅助轮廓任务

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
入口脚本与赛时完整容器的等同性未核，自动标签上游重叠未知

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
常规 ImageNet EfficientNetV2-L 全量训练，KongNet-Det 只预测中心，不需辅助轮廓任务

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/Jiaqi-Lv/KongNet_Inference_Main 和 https://huggingface.co/TIACentre/KongNet_pretrained_weights
MIDOG++ 随机留10%病例，余下按组织五折，加 CMC、CCMCT、TCGA 伪标签。外部 MIDOG 25 病例数按主办方计
表7 决赛 F1 .7400、P .7775、R .7059，预赛 .8147 属不同数据

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
MIDOG++ 随机留10%病例，余下按组织五折，加 CMC、CCMCT、TCGA 伪标签。外部 MIDOG 25 病例数按主办方计

## 笔记


[来源: WR-028 · 阅读深度: full-text+code · 依据: §§3.1.5、3.4、3.6、4.5，表7，inference_MIDOG.py 入口及权重清单]
