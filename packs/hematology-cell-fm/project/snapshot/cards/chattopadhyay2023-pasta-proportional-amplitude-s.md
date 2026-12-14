---
id: "CARD:chattopadhyay2023-pasta-proportional-amplitude-s"
title: "PASTA: Proportional Amplitude Spectrum Training Augmentation for Syn-to-Real Domain Generalization"
authors: [Prithvijit Chattopadhyay, Kartik Sarangmath, Vivek Vijaykumar, Judy Hoffman]
year: 2023
venue: 2023 IEEE/CVF International Conference on Computer Vision (ICCV)
doi: 10.1109/iccv51070.2023.01767
arxiv_id: "2212.00979"
url: "https://openaccess.thecvf.com/content/ICCV2023/papers/Chattopadhyay_PASTA_Proportional_Amplitude_Spectrum_Training_Augmentation_for_Syn-to-Real_Domain_Generalization_ICCV_2023_paper.pdf"
code_url: "https://github.com/prithv1/PASTA"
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
evidence_loc: "§4–5，表1–6及8、图4，附录A.1表1，仓库Experiments"
depth_gap: needs_code_check
---

# PASTA: Proportional Amplitude Spectrum Training Augmentation for Syn-to-Real Domain Generalization

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
三个合成到真实场景，分割、检测、分类分别按域内验证或末轮选取，无目标梯度训练。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
在源图傅里叶幅度谱上对不同频率施加不等强度随机扰动，后接通用增强。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
部分基线来自其他论文，表1 RandAug均值与三域算术平均不合。各任务训练数据不同。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
在源图傅里叶幅度谱上对不同频率施加不等强度随机扰动，后接通用增强。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/prithv1/PASTA
GTAV训练子集到C、BDD、Mapillary验证集。Sim10K全量到C的car。VisDA-C合成部分九一分训验，真实部分评12类。预训练与目标重复未知。
表1 R50的G到C、BDD、M为44.12、40.19、47.11 mIoU，三种子均43.81±0.74。表3相同增强下监督与DINO为58.08及63.55类均衡准确率。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-028 · 阅读深度: full-text · 依据: §4–5，表1–6及8、图4，附录A.1表1，仓库Experiments]
