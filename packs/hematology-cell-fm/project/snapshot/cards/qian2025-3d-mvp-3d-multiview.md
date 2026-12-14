---
id: "CARD:qian2025-3d-mvp-3d-multiview"
title: "3D-MVP: 3D Multiview Pretraining for Manipulation"
authors: [Shengyi Qian, Kaichun Mo, Valts Blukis, David F. Fouhey, Dieter Fox, Ankit Goyal]
year: 2025
venue: 2025 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)
doi: 10.1109/cvpr52734.2025.02098
url: "https://openaccess.thecvf.com/content/CVPR2025/papers/Qian_3D-MVP_3D_Multiview_Pretraining_for_Manipulation_CVPR_2025_paper.pdf"
code_url: "https://jasonqsy.github.io/3DMVP"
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
read_depth: full-text
evidence_loc: WR-035 P53，网页端记录。选读 §4、表 1–2，CVF 正式论文 PDF
depth_gap: needs_code_check
---

# 3D-MVP: 3D Multiview Pretraining for Manipulation

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
多视点 RGB-D 输入，预测抓手动作

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
拆分编码与动作解码，遮 RGB 或全部通道预训练，再调策略

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
仿真成功率不能推到实机和未见物体，差值可靠性未知

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
拆分编码与动作解码，遮 RGB 或全部通道预训练，再调策略

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://jasonqsy.github.io/3DMVP
Objaverse、3D-FRONT 或 RLBench 预训练，RLBench 18 项、四台无噪相机，非实机
表 2 无预训练 62.9、Objaverse 全量遮 RGB 67.6、遮全通道 64.4%，未列区间

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P53，网页端记录。选读 §4、表 1–2，CVF 正式论文 PDF]
