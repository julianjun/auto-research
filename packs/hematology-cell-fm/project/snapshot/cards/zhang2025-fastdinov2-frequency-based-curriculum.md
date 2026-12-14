---
id: "CARD:zhang2025-fastdinov2-frequency-based-curriculum"
title: "FastDINOv2: Frequency Based Curriculum Learning Improves Robustness and Training Speed"
authors: [Jiaqi Zhang, Juntuo Wang, Zhixin Sun, John Zou, Randall Balestriero]
year: 2025
venue: NeurIPS
doi: 10.52202/085713-1147
arxiv_id: "2507.03779"
url: "https://proceedings.neurips.cc/paper_files/paper/2025/hash/30ef7106aa507365d26fa42c5b7143c3-Abstract-Conference.html"
code_url: "https://github.com/KevinZ0217/fast_dinov2"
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
evidence_loc: WR-035 P19，网页端记录。选读表1–2、6–7、§4与 checklist 误差条答复
depth_gap: needs_code_check
---

# FastDINOv2: Frequency Based Curriculum Learning Improves Robustness and Training Speed

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
有限硬件下能否缩短训练且保留干净和腐蚀准确率

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
前150轮低分辨率、50轮全尺寸，结合高斯噪声处理，重训 ViT-B/16

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
小规模分割不能证明大版保留，未做等效检验

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
前150轮低分辨率、50轮全尺寸，结合高斯噪声处理，重训 ViT-B/16

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/KevinZ0217/fast_dinov2
IN1K 训练与验证，ImageNet-C 派生腐蚀，另有 IN100 小实验
表1 16.64→10.32 L40S天，线性77.8→76.2%，腐蚀错误56.5→56.7%，大实验无误差条

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P19，网页端记录。选读表1–2、6–7、§4与 checklist 误差条答复]
