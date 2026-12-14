---
id: "CARD:ye2026-sf-dino-spatial-frequency"
title: "SF-DINO: Spatial-Frequency Adapted Foundation Model for Multiple Myeloma Diagnosis"
authors: [Zhaoyi Ye, Hui Shen, Fuling Zhou, Xinglong Hu, Du Wang, Liye Mei, Cheng Lei]
year: 2026
venue: MICCAI
doi: 10.1007/978-3-032-38098-2_59
url: "https://papers.miccai.org/miccai-2026/0950-Paper0787.html"
code_url: "https://github.com/yzygit1230/SF-DINO"
tags: []
abstraction_tags: []
verified: verified
source: web WR-035
projects: [.]
status: draft
created: "2026-12-13T12:14:38+08:00"
updated: "2026-12-13T12:14:38+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text+code
evidence_loc: WR-035 P86，网页端记录。选读会议PDF第2、4、6–9页及公开答辩。train_5fold.py 255–292，model/SFDINO.py 86–93，model/dinov3/models/vision_transformer.py 346–367
depth_gap: null
---

# SF-DINO: Spatial-Frequency Adapted Foundation Model for Multiple Myeloma Diagnosis

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
六类骨髓单细胞形态识别，未测患者诊断

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
冻结 DINOv3 ViT-B，适配空间、频率和分类端

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
没有患者隔离证据，代码 AdamW 与论文 Adam 不一致，本地检查点未核

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
冻结 DINOv3 ViT-B，适配空间、频率和分类端

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/yzygit1230/SF-DINO
6961 张裁图，分层五折，患者不可追踪。Acevedo 3∶1∶1 再训练八分类
五折表1 原DINOv3/完整 F1 82.13±8.73/87.13±4.93%，表3 重训93.51/94.91%，差1.40点
WR-035 网页端报告所引代码或说明文件，未在本地复跑。选读会议PDF第2、4、6–9页及公开答辩。train_5fold.py 255–292，model/SFDINO.py 86–93，model/dinov3/models/vision_transformer.py 346–367

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
6961 张裁图，分层五折，患者不可追踪。Acevedo 3∶1∶1 再训练八分类

## 笔记


[来源: WR-035 · 阅读深度: full-text+code · 依据: WR-035 P86，网页端记录。选读会议PDF第2、4、6–9页及公开答辩。train_5fold.py 255–292，model/SFDINO.py 86–93，model/dinov3/models/vision_transformer.py 346–367]
