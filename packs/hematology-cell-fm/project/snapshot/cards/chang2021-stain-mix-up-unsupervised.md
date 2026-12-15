---
id: "CARD:chang2021-stain-mix-up-unsupervised"
title: "Stain Mix-Up: Unsupervised Domain Generalization for Histopathology Images"
authors:
- Jia-Ren Chang
- Min-Sheng Wu
- Wei-Hsiang Yu
- Chi-Chung Chen
- Cheng-Kung Yang
- Yen-Yu Lin
- Chao-Yuan Yeh
year: 2021
venue: MICCAI
doi: 10.1007/978-3-030-87199-4_11
url: "https://link.springer.com/chapter/10.1007/978-3-030-87199-4_11"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: complete
created: "2026-12-16T01:16:59+08:00"
updated: "2026-12-16T01:16:59+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: "Springer MICCAI 2021 第 117–126 页。正文选读第 2.1–2.2、3.1–3.4、4 节，图 2–3、式 2–4 和表 2。表格见 https://link.springer.com/chapter/10.1007/978-3-030-87199-4_11/tables/2"
depth_gap: needs_fulltext
---

# Stain Mix-Up: Unsupervised Domain Generalization for Histopathology Images

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
跨中心染色差异下，加入目标域无标签图像的颜色信息会怎样影响肿瘤分类与骨髓细胞实例分割？

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
能拿到目标中心无标签图像时，其染色信息与仅在来源中心做颜色增强有何区别？

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
将图像分解成染色颜色矩阵和密度图。随机插值来源图与目标图的染色矩阵，配合缩放后的来源图密度重建增强样本，沿用来源图标注。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
第 2.2 节明确使用无标签目标域图像生成训练样本。因此表 2 无法回答训练阶段完全看不到目标域图像时的表现。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
把描述染色外观的矩阵与描述空间结构的密度图分开。比较增强策略时注明是否接触过目标中心的无标签图像。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
none
CAMELYON17 用于肿瘤分类。自建 Hema 包含两中心共 595 张骨髓涂片全片，M1 提供 21,048 个训练视野，M2 提供 311 个测试视野。
作者表 2 报告，Hema 上使用 Mask R-CNN 时，无颜色处理和 Stain Mix-Up 的框 AP 分别为 48.3 和 50.3，掩膜 AP 分别为 49.6 和 52.1。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
Hema 评估骨髓细胞实例分割。全片、视野和细胞标注属于不同计数单位，该数据集的公开可用性未核实。

## 笔记


[来源: 手动投喂 · 阅读深度: full-text · 依据: Springer MICCAI 2021 第 117–126 页。正文选读第 2.1–2.2、3.1–3.4、4 节，图 2–3、式 2–4 和表 2。表格见 https://link.springer.com/chapter/10.1007/978-3-030-87199-4_11/tables/2]
