---
id: "CARD:koch2024-dinobloom-foundation-model-generalizabl"
title: "DinoBloom: A Foundation Model for Generalizable Cell Embeddings in Hematology"
authors:
- Valentin Koch
- Sophia J. Wagner
- Salome Kazeminia
- Ece Sancar
- Matthias Hehr
- Julia Schnabel
- Tingying Peng
- Carsten Marr
year: 2024
venue: MICCAI
doi: 10.1007/978-3-031-72390-2_49
arxiv_id: "2404.05022"
url: "https://papers.miccai.org/miccai-2024/230-Paper3584.html"
code_url: "https://github.com/marrlab/DinoBloom"
tags: [baseline, same-track]
abstraction_tags: []
verified: verified
source: web WR-001
projects: [.]
status: complete
created: "2026-12-11T22:34:18+08:00"
updated: "2026-12-11T22:36:55+08:00"
author: codex_coder
honor: poster
evidence: full-text｜主文通读，§2–5、表1–3、图3。MICCAI 2024 官方日程 T-PM-064。
bibliography_evidence:
- "https://papers.miccai.org/miccai-2024/230-Paper3584.html"
- "https://conferences.miccai.org/2024/files/downloads/MICCAI2024-Detailed-Oral-and-Poster-Program.pdf"
- "https://doi.org/10.1007/978-3-031-72390-2_49"
card_scope: algo_full
read_depth: full-text+code
evidence_loc: "full-text+code｜MICCAI 2024 §2–5，图 1、3，表 1–3。https://github.com/marrlab/DinoBloom/blob/6c5e86de45a1c40649b61ed0b8b6d50afa363bfc/dinov2/eval/general_patch_eval.py#L148-L166。WR-043 本地核对。图 1、§2–3、表 2–3、图 3。代码 6c5e86d。"
depth_gap: null
---

# DinoBloom: A Foundation Model for Generalizable Cell Embeddings in Hematology

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
把多种血涂片中的单细胞转成可供分类和病人分型复用的特征。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
【推断】在新队列用标注学得的边界越好，特征对冻结边界的迁移也可能越好。

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
以 DINOv2 初始化，在血细胞上继续无标签训练，去掉全局与局部裁剪间的损失。用近邻、线性头和注意力多实例聚合评估。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
§2 的 INT 当时仍为内部队列，§3 明确排除 Acevedo。表2 的外部表征评估不足以支持固定异源头，图3 的主成分可视化无分割量化。 输入 224。原文没有密集任务定量消融。13 个来源包括全部留出的 Acevedo。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
血细胞自监督续训后，以固定特征分别训练下游读出。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/marrlab/DinoBloom
§3、表1 自监督续训用 8×A100-SXM4-40GB，S/B/L/G 分别 1:30/0:45/1:00/4:00 小时。
13 个来源的集合，含 AML Hehr、BMC、AML Matek、Raabin、INT 等，Acevedo 只作下游。
表2 DinoBloom-S，Acevedo 线性 wF1=90.1、bAcc=84.5，AML Hehr ABMIL wF1=93.0±3.0、bAcc=92.3±3.4。表3 BMC 21 类线性 wF1=85.7、Acc=85.9、bAcc=71.4。 Acevedo 的 1-NN 加权 F1，DinoBloom 对同型 DINOv2，S 型 86.4 对 72.9，B 型 87.4 对 71.9。骨髓线性平衡准确率 S 型 71.4，G 型 69.3。
作者评测脚本按标签分层划五折。不能据此断言每折按患者隔离，也不能用它回答固定源域分类头能否直接迁移。DinoBloom 版本 6c5e86d，general_patch_eval.py 第 148–166、230–247 行。论文去掉全局与局部裁剪间的损失，见 custom.yaml 第 85 行和 ssl_meta_arch.py 第 348 行。 6c5e86d 的 custom.yaml 第 47、53、85 行和 ssl_default_config.yaml 第 49、115 行。全局视图为 224，默认分支有垂直翻转及旋转，居中选 Sinkhorn，KoLeo 权重继承 0.1。ssl_meta_arch.py 第 203–218、348–415 行按局部裁剪数决定是否计局部项，数目仍进全局损失分母，iBOT 另计。未取得发布模型训练日志。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
Acevedo 留出于预训练，其探针仍用下游标注。

## 笔记


[来源: WR-001 · 阅读深度: full-text+code · 依据: full-text+code｜MICCAI 2024 §2–5，图 1、3，表 1–3。https://github.com/marrlab/DinoBloom/blob/6c5e86de45a1c40649b61ed0b8b6d50afa363bfc/dinov2/eval/general_patch_eval.py#L148-L166。WR-043 本地核对。图 1、§2–3、表 2–3、图 3。代码 6c5e86d。]
