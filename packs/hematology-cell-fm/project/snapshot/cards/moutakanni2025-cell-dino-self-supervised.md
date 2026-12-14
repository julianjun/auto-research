---
id: "CARD:moutakanni2025-cell-dino-self-supervised"
title: "Cell-DINO: Self-supervised image-based embeddings for cell fluorescent microscopy"
authors:
- Théo Moutakanni
- Camille Couprie
- Seungeun Yi
- Michael Doron
- Zitong S. Chen
- Nikita Moshkov
- Elouan Gardes
- Mathilde Caron
year: 2025
venue: PLOS Computational Biology
doi: 10.1371/journal.pcbi.1013828
url: "https://doi.org/10.1371/journal.pcbi.1013828"
code_url: "https://github.com/facebookresearch/dinov2/blob/main/docs/README_CELL_DINO.md"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-13T12:13:18+08:00"
updated: "2026-12-13T12:13:18+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text+code
evidence_loc: WR-035 P63，网页端正文选读，图 7、表 3–4、Cell Painting evaluation protocol。作者 README_CELL_DINO.md 的 HPAone 训练与线性评测命令
depth_gap: needs_fulltext
---

# Cell-DINO: Self-supervised image-based embeddings for cell fluorescent microscopy

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
从单细胞荧光表征预测化合物作用机制

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
Cell Painting 使用 ViT-S/8 丢弃局部裁剪，保留教师，按视野孔处理汇总，比较有无孔级白化

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
十次实验非十项独立研究。未核 LINCS 逐折去重。2025-12-29 正式上线

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
Cell Painting 使用 ViT-S/8 丢弃局部裁剪，保留教师，按视野孔处理汇总，比较有无孔级白化

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/facebookresearch/dinov2/blob/main/docs/README_CELL_DINO.md
HPA 与 Cell Painting 分开训练，后者用五项研究子集，LINCS 1,571 种药物的最高浓度及阴性对照，身份重叠未逐项核实
表 4 十次实验，PR-AUC 原表尺度有无校正 7.67±0.29 对 5.48±0.33，CP-CNN 7.32±0.21 对 5.54±0.17
网页报告记录的查读位置，未本地复跑。选读图 7、表 3–4、Cell Painting evaluation protocol。作者 README_CELL_DINO.md 的 HPAone 训练与线性评测命令

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
HPA 与 Cell Painting 分开训练，后者用五项研究子集，LINCS 1,571 种药物的最高浓度及阴性对照，身份重叠未逐项核实

## 笔记


[来源: WR-035 · 阅读深度: full-text+code · 依据: WR-035 P63，网页端正文选读，图 7、表 3–4、Cell Painting evaluation protocol。作者 README_CELL_DINO.md 的 HPAone 训练与线性评测命令]
