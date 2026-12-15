---
id: "CARD:pariza2025-near-far-patch-ordering"
title: "Near, far: Patch-ordering enhances vision foundation models' scene understanding"
authors: [Valentinos Pariza, Mohammadreza Salehi, Gertjan Burghouts, Francesco Locatello, Yuki M. Asano]
year: 2025
venue: ICLR
arxiv_id: "2408.11054"
url: "https://proceedings.iclr.cc/paper_files/paper/2025/hash/fbc9981dd6316378aee7fd5975250f21-Abstract-Conference.html"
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
evidence_loc: "WR-036 #064，报告第 31 页。书目与摘要，会议摘要，patch 邻居排序。WR-043 本地核对。ICLR 2025 正文选读，§4、表 2、4、7，与 arXiv v1 对读。"
depth_gap: needs_fulltext
---

# Near, far: Patch-ordering enhances vision foundation models' scene understanding

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
通用视觉中的一致性问题。相关工作与比较对象包括 已有 DINOv2-registers。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
在已有视觉骨干上继续训练，通过可微排序约束教师与学生的局部近邻次序。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
早期预印本和正式版摘要数字不同。额外训练会更新骨干。约 19 GPU 小时是作者硬件下的开销。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
在已有视觉骨干上继续训练，通过可微排序约束教师与学生的局部近邻次序。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
已有视觉编码器和稠密场景理解。
表 2，ViT-B/14 的 DINOv2R 与 NeCo 在 COCO-Things 为 84.8 对 86.4，COCO-Stuff 为 59.3 对 64.1，Pascal VOC 为 80.2 对 84.4，ADE20K 为 43.0 对 46.5。均为线性分割 mIoU。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-036 · 阅读深度: full-text · 依据: WR-036 #064，报告第 31 页。书目与摘要，会议摘要，patch 邻居排序。WR-043 本地核对。ICLR 2025 正文选读，§4、表 2、4、7，与 arXiv v1 对读。]
