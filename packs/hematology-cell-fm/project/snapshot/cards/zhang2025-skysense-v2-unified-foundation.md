---
id: "CARD:zhang2025-skysense-v2-unified-foundation"
title: "SkySense V2: A Unified Foundation Model for Multi-modal Remote Sensing"
authors: [Yingying Zhang, Lixiang Ru, Kang Wu, Lei Yu, Lei Liang, Yansheng Li, Jingdong Chen]
year: 2025
venue: ICCV
doi: 10.1109/iccv51701.2025.00854
arxiv_id: "2507.13812"
url: "https://openaccess.thecvf.com/content/ICCV2025/html/Zhang_SkySense_V2_A_Unified_Foundation_Model_for_Multi-modal_Remote_Sensing_ICCV_2025_paper.html"
tags: []
abstraction_tags: []
verified: verified
source: web WR-036
projects: [.]
status: draft
created: "2026-12-13T18:33:01+08:00"
updated: "2026-12-13T18:33:01+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "WR-036 #006，报告第 10、20 页。本地核对正文选段，图 2、7、9，§4.4"
depth_gap: null
---

# SkySense V2: A Unified Foundation Model for Multi-modal Remote Sensing

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
遥感中的裁剪问题。相关工作与比较对象包括 SkySense 的教师学生式多粒度学习。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
共享语义查询聚合不同视图的对应区域。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
整套模型还更新了主干、提示和混合专家。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
共享语义查询聚合不同视图的对应区域。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
SkySense 多模态遥感及组件消融。
同一影像中的不同裁剪可能分别覆盖建筑、林地和水面。作者改为用相同查询汇集两个视图中的对应语义，再进行对齐，并做 kNN 组件消融。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
SkySense 多模态遥感及组件消融。

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #006，报告第 10、20 页。本地核对正文选段，图 2、7、9，§4.4]
