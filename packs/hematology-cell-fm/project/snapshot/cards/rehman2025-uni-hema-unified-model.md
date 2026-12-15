---
id: "CARD:rehman2025-uni-hema-unified-model"
title: "Uni-Hema: Unified Model for Digital Hematopathology"
authors: [Abdul Rehman, Iqra Rasool, Ayisha Imran, Mohsen Ali, Waqas Sultani]
year: 2026
venue: CVPR
arxiv_id: "2511.13889"
url: "https://openaccess.thecvf.com/content/CVPR2026/html/Rehman_Uni-Hema_Unified_Model_for_Digital_Hematopathology_CVPR_2026_paper.html"
code_url: "https://github.com/intelligentMachines-ITU/Uni-Hema"
tags: [collision, same-track]
abstraction_tags: []
verified: verified
source: web WR-001
projects: [.]
status: complete
created: "2026-12-11T22:34:18+08:00"
updated: "2026-12-11T22:36:55+08:00"
author: codex_coder
evidence: full-text｜主文通读，CVPR正文§1–5、表1–2并核对arXiv v2。官方仓库uni_hema_Scc.py含线性探针及权重下载配置，未实测下载，未核补充文件。
bibliography_evidence:
- "https://openaccess.thecvf.com/content/CVPR2026/html/Rehman_Uni-Hema_Unified_Model_for_Digital_Hematopathology_CVPR_2026_paper.html"
card_scope: algo_full
read_depth: full-text
evidence_loc: full-text｜主文通读，CVPR正文§1–5、表1–2并核对arXiv v2。官方仓库uni_hema_Scc.py含线性探针及权重下载配置，未实测下载，未核补充文件。。WR-043 本地核对。CVPR 2026 正文选读，§4.1–4.3、表 1–2。
depth_gap: needs_code_check
---

# Uni-Hema: Unified Model for Digital Hematopathology

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
分散在不同数据集里的分类、定位、分割和形态标注，能否共同训练一个模型？

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
【推断】共享图像特征能让不同标注任务彼此受益，任务提示不会让模型过度依赖病种或数据来源。

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
将ResNet-50、DINO-DETR检测器和T5通过Hema-Former连接，单细胞分类走纯视觉分支，检测和分割可用病种文字提示。依次完成六个训练阶段，包含联合训练和任务专用训练。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
【核查】表2标为未见集，§4.1也列出Bio-Net和BBBC041Seg，WBCAtt还派生问答样本。需核查各阶段实际划分。§4.3分类沿用DinoBloom评测，官方仓库有各数据集训练和测试标注配置与线性拟合，不能将表2整体视作固定源分类头外测。 DINO-DETR 是检测器。数据量、骨干、标签信息均未与 DinoBloom 对齐。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
同一模型连接纯视觉分类与带文本提示的检测、分割分支。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/intelligentMachines-ITU/Uni-Hema
【原文】1×NVIDIA RTX 4090，完整训练约8天，显存占用unknown。
文称46个公开数据集，包括Raabin、BMC、LeukemiaAttri、AneRBC、Acevedo、C-NMC、WBCAtt、Bio-Net、BBBC041Seg
表1，Raabin/BMC分类F1=98.8/86.2，LeukemiaAttri H_100x_C2检测mAP50=49.8、形态F1=75.8，六集平均分割Dice=91.7，TransNetR=93.7。表2，Uni-Hema在Bio-Net检测mAP50=54.7、BBBC041Seg分割Dice=86.2、WBCAtt形态F1-Macro=91.6。 正式版 §4.2 按六阶段训练，在联合阶段后分别微调检测和分割模块。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
不同任务、训练阶段和数据来源的重叠需要分别核对。

## 笔记


[来源: WR-001 · 阅读深度: full-text · 依据: full-text｜主文通读，CVPR正文§1–5、表1–2并核对arXiv v2。官方仓库uni_hema_Scc.py含线性探针及权重下载配置，未实测下载，未核补充文件。。WR-043 本地核对。CVPR 2026 正文选读，§4.1–4.3、表 1–2。]
