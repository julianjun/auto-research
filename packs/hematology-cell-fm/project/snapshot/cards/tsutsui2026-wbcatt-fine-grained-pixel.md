---
id: "CARD:tsutsui2026-wbcatt-fine-grained-pixel"
title: "WBCAtt+: Fine-Grained Pixel-Level Morphological Annotations for White Blood Cell Images"
authors: [Satoshi Tsutsui, Winnie Pang, Shuting He, Bihan Wen]
year: 2026
venue: Medical Image Analysis
doi: 10.1016/j.media.2026.104137
arxiv_id: "2605.19692"
url: "https://doi.org/10.1016/j.media.2026.104137"
code_url: "https://github.com/apple2373/wbcattplus"
tags: [baseline, same-track]
abstraction_tags: []
verified: verified
source: web WR-001
projects: [.]
status: complete
created: "2026-12-11T22:34:19+08:00"
updated: "2026-12-11T22:36:55+08:00"
author: codex_coder
evidence: full-text｜主文通读，重点核查 §3–6、表3–12、附录 D.2–D.4。标题按 arXiv 与官方仓库。
bibliography_evidence: ["https://doi.org/10.1016/j.media.2026.104137"]
card_scope: algo_full
read_depth: full-text
evidence_loc: full-text｜主文通读，重点核查 §3–6、表3–12、附录 D.2–D.4。标题按 arXiv 与官方仓库。
depth_gap: needs_code_check
---

# WBCAtt+: Fine-Grained Pixel-Level Morphological Annotations for White Blood Cell Images

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
测试先分出核、胞质和空泡等区域，能否让形态判断更准确。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
【推断】分区后得到的属性信息在成像条件变化时仍然有用。

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
在相同 PBC 图像上增加五类像素标注。遮出不同成分，分别编码后聚合，比较真实与预测掩码。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
站点单一。表12 外测的是细胞分类，表11 骨髓五类还用了域适应。表8 的最佳属性结果用真值掩码。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
分别编码核、胞质等区域，比较真值掩码与预测掩码对属性的影响。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/apple2373/wbcattplus
PBC/WBCAtt+，RaabinWBC，SciRep，Matek 骨髓子集，另有 APL、ALL-IDB。
表4 SwinT-Mask2Former 平均 IoU（%）=92.81、空泡 IoU=80.03。表8 属性宏 F1（%）无掩码=91.62±0.14，注意力聚合真值/预测=92.98±0.12/92.32±0.19。表12 分类宏 F1（%）PBC/RaabinWBC/SciRep=99.70±0.08/56.44±5.83/74.20±6.67。 表7 真值掩码对照，核形 78.14→82.53、空泡 90.09→96.85。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
WBCAtt+ 在同批 PBC 图像上补充像素标注，可分别衡量区域和属性误差。

## 笔记


[来源: WR-001 · 阅读深度: full-text · 依据: full-text｜主文通读，重点核查 §3–6、表3–12、附录 D.2–D.4。标题按 arXiv 与官方仓库。]
