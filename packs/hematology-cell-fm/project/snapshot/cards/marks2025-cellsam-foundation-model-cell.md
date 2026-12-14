---
id: "CARD:marks2025-cellsam-foundation-model-cell"
title: "CellSAM: a foundation model for cell segmentation"
authors:
- Markus Marks
- Uriah Israel
- Rohit Dilip
- Qilin Li
- Changhua Yu
- Emily Laubscher
- Ahamed Iqbal
- Elora Pradhan
year: 2025
venue: Nature Methods
doi: 10.1038/s41592-025-02879-w
url: "https://doi.org/10.1038/s41592-025-02879-w"
code_url: "https://github.com/vanvalenlab/cellSAM"
tags: [cross-domain, cross-domain]
abstraction_tags: []
verified: verified
source: web WR-001
projects: [.]
status: complete
created: "2026-12-11T22:34:19+08:00"
updated: "2026-12-11T22:36:55+08:00"
author: codex_coder
evidence: full-text｜主文通读，含 Methods 与扩展图注，核对图 1、2、Extended Data Fig. 1、4–5 和官方仓库的权重说明。未逐项核查单独补充材料。
bibliography_evidence: ["https://doi.org/10.1038/s41592-025-02879-w"]
card_scope: algo_full
read_depth: full-text
evidence_loc: full-text｜主文通读，含 Methods 与扩展图注，核对图 1、2、Extended Data Fig. 1、4–5 和官方仓库的权重说明。未逐项核查单独补充材料。
depth_gap: needs_code_check
---

# CellSAM: a foundation model for cell segmentation

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
面对密集而形态差异大的细胞，怎样省去人手逐个点选的步骤并自动勾出边界？

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
【推断】新图像仍能可靠检出每个细胞的外接框，且一个框足够确定要分出的对象。

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
检测器先和图像编码器一起学习输出一组框，再冻结编码器和掩码解码器，用真值框及掩码训练中间连接层。推理时用预测框自动提示分割。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
形态偏离很大的 SH-SY5Y 少样本微调后仍困难。LIVECell 经过质量筛选，NeurIPS 挑战版另加血液学数据微调。【核查】全细胞实例、白细胞筛选、核与胞质语义分割是不同任务，不能直接对比其成绩。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
检测器产生自动提示框，连接冻结的分割模型。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/vanvalenlab/cellSAM
Methods 的 Model implementation and training 报告通用版 CellFinder 为 8×A100 训练 6 天 12 小时，后续 1×RTX 4090 微调 1 天。Training CellFinder 段另列 8×H100。单张 A6000 测试的 20 张样本平均推理不足 1 秒/图，延迟与细胞数有关。
TissueNet、DeepBacs、BriFiSeg、Cellpose、Omnipose、YeastNet、YeaZ、DSB 2018、H&E 合集、Phase400，另留出 LIVECell，并评测 NeurIPS 细胞分割挑战数据
正文未以表给出该项，Extended Data Fig. 4a 图注明示留出 LIVECell 零样本实例 F1，Cellpose-generalist=0.13、CellSAM-generalist=0.40，非血涂片成绩

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
留出细胞分割数据的实例 F1 需按具体组织与标注口径解读。

## 笔记


[来源: WR-001 · 阅读深度: full-text · 依据: full-text｜主文通读，含 Methods 与扩展图注，核对图 1、2、Extended Data Fig. 1、4–5 和官方仓库的权重说明。未逐项核查单独补充材料。]
