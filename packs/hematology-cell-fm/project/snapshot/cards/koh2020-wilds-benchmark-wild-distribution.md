---
id: "CARD:koh2020-wilds-benchmark-wild-distribution"
title: "WILDS: A Benchmark of in-the-Wild Distribution Shifts"
authors:
- Pang Wei Koh
- Shiori Sagawa
- Henrik Marklund
- Sang Michael Xie
- Marvin Zhang
- Akshay Balsubramani
- Weihua Hu
- Michihiro Yasunaga
year: 2021
venue: ICML
arxiv_id: "2012.07421"
url: "https://proceedings.mlr.press/v139/koh21a.html"
code_url: "https://github.com/p-lambda/wilds"
tags: [cross-domain, cross-domain]
abstraction_tags: []
verified: verified
source: web WR-001
projects: [.]
status: complete
created: "2026-12-11T22:34:19+08:00"
updated: "2026-12-11T22:36:55+08:00"
author: codex_coder
evidence: full-text｜正文选读，已读摘要、问题设置和数据说明重点段、§5–6、表1–2与代码入口，未通读附录及所有数据集章节。
bibliography_evidence: ["https://proceedings.mlr.press/v139/koh21a.html"]
card_scope: algo_full
read_depth: full-text
evidence_loc: full-text｜正文选读，已读摘要、问题设置和数据说明重点段、§5–6、表1–2与代码入口，未通读附录及所有数据集章节。
depth_gap: needs_code_check
---

# WILDS: A Benchmark of in-the-Wild Distribution Shifts

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
把换相机、换医院和人群构成变化造成的性能损失分开测量。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
【推断】选定的域划分与部署差异相符，域内参照能够回答相应的反事实问题。

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
将训练集固定比较不同测试域，或将测试集固定改变训练来源，另报脆弱子群。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
不同数据集的域内对照定义不同。使用目标训练图像的固定测试参照只能用于事后解释。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
固定源或固定测试集比较分布偏移，按子群报告误差。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/p-lambda/wilds
iWildCam2020、Camelyon17、RxRx1、GlobalWheat 等十个数据集。
表1 固定训练，iWildCam2020 宏 F1 47.0 (1.4)→31.0 (1.3)，Camelyon17 平均准确率 93.2 (5.2)→70.3 (6.4)。括号为标准差。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-001 · 阅读深度: full-text · 依据: full-text｜正文选读，已读摘要、问题设置和数据说明重点段、§5–6、表1–2与代码入口，未通读附录及所有数据集章节。]
