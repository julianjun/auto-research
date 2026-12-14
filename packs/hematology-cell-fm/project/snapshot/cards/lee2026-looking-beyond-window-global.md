---
id: "CARD:lee2026-looking-beyond-window-global"
title: "Looking Beyond the Window: Global-Local Aligned CLIP for Training-free Open-Vocabulary Semantic Segmentation"
authors: [ByeongCheol Lee, Hyun Seok Seong, Sangeek Hyun, Gilhan Park, WonJun Moon, Jae-Pil Heo]
year: 2026
venue: CVPR
arxiv_id: "2603.23030"
url: "https://openaccess.thecvf.com/content/CVPR2026/html/Lee_Looking_Beyond_the_Window_Global-Local_Aligned_CLIP_for_Training-free_Open-Vocabulary_CVPR_2026_paper.html"
code_url: "https://github.com/2btlFe/GLA-CLIP"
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
evidence_loc: WR-035 P41，网页端记录。选读 §4.2、§5.1、表 1–2、局限，CVF 正式论文 PDF
depth_gap: needs_code_check
---

# Looking Beyond the Window: Global-Local Aligned CLIP for Training-free Open-Vocabulary Semantic Segmentation

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
窗口局部表征如何跨窗聚合

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
不更新权重，扩展键值，聚合参照并动态归一化

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
部分消融多项同改，跨窗注意力的显存成本未拉齐，外部复评期短

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
不更新权重，扩展键值，聚合参照并动态归一化

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/2btlFe/GLA-CLIP
八种开放词表分割口径，CLIP ViT-B/16 和 DINO，预训练重叠未知
表 1 ProxyCLIP 与加 GLA 平均 mIoU 42.3 和 44.0，按库手调 44.3，未见区间

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P41，网页端记录。选读 §4.2、§5.1、表 1–2、局限，CVF 正式论文 PDF]
