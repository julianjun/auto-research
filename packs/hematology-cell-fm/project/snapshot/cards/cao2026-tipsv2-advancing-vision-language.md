---
id: "CARD:cao2026-tipsv2-advancing-vision-language"
title: "TIPSv2: Advancing Vision-Language Pretraining with Enhanced Patch-Text Alignment"
authors:
- Bingyi Cao
- Koert Chen
- Kevis-Kokitsi Maninis
- Kaifeng Chen
- Arjun Karpur
- Ye Xia
- Sahil Dua
- Tanmaya Dabral
year: 2026
venue: CVPR
arxiv_id: "2604.12012"
url: "https://openaccess.thecvf.com/content/CVPR2026/html/Cao_TIPSv2_Advancing_Vision-Language_Pretraining_with_Enhanced_Patch-Text_Alignment_CVPR_2026_paper.html"
code_url: "https://github.com/google-deepmind/tips"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: complete
created: "2026-12-16T01:17:40+08:00"
updated: "2026-12-16T01:17:40+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text+code
evidence_loc: "CVPR 2026 论文集第 29325–29335 页。正文选读 arXiv:2604.12012v1 第 3.3–3.5、4.1–4.2 节、式 3 与表 3–4。核对 google-deepmind/tips 的 README 和 pytorch/TIPS_zeroshot_segmentation.ipynb。"
depth_gap: needs_fulltext
---

# TIPSv2: Advancing Vision-Language Pretraining with Enhanced Patch-Text Alignment

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
预训练时哪些图块参与损失计算，会怎样影响图块与文字的对应关系？

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
只在被遮挡的图块上计算损失，能否保留可见图块与文本概念的对应关系？

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
iBOT++ 让全部图块都参与匹配教师的损失，学生输入仍带遮挡。完整 TIPSv2 还加入不同详略程度的文本描述，并仅对投影头维护滑动平均教师。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
两个评测的数据集和读出方式都不同。单独加入 iBOT++ 的结果与完整 TIPSv2 的结果应分开使用。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
用同一预训练日程比较只监督遮挡位置与监督全部位置，分列图文零样本分割和冻结特征的线性分割。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/google-deepmind/tips
使用筛选后的 WebLI 图文数据。表 4 在 ViT-g 上统一训练 10 万步，分辨率 224，逐项叠加组件。
作者表 4 前两行报告，改用 iBOT++ 后，ADE150 零样本分割 mIoU 从 3.5 变为 17.6，PASCAL 线性分割 mIoU 从 82.8 变为 82.5。
官方代码库与 TIPS 共用。README 给出第二代权重，零样本分割示例用文本特征与空间特征计算各类别得分。仅查推理代码，未运行。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
这里的图块对齐包含文字监督。表 4 没有直接评估纯图像血细胞预训练。

## 笔记


[来源: 手动投喂 · 阅读深度: full-text+code · 依据: CVPR 2026 论文集第 29325–29335 页。正文选读 arXiv:2604.12012v1 第 3.3–3.5、4.1–4.2 节、式 3 与表 3–4。核对 google-deepmind/tips 的 README 和 pytorch/TIPS_zeroshot_segmentation.ipynb。]
