---
id: "CARD:karasikov2025-training-state-art-pathology"
title: Training state-of-the-art pathology foundation models with orders of magnitude less data
authors:
- Mikhail Karasikov
- Joost van Doorn
- Nicolas Känzig
- Melis Erdal Cesur
- Hugo Mark Horlings
- Robert Berke
- Fei Tang
- Sebastian Otálora
year: 2025
venue: MICCAI
doi: 10.1007/978-3-032-04984-1_55
url: "https://papers.miccai.org/miccai-2025/0947-Paper4651.html"
tags: []
abstraction_tags: []
verified: verified
source: web WR-036
projects: [.]
status: draft
created: "2026-12-13T18:32:35+08:00"
updated: "2026-12-13T18:32:35+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "WR-036 #012，报告第 8、21 页。本地核对正文选段，表 2、3，消融实验"
depth_gap: null
---

# Training state-of-the-art pathology foundation models with orders of magnitude less data

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
病理中的训练稳定性问题。相关工作与比较对象包括 DINOv2、Virchow2、UNI-2。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
对照数据过滤、正则和高分辨率后训练。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
高分辨率版增加了训练步数，测试分辨率也改变。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
对照数据过滤、正则和高分辨率后训练。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
病理切片，Midnight-92k 与 92k/392。
原 KoLeo 且无 HSV 过滤时小模型不收敛。92k 版高分辨率后训练后，总均分 0.767→0.778，MoNuSAC Dice 0.656→0.708，HEST 相关却从 0.425 降至 0.415。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
病理切片，Midnight-92k 与 92k/392。

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #012，报告第 8、21 页。本地核对正文选段，表 2、3，消融实验]
