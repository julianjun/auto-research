---
id: "CARD:he2022-masked-autoencoders-are-scalable"
title: Masked Autoencoders Are Scalable Vision Learners
authors: [Kaiming He, Xinlei Chen, Saining Xie, Yanghao Li, Piotr Dollar, Ross Girshick]
year: 2022
venue: 2022 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)
doi: 10.1109/cvpr52688.2022.01553
arxiv_id: "2111.06377"
url: "https://openaccess.thecvf.com/content/CVPR2022/html/He_Masked_Autoencoders_Are_Scalable_Vision_Learners_CVPR_2022_paper.html"
code_url: "https://github.com/facebookresearch/mae"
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
read_depth: full-text+code
evidence_loc: WR-035 P01，网页端记录。选读§4、图5/9、表1–3、脚注2，main 的 models_mae.py 中 forward_encoder 与 forward_decoder
depth_gap: null
---

# Masked Autoencoders Are Scalable Vision Learners

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
能更新一块时，线性筛选可能误淘汰较好的初始化

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
只编码可见块，解码补齐并重建像素，比较不同解冻深度

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
训练配方不同，不能等同无监督非线性读出

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
只编码可见块，解码补齐并重建像素，比较不同解冻深度

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/facebookresearch/mae
IN1K 训练图预训、目标有标签，验证分类，ViT-L/16 主消融800轮
图9 MAE/MoCo v3 线性73.5/77.6%，更新一块81.0/79.9%，无区间
WR-035 网页端报告所引代码或说明文件，未在本地复跑。选读§4、图5/9、表1–3、脚注2，main 的 models_mae.py 中 forward_encoder 与 forward_decoder

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text+code · 依据: WR-035 P01，网页端记录。选读§4、图5/9、表1–3、脚注2，main 的 models_mae.py 中 forward_encoder 与 forward_decoder]
