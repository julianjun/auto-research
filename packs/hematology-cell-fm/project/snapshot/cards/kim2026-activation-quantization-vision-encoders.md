---
id: "CARD:kim2026-activation-quantization-vision-encoders"
title: Activation Quantization of Vision Encoders Needs Prefixing Registers
authors: [Seunghyeon Kim, Taesun Yeom, Jinho Kim, Wonpyo Park, Kyuyeun Kim, Jaeho Lee]
year: 2026
venue: Computer Vision – ECCV 2026
doi: 10.1007/978-3-032-37520-9_2
arxiv_id: "2510.04547"
url: "https://link.springer.com/chapter/10.1007/978-3-032-37520-9_2"
code_url: "https://github.com/spbob0418/RegCache"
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
evidence_loc: WR-035 P36，网页端记录。ECCV 录用清单与正式章。选读作者 v5 §3–4 图3 表2、6、8，附表13–15、17
depth_gap: needs_code_check
---

# Activation Quantization of Vision Encoders Needs Prefixing Registers

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
部署低位宽编码器，原分类可能失效

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
冻结编码器，缓存极端 token 的键值前缀并删去剩余异常

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
v1 于 2025-10-06 公开，v5 于 2026-07-08 更新，2026-10-02 正式上线。低精度的损害不能外推到全精度定位

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
冻结编码器，缓存极端 token 的键值前缀并删去剩余异常

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/spbob0418/RegCache
ImageNet-1k 训练集五万参考图，选择时看训练分类，测试分类及另测检索。上游接触未知
表8 朴素八位 SigLIP2-B/16 26.04，前缀 23.82，删 69.06，合 72.35%，未见配对区间

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P36，网页端记录。ECCV 录用清单与正式章。选读作者 v5 §3–4 图3 表2、6、8，附表13–15、17]
