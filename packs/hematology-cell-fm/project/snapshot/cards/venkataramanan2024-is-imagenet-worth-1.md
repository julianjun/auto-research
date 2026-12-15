---
id: "CARD:venkataramanan2024-is-imagenet-worth-1"
title: Is ImageNet worth 1 video? Learning strong image encoders from 1 long unlabelled video
authors: [Shashank Venkataramanan, Mamshad Nayeem Rizve, Joao Carreira, Yuki Asano, Yannis Avrithis]
year: 2024
venue: ICLR
arxiv_id: "2310.08584"
url: "https://proceedings.iclr.cc/paper_files/paper/2024/hash/874cfcfdb9decc30f38edee5d0264153-Abstract-Conference.html"
code_url: "https://github.com/shashankvkt/DoRA_ICLR24"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: complete
created: "2026-12-16T01:17:40+08:00"
updated: "2026-12-16T01:17:40+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text+code
evidence_loc: "ICLR 2024 论文集摘要明确写出 DoRA。正文选读 arXiv:2310.08584 第 4、5.1–5.2 节、表 2 和附录 B.1。核对作者仓库 DoRA_ICLR24 的 README、main.py 和 utils.py。"
depth_gap: needs_fulltext
---

# Is ImageNet worth 1 video? Learning strong image encoders from 1 long unlabelled video

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
DoRA 从连续视频中发现并跟踪物体，用这些轨迹生成自蒸馏视图。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
连续视频中，对象轨迹带来的信息与随机遮挡产生的视图有什么区别？

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
DoRA 用多头注意力提取对象原型，通过交叉注意力跟踪对象。按轨迹生成掩膜视图，学生用对象视图匹配教师的全局表示，并保留局部裁剪损失。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
这些数字来自单段视频的消融。连续帧允许跟踪同一对象，互不关联的静态图像没有这一条件。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
将遮挡的生成方式和是否采用 Sinkhorn-Knopp 归一化分开比较，同时报告识别和定位结果。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/shashankvkt/DoRA_ICLR24
表 2c 在同一段 Walking Tours 威尼斯视频上预训练 ViT-S/16，随后冻结编码器，在 ImageNet-1k 做线性分类，在 Pascal VOC 2012 评估定位。
作者表 2c 报告，均使用 Sinkhorn-Knopp 时，随机遮挡和对象遮挡的 Top-1 准确率分别为 29.9% 和 44.5%，正确定位率分别为 46.7% 和 56.2%。
仓库 shashankvkt/DoRA_ICLR24 的 main.py 从教师取出注意力等信息并调用 utils.MOT。utils.py 中使用 SinkhornKnopp。仅查实现，未运行。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
研究对象是连续第一人称视频。此次按 ICLR 2024 与自蒸馏主题识别 DoRA。

## 笔记


[来源: 手动投喂 · 阅读深度: full-text+code · 依据: ICLR 2024 论文集摘要明确写出 DoRA。正文选读 arXiv:2310.08584 第 4、5.1–5.2 节、表 2 和附录 B.1。核对作者仓库 DoRA_ICLR24 的 README、main.py 和 utils.py。]
