---
id: "CARD:imbulgoda2026-single-domain-generalization-bench"
title: "Single Domain Generalization Benchmark: Current State and Challenges"
authors:
- Kavindya Imbulgoda
- Ruwan Tennakoon
- Wei Quin Chuah
- Steven Korevaar
- Feng Xia
- Alireza Bab-Hadiashar
year: 2026
venue: International Journal of Computer Vision
doi: 10.1007/s11263-026-02985-y
url: "https://link.springer.com/article/10.1007/s11263-026-02985-y"
code_url: "https://github.com/Kavindya98/SDG-Benchmark"
tags: []
abstraction_tags: []
verified: verified
source: web WR-027
projects: [.]
status: draft
created: "2026-12-12T20:29:50+08:00"
updated: "2026-12-12T20:29:50+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "§4.1–4.3、§5.1"
depth_gap: needs_code_check
---

# Single Domain Generalization Benchmark: Current State and Challenges

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
只按域内验证准确率挑检查点，外测只用于评价。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
多骨干、不同单源方法和 ERM，报告三次重复。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
部分数据需改映射，不能把每个差额解释为纯设备影响。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
多骨干、不同单源方法和 ERM，报告三次重复。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/Kavindya98/SDG-Benchmark
ImageNet 派生目标和 PACS 等，有类别聚合。
强调选模协议对结论的影响，未用于血细胞排名。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-027 · 阅读深度: full-text · 依据: §4.1–4.3、§5.1]
