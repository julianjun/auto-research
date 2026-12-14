---
id: "CARD:fuller2023-croma-remote-sensing-representations"
title: "CROMA: Remote Sensing Representations with Contrastive Radar-Optical Masked Autoencoders"
authors: [Anthony Fuller, Koreen Millard, James Green]
year: 2023
venue: Advances in Neural Information Processing Systems 36
doi: 10.52202/075280-0241
arxiv_id: "2311.00566"
url: "https://proceedings.neurips.cc/paper_files/paper/2023/hash/11822e84689e631615199db3b75cd0e4-Abstract-Conference.html"
code_url: "https://github.com/antofuller/CROMA"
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
evidence_loc: WR-035 P47，网页端记录。选读 §4 表 3–4、附录，main 的 use_croma.py 中 PretrainedCROMA 的 modality 和 forward 返回，以及 pretrain_croma.py 两路重建和 logits 计算
depth_gap: null
---

# CROMA: Remote Sensing Representations with Contrastive Radar-Optical Masked Autoencoders

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
地表覆盖分割要决定是否接入配准雷达

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
跨模态对比加掩码重建，冻结后拼接两路及联合表示再线性读出

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
额外波段和读出宽度一起变化，未隔离目标贡献

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
跨模态对比加掩码重建，冻结后拼接两路及联合表示再线性读出

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/antofuller/CROMA
SSL4EO 约百万对，DFC2020 训练 46152 验证 8874，96² 裁块，地理重叠未知
表 3–4 DFC2020 ViT-B 光学 46.67、联合 51.58 mIoU，未见差异区间
WR-035 网页端报告所引代码或说明文件，未在本地复跑。选读 §4 表 3–4、附录，main 的 use_croma.py 中 PretrainedCROMA 的 modality 和 forward 返回，以及 pretrain_croma.py 两路重建和 logits 计算

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text+code · 依据: WR-035 P47，网页端记录。选读 §4 表 3–4、附录，main 的 use_croma.py 中 PretrainedCROMA 的 modality 和 forward 返回，以及 pretrain_croma.py 两路重建和 logits 计算]
