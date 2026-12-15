---
id: "CARD:li2026-stain-aware-domain-alignment"
title: Stain-aware domain alignment for imbalance blood cell classification
authors: [Yongcheng Li, Lingcong Cai, Ying Lu, Xiao Han, Ma Li, Wenxing Lai, Xiangzhong Zhang, Xiaomao Fan]
year: 2026
venue: Information Fusion
doi: 10.1016/j.inffus.2026.104166
arxiv_id: "2412.02976"
url: "https://doi.org/10.1016/j.inffus.2026.104166"
code_url: "https://github.com/AnoK3111/SADA"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: complete
created: "2026-12-16T01:16:57+08:00"
updated: "2026-12-16T01:16:57+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text+code
evidence_loc: "Information Fusion 2026 正式书目和署名据 Crossref，DOI 10.1016/j.inffus.2026.104166。正文选读仅据 arXiv:2412.02976v1 第 III、IV-A、IV-B、IV-E 节与表 I–III。核对 AnoK3111/SADA 的 README 和 train_all.py。"
depth_gap: needs_fulltext
---

# Stain-aware domain alignment for imbalance blood cell classification

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
SADA 研究白细胞五分类中同时存在的跨库染色差异与类别不平衡。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
染色条件和类别频率同时变化时，按全部样本计算的分数与按类别等权计算的分数是否一致？

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
预印本中的 SADA 分两阶段。先用来源域染色变化生成同图的不同版本，对齐对应空间位置并学习跨域的同类特征，再单独训练分类器。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
预印本比期刊书目多列一位作者。未逐表核对期刊终稿，数字只归于预印本。私有外测结果与四库留出结果分开记录。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
在逐库留出的同一五分类任务上，同时记录微平均和宏平均 F1。表 III 另列去掉局部对齐约束的对照。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/AnoK3111/SADA
预印本使用 Acevedo-20、Raabin-WBC、LDWBC 和 Zheng-18，每次留一个库测试，在其他三个库训练。另用四个公开库训练后在私有 SYSU3H 测试。
预印本表 I 报告，ResNet-50 在四个公开库上的平均微平均 F1 为 84.4%，宏平均 F1 为 68.6%。表 III 去掉局部对齐后的宏平均 F1 为 68.2%。
作者仓库 README 列出四个公开库。train_all.py 默认算法为 SADA，未指定测试域时依次留出每个域。仅查入口，未运行。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
五类为中性粒、嗜酸、嗜碱、单核和淋巴细胞。留出单位是数据集，患者隔离情况未核实。

## 笔记


[来源: 手动投喂 · 阅读深度: full-text+code · 依据: Information Fusion 2026 正式书目和署名据 Crossref，DOI 10.1016/j.inffus.2026.104166。正文选读仅据 arXiv:2412.02976v1 第 III、IV-A、IV-B、IV-E 节与表 I–III。核对 AnoK3111/SADA 的 README 和 train_all.py。]
