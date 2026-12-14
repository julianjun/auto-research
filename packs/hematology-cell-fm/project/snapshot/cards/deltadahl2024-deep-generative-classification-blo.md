---
id: "CARD:deltadahl2024-deep-generative-classification-blo"
title: Deep Generative Classification of Blood Cell Morphology
authors:
- Simon Deltadahl
- Julian Gilbey
- Christine Van Laer
- Nancy Boeckx
- Mathie Leers
- Tanya Freeman
- Laura Aiken
- Timothy Farren
year: 2025
venue: Nature Machine Intelligence
doi: 10.1038/s42256-025-01122-7
arxiv_id: "2408.08982"
url: "https://doi.org/10.1038/s42256-025-01122-7"
code_url: "https://github.com/CambridgeCIA/CytoDiffusion"
tags: [baseline, same-track]
abstraction_tags: []
verified: verified
source: web WR-001
projects: [.]
status: complete
created: "2026-12-11T22:34:19+08:00"
updated: "2026-12-11T22:36:55+08:00"
author: codex_coder
evidence: full-text｜正文选读，摘要、主要结果、讨论、Methods 中模型训练与 Domain shift、扩展数据表1和数据代码声明，未通读正文与补充。 代码按期刊网页与 GitHub 核实，另见 Zenodo 10.5281/zenodo.14825813。
bibliography_evidence: ["https://doi.org/10.1038/s42256-025-01122-7"]
card_scope: algo_full
read_depth: full-text
evidence_loc: full-text｜正文选读，摘要、主要结果、讨论、Methods 中模型训练与 Domain shift、扩展数据表1和数据代码声明，未通读正文与补充。 代码按期刊网页与 GitHub 核实，另见 Zenodo 10.5281/zenodo.14825813。
depth_gap: needs_code_check
---

# Deep generative classification of blood cell morphology

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
如果先学习各种细胞通常长什么样，再看哪一种最能解释输入图，换显微镜后还能认对吗？

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
【推断】同样加噪后，不同类别导致的还原误差差异能反映形态证据，且不易被设备本身主导。

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
用类别控制潜空间扩散模型，在多种噪声强度上比较候选类别的去噪误差，逐步淘汰不太可能的类别。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
推理成本随类别增加。Raabin Test-B 实际仅两类且高度不均衡。CytoData 外测训练根据已知 Bodzas 倍率差加入 1.0–2.2 倍缩放，属于事先了解目标条件。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
以类别条件扩散模型的去噪误差为判别依据。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/CambridgeCIA/CytoDiffusion
Methods 主训练 1×A100 80GB，批量10。Raabin 跨域分支 1×RTX A5000，224 像素，批量32，22,000 步。Discussion 报告平均每图42次迭代、1.8秒。
CytoData（S-BSST2156）、Raabin-WBC、LISC、PBC、Bodzas
扩展数据表1，五次训练准确率，CytoDiffusion 由 Raabin-WBC→Test-B/LISC=0.985±0.009/0.854±0.030，EfficientNetV2-M→LISC=0.738±0.051。CytoDiffusion 由 CytoData→PBC/Bodzas=0.870±0.008/0.765±0.016。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
报告了 Raabin-WBC 至 LISC 等方向的直接外部测试。

## 笔记


[来源: WR-001 · 阅读深度: full-text · 依据: full-text｜正文选读，摘要、主要结果、讨论、Methods 中模型训练与 Domain shift、扩展数据表1和数据代码声明，未通读正文与补充。 代码按期刊网页与 GitHub 核实，另见 Zenodo 10.5281/zenodo.14825813。]
