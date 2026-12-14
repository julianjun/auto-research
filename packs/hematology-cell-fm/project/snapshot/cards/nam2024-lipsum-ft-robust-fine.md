---
id: "CARD:nam2024-lipsum-ft-robust-fine"
title: "Lipsum-FT: Robust Fine-Tuning of Zero-Shot Models Using Random Text Guidance"
authors: [Giung Nam, Byeongho Heo, Juho Lee]
year: 2024
venue: ICLR
arxiv_id: "2404.00860"
url: "https://proceedings.iclr.cc/paper_files/paper/2024/hash/5a6e712ca15732a17039f428a4816809-Abstract-Conference.html"
code_url: "https://github.com/cs-giung/lipsum-ft"
tags: []
abstraction_tags: []
verified: verified
source: web WR-035
projects: [.]
status: draft
created: "2026-12-13T12:14:37+08:00"
updated: "2026-12-13T12:14:37+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: WR-035 P38，网页端记录。选读 §4.1、式 7–8、表 1 和 11、附录 B.1 表 4 与图 11–12，另对 OpenReview 版
depth_gap: needs_code_check
---

# Lipsum-FT: Robust Fine-Tuning of Zero-Shot Models Using Random Text Guidance

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
有类名文本时，预训练模型换头会同时影响本域与偏移表现

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
比较全零头、线性头、文本头，用随机词序列约束更新前后的图文打分

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
共同学习率不等于分别充分调参，未验证在线更新场景

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
比较全零头、线性头、文本头，用随机词序列约束更新前后的图文打分

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/cs-giung/lipsum-ft
CLIP B/32、B/16、L/14，DomainNet、ImageNet 各四个偏移，另 CUB 150/50 类，预训练重叠未知
附录表 4b，B/16 三头偏移准确率均值 55.6/53.3/57.1%，无平均值区间。表 11 CUB 未见类 FT 33.6±0.8、加约束 48.5±0.5%，三次标准差

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P38，网页端记录。选读 §4.1、式 7–8、表 1 和 11、附录 B.1 表 4 与图 11–12，另对 OpenReview 版]
