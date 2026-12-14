---
id: "CARD:guo2025-dinomaly-less-is-more"
title: "Dinomaly: The Less Is More Philosophy in Multi-Class Unsupervised Anomaly Detection"
authors: [Jia Guo, Shuai Lu, Weihang Zhang, Fang Chen, Huiqi Li, Hongen Liao]
year: 2025
venue: CVPR
doi: 10.1109/cvpr52734.2025.01900
arxiv_id: "2405.14325"
url: "https://openaccess.thecvf.com/content/CVPR2025/html/Guo_Dinomaly_The_Less_Is_More_Philosophy_in_Multi-Class_Unsupervised_Anomaly_CVPR_2025_paper.html"
tags: []
abstraction_tags: []
verified: verified
source: web WR-036
projects: [.]
status: draft
created: "2026-12-13T18:32:37+08:00"
updated: "2026-12-13T18:32:37+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "WR-036 #076，报告第 34 页。网页端正文选读，引言、组件实验"
depth_gap: needs_fulltext
---

# Dinomaly: The Less Is More Philosophy in Multi-Class Unsupervised Anomaly Detection

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
工业异常中的捷径问题。相关工作与比较对象包括 DINOv2 等编码器和多类重建检测。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
比较噪声瓶颈、注意力及重建损失。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
主要检验下游重建流程。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
比较噪声瓶颈、注意力及重建损失。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
多类无监督异常检测。
重建器若对正常与异常都能近似复制，误差就失去区分度。考察噪声瓶颈、注意力、损失与编码器组件。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #076，报告第 34 页。网页端正文选读，引言、组件实验]
