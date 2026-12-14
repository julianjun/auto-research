---
id: "CARD:zedda2026-qg-mil-gated-transformer"
title: "QG-MIL: A Gated Transformer Aggregator for Domain-Agnostic Multiple Instance Learning in Medical Imaging"
authors:
- Luca Zedda
- Davide Antonio Mura
- Cecilia Di Ruberto
- Maurizio Atzori
- Muhammed Furkan Dasdelen
- Carsten Marr
- Andrea Loddo
year: 2026
venue: MICCAI
doi: 10.1007/978-3-032-38224-5_42
arxiv_id: "2606.20027"
url: "https://papers.miccai.org/miccai-2026/0839-Paper3611.html"
code_url: "https://github.com/unica-visual-intelligence-lab/QG-MIL"
tags: [baseline, same-track]
abstraction_tags: []
verified: verified
source: web WR-001
projects: [.]
status: complete
created: "2026-12-11T22:34:19+08:00"
updated: "2026-12-11T22:36:55+08:00"
author: codex_coder
evidence: full-text｜主文通读，核对 §3 实验协议、Table 3、§4、会议页 DOI 和官方代码仓库。表 3 称 macro F1，正文对 cAItomorph 又称 weighted F1，因此不引用该列。
bibliography_evidence:
- "https://papers.miccai.org/miccai-2026/0839-Paper3611.html"
- "https://doi.org/10.1007/978-3-032-38224-5_42"
card_scope: algo_full
read_depth: full-text
evidence_loc: full-text｜主文通读，核对 §3 实验协议、Table 3、§4、会议页 DOI 和官方代码仓库。表 3 称 macro F1，正文对 cAItomorph 又称 weighted F1，因此不引用该列。
depth_gap: needs_code_check
---

# QG-MIL: A Gated Transformer Aggregator for Domain-Agnostic Multiple Instance Learning in Medical Imaging

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
汇总一名病人的细胞时，怎样减少少数图像占据过大权重造成的不稳定？

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
【推断】把注意力分给更多细胞有利于稳健预测，即使某些疾病的关键细胞非常少。

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
冻结图像编码器，按注意力头规范化查询与键，学习控制每个头或特征的输出，再对细胞加权汇总。每个队列单独训练，以固定留出的 20% 病人测试。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
小队列中完整门控可能增大方差。【核查】跨任务共享架构并未固定一套分类器外测。文中 AML-Hehr 写 129 人五类，TCIA 另有 60 名对照。cAItomorph 使用 2,043 人，公开部分仅 409 人。官方仓库仅含模型定义。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
对多头注意力的查询、键进行规范化，并学习门控聚合实例。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/unica-visual-intelligence-lab/QG-MIL
【原文 §4】NVIDIA A100 PCIe 80 GB，数量与时长未报。QG-MIL 每袋 512、1024 个实例的推理分别约 7、18 GFLOPs。
AML-Hehr、APL-AML、cAItomorph、MSK Breast、LungHist700、Prostate Cancer。
【原文 Table 3】APL-AML，冻结 DinoBloom-S，患者级 macro-F1（%），ABMIL=59.01±6.8，Transformer=64.44±6.8，QG-MIL=59.01±14.7，QG-MIL Deep=69.51±5.1。标准差取五个折模型在同一测试集上的表现。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
各患者队列分别训练，固定留出患者用于测试。

## 笔记


[来源: WR-001 · 阅读深度: full-text · 依据: full-text｜主文通读，核对 §3 实验协议、Table 3、§4、会议页 DOI 和官方代码仓库。表 3 称 macro F1，正文对 cAItomorph 又称 weighted F1，因此不引用该列。]
