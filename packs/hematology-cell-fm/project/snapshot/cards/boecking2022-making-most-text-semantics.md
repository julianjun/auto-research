---
id: "CARD:boecking2022-making-most-text-semantics"
title: Making the Most of Text Semantics to Improve Biomedical Vision–Language Processing
authors:
- Benedikt Boecking
- Naoto Usuyama
- Shruthi Bannur
- Daniel C. Castro
- Anton Schwaighofer
- Stephanie Hyland
- Maria Wetscherek
- Tristan Naumann
year: 2022
venue: ECCV
doi: 10.1007/978-3-031-20059-5_1
arxiv_id: "2204.09817"
url: "https://www.ecva.net/papers/eccv_2022/papers_ECCV/html/1557_ECCV_2022_paper.php"
code_url: "https://github.com/microsoft/hi-ml/tree/main/hi-ml-multimodal"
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
read_depth: full-text
evidence_loc: WR-035 P77，网页端记录。ECVA 正式正文选读 §2.2、§3、§4 数据与表 4–5。仓库首页仅核入口
depth_gap: needs_code_check
---

# Making the Most of Text Semantics to Improve Biomedical Vision–Language Processing

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
胸片加真实报告短语，用区域框评价图文对应

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
CXR-BERT 与视觉编码器对比学习，比较全局及加入局部对齐版本

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
测试短语已提供目标，框内外对比不能代替诊断

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
CXR-BERT 与视觉编码器对比学习，比较全局及加入局部对齐版本

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/microsoft/hi-ml/tree/main/hi-ml-multimodal
MIMIC-CXR v2 正位且有印象段，14.67 万训练、2.22 万验证，作者声明下游留出。MS-CXR 1,153 对
表 5 四种子 CNR 全局 1.027±.02，BioViL-L 1.142±.04，GLoRIA .930±.03

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
MIMIC-CXR v2 正位且有印象段，14.67 万训练、2.22 万验证，作者声明下游留出。MS-CXR 1,153 对

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P77，网页端记录。ECVA 正式正文选读 §2.2、§3、§4 数据与表 4–5。仓库首页仅核入口]
