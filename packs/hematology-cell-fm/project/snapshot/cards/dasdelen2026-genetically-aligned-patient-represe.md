---
id: "CARD:dasdelen2026-genetically-aligned-patient-represe"
title: Genetically Aligned Patient Representations Improve Hematological Diagnosis
authors:
- Muhammed Furkan Dasdelen
- Fatih Ozlugedik
- Ilaria Looser
- Rao Muhammad Umer
- Christian Pohlkamp
- Carsten Marr
year: 2026
venue: MICCAI
doi: 10.1007/978-3-032-38091-3_30
arxiv_id: "2605.29980"
url: "https://papers.miccai.org/miccai-2026/0418-Paper5759.html"
code_url: "https://github.com/marrlab/GenBloom"
tags: [collision, same-track]
abstraction_tags: []
verified: verified
source: web WR-001
projects: [.]
status: complete
created: "2026-12-11T22:34:18+08:00"
updated: "2026-12-11T22:36:55+08:00"
author: codex_coder
evidence: full-text｜主文通读，MICCAI正式公开稿§2.1–2.7、§3–4、图2及表1–3，另核官方仓库下游评估脚本说明。
bibliography_evidence:
- "https://papers.miccai.org/miccai-2026/0418-Paper5759.html"
- "https://doi.org/10.1007/978-3-032-38091-3_30"
card_scope: algo_full
read_depth: full-text
evidence_loc: full-text｜主文通读，MICCAI正式公开稿§2.1–2.7、§3–4、图2及表1–3，另核官方仓库下游评估脚本说明。
depth_gap: needs_code_check
---

# Genetically Aligned Patient Representations Improve Hematological Diagnosis

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
一名患者的上百张白细胞图能否浓缩成一个兼有形态和遗传信息的表示？

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
【推断】对患者细胞随机抽样后仍能保留分型信号，共享疾病亚型的患者间具有可对齐的遗传和形态特征。

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
GenBloom冻结DinoBloom-B，用无位置编码的Transformer聚合患者细胞，通过多次抽样和遮盖细胞预训练。再用疾病类别监督对比学习，把患者图像、核型和突变放到共享空间并重建遗传特征。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
图像预训练用院内1634人。APL-AML与AMH有各自训练和测试划分，分类依赖本任务标签。【核查】官方仓库提供下游复现和权重，未据此确认院内预训练集可完整公开重建。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
以遮盖细胞和跨模态对比目标学习患者表征。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/marrlab/GenBloom
【原文】患者级图像预训练1×NVIDIA H100 80GB，100轮，批量64，时长unknown。
院内慕尼黑白血病实验室队列、AML-Hehr、APL-AML、cAItomorph及其AML与健康人子集AMH
表3，AML-Hehr五分类聚合器消融，逻辑回归bAcc，GenBloom-V初始化=0.83±0.03，随机初始化=0.82±0.03，均值池化=0.78±0.04。表2，cAItomorph外域涂片→突变检索F1，JAK2=0.57±0.04，NPM1=0.08±0.04。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
患者聚合器与遗传特征的关系在不同突变上的检索表现有差异。

## 笔记


[来源: WR-001 · 阅读深度: full-text · 依据: full-text｜主文通读，MICCAI正式公开稿§2.1–2.7、§3–4、图2及表1–3，另核官方仓库下游评估脚本说明。]
