---
id: "CARD:lu2026-selavpr-towards-seamless-adaptation"
title: "SelaVPR++: Towards Seamless Adaptation of Foundation Models for Efficient Place Recognition"
authors: [Feng Lu, Tong Jin, Xiangyuan Lan, Lijun Zhang, Yunpeng Liu, Yaowei Wang, Chun Yuan]
year: 2026
venue: TPAMI
doi: 10.1109/tpami.2025.3629287
arxiv_id: "2502.16601"
url: "https://doi.org/10.1109/tpami.2025.3629287"
tags: []
abstraction_tags: []
verified: verified
source: web WR-036
projects: [.]
status: draft
created: "2026-12-13T18:32:35+08:00"
updated: "2026-12-13T18:32:35+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "WR-036 #026，报告第 14、24 页。本地核对正文选段（预印本，另核正式出版信息），表 IV、XII、XIII"
depth_gap: null
---

# SelaVPR++: Towards Seamless Adaptation of Foundation Models for Efficient Place Recognition

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
地点识别中的效率问题。相关工作与比较对象包括 SelaVPR，DINOv2 上的地点识别适配。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
旁路多尺度适配，二值初筛后用浮点描述符重排。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
表中时间不含图像编码，按 2026 年卷期记载。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
旁路多尺度适配，二值初筛后用浮点描述符重排。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
Pitts30k 地点检索。
冻结参数仍可能要经骨干反传。改为旁路多尺度适配，检索改用二值初筛和浮点全局重排。Pitts30k 单次检索 75.53 ms 降至 0.40 或 0.51 ms。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #026，报告第 14、24 页。本地核对正文选段（预印本，另核正式出版信息），表 IV、XII、XIII]
