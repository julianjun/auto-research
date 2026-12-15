---
id: "CARD:lebailly2024-cribo-self-supervised-learning"
title: "CrIBo: Self-Supervised Learning via Cross-Image Object-Level Bootstrapping"
authors: [Tim Lebailly, Thomas Stegmüller, B. Bozorgtabar, J. Thiran, T. Tuytelaars]
year: 2024
venue: ICLR
doi: 10.48550/arxiv.2310.07855
arxiv_id: "2310.07855"
url: "https://proceedings.iclr.cc/paper_files/paper/2024/file/cc8c6b9d89f7a898a29f58869b238e46-Paper-Conference.pdf"
code_url: "https://github.com/tileb1/CrIBo"
tags: []
abstraction_tags: []
verified: verified
source: web WR-043
projects: [.]
status: draft
created: "2026-12-15T16:51:41+08:00"
updated: "2026-12-15T16:51:41+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: WR-043 本地核对。ICLR 正文选读，§3，表 1–5。
depth_gap: needs_code_check
---

# CrIBo: Self-Supervised Learning via Cross-Image Object-Level Bootstrapping

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
多目标图像中，跨图对象对应能否改善局部表征？

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
用跨视图联合聚类形成对象，结合记忆库做跨图对象自蒸馏，保留全图损失。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
多物体自然场景的对象匹配有收益，不能据此认定血涂片的对象能被可靠分开。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
用跨视图联合聚类形成对象，结合记忆库做跨图对象自蒸馏，保留全图损失。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/tileb1/CrIBo
COCO 和 ImageNet 预训练，分开报告密集检索、线性分割和全量微调。
表 2，COCO 预训练 300 轮 ViT-S/16 的 Pascal VOC 线性分割 mIoU，复现 DINO 为 43.9，CrIBo 为 61.0。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-043 · 阅读深度: full-text · 依据: WR-043 本地核对。ICLR 正文选读，§3，表 1–5。]
