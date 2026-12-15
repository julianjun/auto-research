---
id: "CARD:chen2026-beyond-vit-tokens-masked"
title: "Beyond ViT Tokens: Masked-Diffusion Pretrained Convolutional Pathology Foundation Model for Cell-Level Dense Prediction"
authors:
- Weiming Chen
- Xitong Ling
- Zhenyang Cai
- Xidong Wang
- Jiawen Li
- Tian Guan
- Benyou Wang
- Yonghong He
year: 2026
venue: NeurIPS
url: "https://neurips.cc/virtual/2026/poster/148943"
code_url: "https://github.com/M4A1TasteGood/ConvNeXt-Masked-Diffusion"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-15T21:28:55+08:00"
updated: "2026-12-15T21:28:55+08:00"
author: codex_coder
card_scope: algo_full
read_depth: abstract-only
evidence_loc: "NeurIPS 2026 · 常规主轨（Main） · NeurIPS 官方日程书目与摘要。中文摘记来自 CellPapers2026.html #013 · 细胞与细胞核分割 · 细胞级密集预测 · CMD，未经全文核对。"
depth_gap: needs_fulltext
---

# Beyond ViT Tokens: Masked-Diffusion Pretrained Convolutional Pathology Foundation Model for Cell-Level Dense Prediction

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
【导读摘录】病理图块级预训练与像素级预测需要的细粒度结构有差距，密集标注又昂贵。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
【导读摘录】用掩码扩散任务预训练卷积骨干，将局部空间细节保留到下游密集预测中。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
（待填写）

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
【导读摘录】用掩码扩散任务预训练卷积骨干，将局部空间细节保留到下游密集预测中。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/M4A1TasteGood/ConvNeXt-Masked-Diffusion
链接来自论文页，未核查实现。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
（待填写）

## 笔记


[来源: 手动投喂 · 阅读深度: abstract-only · 依据: NeurIPS 2026 · 常规主轨（Main） · NeurIPS 官方日程书目与摘要。中文摘记来自 CellPapers2026.html #013 · 细胞与细胞核分割 · 细胞级密集预测 · CMD，未经全文核对。]
