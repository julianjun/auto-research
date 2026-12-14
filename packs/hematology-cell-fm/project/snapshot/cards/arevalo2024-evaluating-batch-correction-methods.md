---
id: "CARD:arevalo2024-evaluating-batch-correction-methods"
title: Evaluating batch correction methods for image-based cell profiling
authors: [John Arevalo, Ellen Su, Jessica D. Ewald, Robert van Dijk, Anne E. Carpenter, Shantanu Singh]
year: 2024
venue: Nature Communications
doi: 10.1038/s41467-024-50613-5
url: "https://doi.org/10.1038/s41467-024-50613-5"
code_url: "https://github.com/carpenter-singh-lab/2023_Arevalo_BatchCorrection"
tags: [cross-domain, cross-domain]
abstraction_tags: []
verified: verified
source: web WR-001
projects: [.]
status: complete
created: "2026-12-11T22:34:19+08:00"
updated: "2026-12-11T22:36:55+08:00"
author: codex_coder
evidence: full-text｜正文选读，摘要、五场景结果与讨论重点段、Methods 的评价指标、图5A与代码声明，未通读全文。
bibliography_evidence: ["https://doi.org/10.1038/s41467-024-50613-5"]
card_scope: algo_full
read_depth: full-text
evidence_loc: full-text｜正文选读，摘要、五场景结果与讨论重点段、Methods 的评价指标、图5A与代码声明，未通读全文。
depth_gap: needs_code_check
---

# Evaluating batch correction methods for image-based cell profiling

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
去掉实验批次痕迹时，怎样知道是否也丢掉了真实的生物差异。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
【推断】重复化合物产生的形态相似性可代表希望保留的生物信息。

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
在五种实验室和仪器条件下比较十种校正方法。把批次混合度和生物信号保留程度分别量化。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
多批次联合校正通常会读入目标分布。化合物身份也不等同于患者的临床属性。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
分开测量批次混合度与生物信号保留程度。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/carpenter-singh-lab/2023_Arevalo_BatchCorrection
JUMP Cell Painting。
图5A 内嵌数表，场景4 批次校正/生物信号/综合，Scanorama=0.59/0.53/0.55，Seurat CCA=0.56/0.56/0.56。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
JUMP Cell Painting 跨实验室、仪器的重复测量用于评估批次校正。

## 笔记


[来源: WR-001 · 阅读深度: full-text · 依据: full-text｜正文选读，摘要、五场景结果与讨论重点段、Methods 的评价指标、图5A与代码声明，未通读全文。]
