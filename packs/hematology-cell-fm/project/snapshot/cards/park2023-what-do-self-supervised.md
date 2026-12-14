---
id: "CARD:park2023-what-do-self-supervised"
title: What Do Self-Supervised Vision Transformers Learn?
authors: [Namuk Park, Wonjae Kim, Byeongho Heo, Taekyung Kim, Sangdoo Yun]
year: 2023
venue: ICLR
arxiv_id: "2305.00729"
url: "https://iclr.cc/virtual/2023/poster/11292"
code_url: "https://github.com/naver-ai/cl-vs-mim"
tags: []
abstraction_tags: []
verified: verified
source: web WR-035
projects: [.]
status: draft
created: "2026-12-13T12:14:36+08:00"
updated: "2026-12-13T12:14:36+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: WR-035 P02，网页端记录。选读 OpenReview 正式 PDF 图1–7、10–12、附表A.1及参考文献
depth_gap: needs_code_check
---

# What Do Self-Supervised Vision Transformers Learn?

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
图像判别与图内位置区分对后层的需求不同

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
分析注意距离、互信息、谱和层间线性探针，另训混合损失

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
没单独操纵注意同质性，非对 P06 的独立复现

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
分析注意距离、互信息、谱和层间线性探针，另训混合损失

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/naver-ai/cl-vs-mim
IN1K 验证图，主比 ViT-B/16 MoCo v3 与 SimMIM，另用已有成绩和百轮复训
图4后层 MoCo 查询依赖降低，图11线性优势分层反转，图12混合训练优于两端，曲线未读小数

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P02，网页端记录。选读 OpenReview 正式 PDF 图1–7、10–12、附表A.1及参考文献]
