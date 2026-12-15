---
id: "CARD:zhou2026-cerdetr-cell-prior-empowered"
title: "CerDETR: Cell-Prior Empowered DETR for Cervical Lesion Detection"
authors:
- Linyun Zhou
- Jin Chen
- Weihan Li
- Hengrui Lou
- Lingxiang Jia
- Weijun Qin
- Xiuming Zhang
- Zunlei Feng
year: 2026
venue: ECCV
url: "https://eccv.ecva.net/virtual/2026/poster/3977"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-15T21:28:57+08:00"
updated: "2026-12-15T21:28:57+08:00"
author: codex_coder
card_scope: algo_full
read_depth: abstract-only
evidence_loc: "ECCV 2026 · 常规主轨（Main） · ECCV 官方日程书目与摘要。中文摘记来自 CellPapers2026.html #022 · 检测、计数与图像分类 · 宫颈病变检测 · CerDETR，未经全文核对。"
depth_gap: needs_fulltext
---

# CerDETR: Cell-Prior Empowered DETR for Cervical Lesion Detection

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
【导读摘录】病变区域的尺度不一，单个异常细胞与细胞团之间还有包含关系，常规框匹配难表达。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
【导读摘录】训练时加入多尺度细胞先验，匹配时考虑包含关系，并按类别和尺度组织查询。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
（待填写）

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
【导读摘录】训练时加入多尺度细胞先验，匹配时考虑包含关系，并按类别和尺度组织查询。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
（待填写）

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
（待填写）

## 笔记


[来源: 手动投喂 · 阅读深度: abstract-only · 依据: ECCV 2026 · 常规主轨（Main） · ECCV 官方日程书目与摘要。中文摘记来自 CellPapers2026.html #022 · 检测、计数与图像分类 · 宫颈病变检测 · CerDETR，未经全文核对。]
