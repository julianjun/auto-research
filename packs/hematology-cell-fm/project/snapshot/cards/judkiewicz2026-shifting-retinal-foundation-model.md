---
id: "CARD:judkiewicz2026-shifting-retinal-foundation-model"
title: Shifting the retinal foundation models paradigm from slices to volumes for optical coherence tomography
authors: [Raphael Judkiewicz, Eran Berkowitz, Meishar Meisel, Tomer Michaeli, Joachim A. Behar]
year: 2026
venue: npj Digital Medicine
doi: 10.1038/s41746-026-02496-7
url: "https://doi.org/10.1038/s41746-026-02496-7"
code_url: "https://github.com/aim-lab/oct-fm-slices-to-volumes"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-13T12:13:53+08:00"
updated: "2026-12-13T12:13:53+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text+code
evidence_loc: WR-035 P76，网页端正文选读，图 4、表 2–4、统计段、实施段。README 的 --aggregate 和 --num_frames
depth_gap: needs_fulltext
---

# Shifting the retinal foundation models paradigm from slices to volumes for optical coherence tomography

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
黄斑变性及青光眼性视神经病变，中央片可能看不到病灶

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
中片模型与 16 片视频模型分别适配，还有二维特征拼接注意力探针和从头 3D CNN

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
表注中位与方法均值冲突，沿用表注，未锁权重跨中心，非同一预训练成本

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
中片模型与 16 片视频模型分别适配，还有二维特征拼接注意力探针和从头 3D CNN

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/aim-lab/oct-fm-slices-to-volumes
五个扫描集分别本地开发，按可得患者 ID 嵌套五折，GAMMA 用原划分
表 2–3 CirrusOCT 五折 AUROC 及范围，单片 DINOv2 .87 [.82,.91]、多片 .93 [.92,.95]、视频 .94 [.92,.96]
网页报告记录的查读位置，未本地复跑。选读图 4、表 2–4、统计段、实施段。README 的 --aggregate 和 --num_frames

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
五个扫描集分别本地开发，按可得患者 ID 嵌套五折，GAMMA 用原划分

## 笔记


[来源: WR-035 · 阅读深度: full-text+code · 依据: WR-035 P76，网页端正文选读，图 4、表 2–4、统计段、实施段。README 的 --aggregate 和 --num_frames]
