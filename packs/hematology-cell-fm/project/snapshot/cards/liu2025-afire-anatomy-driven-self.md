---
id: "CARD:liu2025-afire-anatomy-driven-self"
title: "AFiRe: Anatomy-Driven Self-Supervised Learning for Fine-Grained Representation in Radiographic Images"
authors: [Yihang Liu, Lianghua He, Ying Wen, Longzhen Yang, Hongzhou Chen]
year: 2025
venue: AAAI
doi: 10.1609/aaai.v39i18.34091
url: "https://ojs.aaai.org/index.php/AAAI/article/view/34091"
tags: []
abstraction_tags: []
verified: verified
source: web WR-036
projects: [.]
status: draft
created: "2026-12-13T18:33:02+08:00"
updated: "2026-12-13T18:33:02+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "WR-036 #050，报告第 28 页。网页端正文选读，图 1，解剖一致性"
depth_gap: needs_fulltext
---

# AFiRe: Anatomy-Driven Self-Supervised Learning for Fine-Grained Representation in Radiographic Images

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
放射影像中的局部性问题。相关工作与比较对象包括 胸片等投影影像上的全局判别。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
利用标准投照下的对应位置学习细粒度表征。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
依赖成像几何和解剖位置相似性。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
利用标准投照下的对应位置学习细粒度表征。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
投影放射影像。
全局判别可能忽略细微结构。利用标准投照下不同患者间的对应位置增强细粒度表示。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
投影放射影像。

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #050，报告第 28 页。网页端正文选读，图 1，解剖一致性]
