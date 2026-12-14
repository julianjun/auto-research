---
id: "CARD:yuan2023-densedino-boosting-dense-self"
title: "DenseDINO: Boosting Dense Self-Supervised Learning with Token-Based Point-Level Consistency"
authors: [Yike Yuan, Xinghe Fu, Yunlong Yu, Xi Li]
year: 2023
venue: IJCAI
doi: 10.24963/ijcai.2023/188
url: "https://www.ijcai.org/proceedings/2023/188"
tags: []
abstraction_tags: []
verified: verified
source: web WR-036
projects: [.]
status: draft
created: "2026-12-13T18:33:02+08:00"
updated: "2026-12-13T18:33:02+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "WR-036 #063，报告第 31 页。本地核对正文选段，表 1，DINO* 与 DenseDINO 的 300 轮结果"
depth_gap: null
---

# DenseDINO: Boosting Dense Self-Supervised Learning with Token-Based Point-Level Consistency

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
通用视觉中的一致性问题。相关工作与比较对象包括 原始 DINO。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
用跨视图同一点的对应关系监督图块。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
7.2 个百分点以该文表 1 的 DINO* 为基准。800 轮 DINO 引用行的训练预算不同。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
用跨视图同一点的对应关系监督图块。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
ImageNet 分类、Pascal VOC 线性分割，ViT-S/16。
ViT-S/16 同训 300 轮，原作者复现的 DINO 与 DenseDINO 在 Pascal VOC 线性分割上的 mIoU 分别为 56.1% 和 63.3%，ImageNet 分类分别为 70.4% 和 69.7%。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #063，报告第 31 页。本地核对正文选段，表 1，DINO* 与 DenseDINO 的 300 轮结果]
