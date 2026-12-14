---
id: "CARD:saha2023-edaps-enhanced-domain-adaptive"
title: "EDAPS: Enhanced Domain-Adaptive Panoptic Segmentation"
authors: [Suman Saha, Lukas Hoyer, Anton Obukhov, Dengxin Dai, Luc Van Gool]
year: 2023
venue: 2023 IEEE/CVF International Conference on Computer Vision (ICCV)
doi: 10.1109/iccv51070.2023.01762
arxiv_id: "2304.14291"
url: "https://openaccess.thecvf.com/content/ICCV2023/papers/Saha_EDAPS_Enhanced_Domain-Adaptive_Panoptic_Segmentation_ICCV_2023_paper.pdf"
code_url: "https://github.com/susaha/edaps"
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
read_depth: full-text
evidence_loc: "§4，表1、6、8"
depth_gap: needs_code_check
---

# EDAPS: Enhanced Domain-Adaptive Panoptic Segmentation

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
SYNTHIA有标注，Cityscapes训练集无标签适应，验证集评测

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
MiT-B5共享编码器，实例和语义分头，加自训练、平均教师、特征距离和稀有类采样

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
源行的开发和挑轮日志未证，仅作适应的同表对照。mAP阈值实现未独立验证

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
MiT-B5共享编码器，实例和语义分头，加自训练、平均教师、特征距离和稀有类采样

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/susaha/edaps
9400合成图，2975真实训练、500验证图，16类交集含6个可数类
源对照实例22.0到34.4，语义33.0到57.5，全景21.6到41.2

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-028 · 阅读深度: full-text · 依据: §4，表1、6、8]
