---
id: "CARD:yun2022-patch-level-representation-learning"
title: Patch-Level Representation Learning for Self-Supervised Vision Transformers
authors: [Sukmin Yun, Hankook Lee, Jaehyung Kim, Jinwoo Shin]
year: 2022
venue: 2022 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)
doi: 10.1109/cvpr52688.2022.00817
arxiv_id: "2206.07990"
url: "https://openaccess.thecvf.com/content/CVPR2022/html/Yun_Patch-Level_Representation_Learning_for_Self-Supervised_Vision_Transformers_CVPR_2022_paper.html"
code_url: "https://github.com/alinlab/SelfPatch"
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
evidence_loc: WR-035 P06，网页端记录。选读图1、表1–4/6、补充A–E，官方 README 的预训练命令及权重表
depth_gap: null
---

# Patch-Level Representation Learning for Self-Supervised Vision Transformers

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
图块查询注意图同质，需确认是否影响稠密任务

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
相似邻块作正对，自适应聚合加局部监督，旧权重为对手

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
主表300对200轮，补表2双方标300轮。异常样本损害率未知

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
相似邻块作正对，自适应聚合加局部监督，旧权重为对手

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/alinlab/SelfPatch
IN1K 主训，消融用 COCO train2017 预训200轮，DAVIS 冻结传播
表4 小模型 DAVIS，基准55.1、邻域57.0、全图47.3 J&F，无区间
WR-035 网页端报告所引代码或说明文件，未在本地复跑。选读图1、表1–4/6、补充A–E，官方 README 的预训练命令及权重表

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text+code · 依据: WR-035 P06，网页端记录。选读图1、表1–4/6、补充A–E，官方 README 的预训练命令及权重表]
