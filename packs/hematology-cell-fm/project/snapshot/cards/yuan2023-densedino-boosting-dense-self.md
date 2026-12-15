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
evidence_loc: "WR-036 #063，报告第 31 页。本地核对正文选段，表 1，DINO* 与 DenseDINO 的 300 轮结果。WR-043 本地核对。IJCAI 正文选读，§4.1–4.3、表 1–3、图 5。"
depth_gap: needs_fulltext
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
在视图重叠区域设置对应的参考点，同时优化整图与点级一致性。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
表 2 正文把 58.8 写成 58，按表列数值。裁剪尺度变化不等同于单独开关局部损失。 两个方法同轮次不保证等算力。表 2 为独立消融，不与表 1 混用。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
在视图重叠区域设置对应的参考点，同时优化整图与点级一致性。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
ImageNet 分类、Pascal VOC 线性分割，ViT-S/16。
表 1，300 轮 ViT-S/16 的 DINO* 和 DenseDINO 分类为 70.4、69.7，分割为 56.1、63.3。表 2 固定两张 224 和四张 96 视图，后四张从全局改为局部，DINO 分类 56.1 到 58.8，分割 42.6 到 39.7。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #063，报告第 31 页。本地核对正文选段，表 1，DINO* 与 DenseDINO 的 300 轮结果。WR-043 本地核对。IJCAI 正文选读，§4.1–4.3、表 1–3、图 5。]
