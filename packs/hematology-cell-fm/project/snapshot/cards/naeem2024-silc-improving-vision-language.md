---
id: "CARD:naeem2024-silc-improving-vision-language"
title: "SILC: Improving Vision Language Pretraining with Self-distillation"
authors: [Muhammad Ferjad Naeem, Yongqin Xian, Xiaohua Zhai, Lukas Hoyer, Luc Van Gool, Federico Tombari]
year: 2024
venue: ECCV
doi: 10.1007/978-3-031-72664-4_3
arxiv_id: "2310.13355"
url: "https://link.springer.com/chapter/10.1007/978-3-031-72664-4_3"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: complete
created: "2026-12-16T01:16:47+08:00"
updated: "2026-12-16T01:16:47+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "ECCV 2024 论文集及官方海报 2257。正文选读 arXiv:2310.13355v2 第 3.2、4.1、4.3、4.7 节与表 6。"
depth_gap: needs_fulltext
---

# SILC: Improving Vision Language Pretraining with Self-distillation

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
图文预训练加入局部视图的自蒸馏后，分类、检索和分割各有什么变化？

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
额外裁剪视图和教师权重的滑动平均能否解释局部自蒸馏带来的变化？

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
保留整图与文本的对比学习目标。教师看全局裁剪，学生看局部裁剪，学生预测教师经中心化和温度调整的分布。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
表 6 为逐项叠加的消融，不能据此分离所有组件之间的交互。第 4.1 节提到通用代码库 big_vision，未据此认定有完整的 SILC 训练发布。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
在相同训练样本曝光量下逐项加入额外视图、权重滑动平均和局部到全局的自蒸馏，分别检查整图与分割指标。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
none
WebLI 图文配对数据。第 4.7 节按累计看到 50 亿个训练样本对齐各项消融，包含重复曝光。
作者表 6 报告，CLIP、加入额外视图、再加滑动平均、最后加自蒸馏四行的 COCO-Stuff 零样本分割 mIoU 依次为 12.9、13.0、13.3、15.3。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
比较的是通用图文预训练中的局部信息，使用自然图像和配对文本。

## 笔记


[来源: 手动投喂 · 阅读深度: full-text · 依据: ECCV 2024 论文集及官方海报 2257。正文选读 arXiv:2310.13355v2 第 3.2、4.1、4.3、4.7 节与表 6。]
