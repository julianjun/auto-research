---
id: "CARD:huang2024-enhancing-representation-radiography-r"
title: "Enhancing representation in radiography-reports foundation model: a granular alignment algorithm using masked contrastive learning"
authors:
- Weijian Huang
- Cheng Li
- Hong-Yu Zhou
- Hao Yang
- Jiarun Liu
- Yong Liang
- Hairong Zheng
- Shaoting Zhang
year: 2024
venue: Nature Communications
doi: 10.1038/s41467-024-51749-0
arxiv_id: "2309.05904"
url: "https://doi.org/10.1038/s41467-024-51749-0"
code_url: "https://github.com/SZUHvern/MaCo"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-13T12:13:57+08:00"
updated: "2026-12-13T12:13:57+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text+code
evidence_loc: WR-035 P78，网页端正文选读，表 6–7、Datasets、Implementation details。Phrase Grounding.py 的相似度映射和 iou、cnr 输出
depth_gap: needs_fulltext
---

# Enhancing representation in radiography-reports foundation model: a granular alignment algorithm using masked contrastive learning

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
放射短语与图像块对齐，区域对比和重合度排序分离

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
ViT-B/16 与 BERT，重建加图文对比，按相关性加权可见区域

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
不清楚逐项是否复跑对手。预训练图像接触不等同使用标注框

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
ViT-B/16 与 BERT，重建加图文对比，按相关性加权可见区域

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/SZUHvern/MaCo
全部成对 MIMIC-CXR v2，包括侧位。MS-CXR 源自其中，无法认定预训练未见
表 6 对全局 BioViL，CNR 1.144/1.027、mIoU 25.5%/26.6%。表 7 自身加权 mIoU 21.2%→25.5%，无种子区间
网页报告记录的查读位置，未本地复跑。选读表 6–7、Datasets、Implementation details。Phrase Grounding.py 的相似度映射和 iou、cnr 输出

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
全部成对 MIMIC-CXR v2，包括侧位。MS-CXR 源自其中，无法认定预训练未见

## 笔记


[来源: WR-035 · 阅读深度: full-text+code · 依据: WR-035 P78，网页端正文选读，表 6–7、Datasets、Implementation details。Phrase Grounding.py 的相似度映射和 iou、cnr 输出]
