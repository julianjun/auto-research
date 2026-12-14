---
id: "CARD:zhou2023-foundation-model-generalizable-disease"
title: A foundation model for generalizable disease detection from retinal images
authors:
- Yukun Zhou
- Mark A. Chia
- Siegfried K. Wagner
- Murat Seçkin Ayhan
- Dominic J. Williamson
- Robbert Struyven
- Timing Liu
- Moucheng Xu
year: 2023
venue: Nature
doi: 10.1038/s41586-023-06555-x
url: "https://www.nature.com/articles/s41586-023-06555-x"
code_url: "https://github.com/rmaphoh/RETFound_MAE ，权重入口 RETFound_mae_natureCFP，预处理 https://github.com/rmaphoh/AutoMorph"
tags: []
abstraction_tags: []
verified: verified
source: web WR-028
projects: [.]
status: draft
created: "2026-12-12T20:29:50+08:00"
updated: "2026-12-12T20:29:50+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: Results 眼病诊断，图 2，Methods 的 Image preprocessing、Adaptation to downstream tasks、Evaluation and statistical analysis。
depth_gap: needs_code_check
---

# A foundation model for generalizable disease detection from retinal images

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
APTOS 2019 等单库源监督五级分级，验证 AUROC 选择检查点，外测另库。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
ImageNet-1k 自监督后用眼底照 904,170 张做 MAE 训练；保留 ViT-L/16 编码器并微调。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
未控制全部数据规模和预训练成本。其他方向训练用过这些库，不能认证所有超参数均独立。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
ImageNet-1k 自监督后用眼底照 904,170 张做 MAE 训练；保留 ViT-L/16 编码器并微调。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/rmaphoh/RETFound_MAE ，权重入口 RETFound_mae_natureCFP，预处理 https://github.com/rmaphoh/AutoMorph
印度 APTOS、IDRiD，法国 MESSIDOR-2，按 ICDR 五级；患者去重和 AutoMorph 暴露 unknown。
图 2 及正文，APTOS 域内 .943，转 IDRiD .822、转 MESSIDOR-2 .738，均为五级宏 AUROC，5 种子。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
印度 APTOS、IDRiD，法国 MESSIDOR-2，按 ICDR 五级；患者去重和 AutoMorph 暴露 unknown。

## 笔记


[来源: WR-028 · 阅读深度: full-text · 依据: Results 眼病诊断，图 2，Methods 的 Image preprocessing、Adaptation to downstream tasks、Evaluation and statistical analysis。]
