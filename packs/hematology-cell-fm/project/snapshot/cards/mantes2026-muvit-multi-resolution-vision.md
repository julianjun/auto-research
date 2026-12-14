---
id: "CARD:mantes2026-muvit-multi-resolution-vision"
title: "MuViT: Multi-Resolution Vision Transformers for Learning Across Scales in Microscopy"
authors: [Albert Dominguez Mantes, Gioele La Manno, Martin Weigert]
year: 2026
venue: CVPR
arxiv_id: "2602.24222"
url: "https://openaccess.thecvf.com/content/CVPR2026/html/Mantes_MuViT_Multi-Resolution_Vision_Transformers_for_Learning_Across_Scales_in_Microscopy_CVPR_2026_paper.html"
code_url: "https://github.com/weigertlab/muvit"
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
evidence_loc: WR-035 P71，网页端记录。CVF 主会正文选读 §4、表 1–5，代码库 README 的 bbox 和 compute_features()
depth_gap: needs_fulltext
---

# MuViT: Multi-Resolution Vision Transformers for Learning Across Scales in Microscopy

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
小视野可识别对象但无法确定它在全局结构中的类别

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
多尺度嵌套取景，按物理坐标编码，MAE 总掩码率 75%，接分割头或冻结线性探针

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
合成标签依赖全局结构，真实分割未把域、算力和对齐贡献全拆开

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
多尺度嵌套取景，按物理坐标编码，MAE 总掩码率 75%，接分割头或冻结线性探针

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/weigertlab/muvit
合成训练 1,638、验证 220、测试 190 图。鼠肾 KPIS 30/8/12 整片。另测鼠脑，未逐例审计预训练暴露
表 2 合成双尺度正确与错误坐标 mDSC .9538/.3864，单尺度 .5003。表 4 鼠肾双尺度 .8958 单尺度 .8492
WR-035 网页端报告所引代码或说明文件，未在本地复跑。CVF 主会正文选读 §4、表 1–5，代码库 README 的 bbox 和 compute_features()

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
合成训练 1,638、验证 220、测试 190 图。鼠肾 KPIS 30/8/12 整片。另测鼠脑，未逐例审计预训练暴露

## 笔记


[来源: WR-035 · 阅读深度: full-text+code · 依据: WR-035 P71，网页端记录。CVF 主会正文选读 §4、表 1–5，代码库 README 的 bbox 和 compute_features()]
