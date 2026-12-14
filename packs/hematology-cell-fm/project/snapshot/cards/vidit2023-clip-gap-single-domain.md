---
id: "CARD:vidit2023-clip-gap-single-domain"
title: "CLIP the Gap: A Single Domain Generalization Approach for Object Detection"
authors: [Vidit Vidit, Martin Engilberge, Mathieu Salzmann]
year: 2023
venue: 2023 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)
doi: 10.1109/cvpr52729.2023.00314
arxiv_id: "2301.05499"
url: "https://openaccess.thecvf.com/content/CVPR2023/papers/Vidit_CLIP_the_Gap_A_Single_Domain_Generalization_Approach_for_Object_CVPR_2023_paper.pdf"
code_url: "https://github.com/vidit09/domaingen （README 的 Weights 链接）"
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
evidence_loc: "§§3–5、表1、6–7，补充表A.2，train.py 中 build_hooks、do_test"
depth_gap: null
---

# CLIP the Gap: A Single Domain Generalization Approach for Object Detection

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
单一晴天域训练，晴天验证选模，四天气只测。预知天气和时间是偏移因素

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
R101 Faster R-CNN 源微调，冻结文本，语义增强由15个时段及天气短语离线学习，推理关闭增强

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
未核执行时的配置、原始帧去重和训练方差，转引对照不能视为重训

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
R101 Faster R-CNN 源微调，冻结文本，语义增强由15个时段及天气短语离线学习，推理关闭增强

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/vidit09/domaingen （README 的 Weights 链接）
Diverse Weather 七类，晴天19395训练和8313验证。BDD100K 等来源混合，部分雨雾渲染，派生图交叉未知
表6 ImageNet 至 CLIP，夜晴、暮雨、夜雨、日雾为34.4/26.0/12.4/32.0至37.0/31.0/15.7/37.5

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-028 · 阅读深度: full-text+code · 依据: §§3–5、表1、6–7，补充表A.2，train.py 中 build_hooks、do_test]
