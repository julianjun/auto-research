---
id: "CARD:maninis2025-tips-text-image-pretraining"
title: "TIPS: Text-Image Pretraining with Spatial awareness"
authors:
- Kevis-Kokitsi Maninis
- Kaifeng Chen
- Soham Ghosh
- Arjun Karpur
- Koert Chen
- Ye Xia
- Bingyi Cao
- Daniel Salz
year: 2025
venue: ICLR
arxiv_id: "2410.16512"
url: "https://proceedings.iclr.cc/paper_files/paper/2025/hash/a15a2ece7f0663d1ba7db91103ac61c9-Abstract-Conference.html"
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
evidence_loc: "ICLR 2025 论文集。正文选读 arXiv:2410.16512v1 第 3.1–3.3、4.1–4.2 节、表 1。核对 google-deepmind/tips 的 README 和 pytorch/TIPS_Demo.ipynb。"
depth_gap: needs_fulltext
---

# TIPS: Text-Image Pretraining with Spatial awareness

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
图文模型中的文本描述和图像自监督目标，怎样影响整图识别与密集预测？

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
整图图文匹配和密集预测对文本描述质量及视觉训练目标的反应是否相同？

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
TIPS 同时利用网页原始描述与合成描述。在图文对比学习之外，教师提供全图及图块特征，学生学习自蒸馏和还原被遮挡的图块。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
最后一行同时改变了文本监督与图像损失。该表采用线性分割评估，不能与图文零样本分割混用。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
固定图像编码器规模和描述来源，分开核对加入自蒸馏及掩码建模时的变化。再检查更换文本监督后的表现。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/google-deepmind/tips
作者使用筛选后的 WebLI。表 1 在 ViT-B 上报告消融，冻结编码器后在 PASCAL 上训练线性分割头。
作者表 1 报告，仅用原始描述时，CLIP、加自蒸馏、再加掩码建模的 PASCAL 分割 mIoU 分别为 64.4、70.3、75.9。采用双描述方案并保留两项损失时为 79.0。
作者仓库 README 区分一代与二代模型，推理示例分别加载视觉与文本编码器。核对的是推理入口，未运行或验证预训练。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
评测区分冻结特征的空间读出与整图分类，未覆盖血细胞图像。

## 笔记


[来源: 手动投喂 · 阅读深度: full-text+code · 依据: ICLR 2025 论文集。正文选读 arXiv:2410.16512v1 第 3.1–3.3、4.1–4.2 节、表 1。核对 google-deepmind/tips 的 README 和 pytorch/TIPS_Demo.ipynb。]
