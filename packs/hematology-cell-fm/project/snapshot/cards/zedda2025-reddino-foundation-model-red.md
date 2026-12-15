---
id: "CARD:zedda2025-reddino-foundation-model-red"
title: "RedDino: A Foundation Model for Red Blood Cell Analysis"
authors: [Luca Zedda, Andrea Loddo, Cecilia Di Ruberto, Carsten Marr]
year: 2025
venue: MICCAI
doi: 10.1007/978-3-032-04965-0_42
arxiv_id: "2508.08180"
url: "https://papers.miccai.org/miccai-2025/0758-Paper4083.html"
code_url: "https://github.com/Snarci/RedDino"
tags: [baseline, same-track]
abstraction_tags: []
verified: verified
source: web WR-001
projects: [.]
status: complete
created: "2026-12-11T22:34:18+08:00"
updated: "2026-12-11T22:36:55+08:00"
author: codex_coder
evidence: full-text｜主文通读，arXiv v1正文§1–4、图2与表1–2，另核MICCAI论文页和官方仓库。
bibliography_evidence:
- "https://papers.miccai.org/miccai-2025/0758-Paper4083.html"
- "https://doi.org/10.1007/978-3-032-04965-0_42"
card_scope: algo_full
read_depth: full-text+code
evidence_loc: "full-text+code｜MICCAI 2025 §2–3，图 1–2，表 1–2。https://github.com/Snarci/RedDino/blob/65d138039af323c23b4966caa322e0f00317861b/train/dinov2/train/ssl_meta_arch.py#L388。WR-043 本地核对。§2.1–3.1、图 2、表 1–2。代码 65d1380。"
depth_gap: null
---

# RedDino: A foundation model for red blood cell analysis

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
如何在制片和显微镜变化下分辨相似的红细胞形态？

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
【推断】保留邻近细胞能提供相对形态参照，收益可以迁移到其他来源。

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
对涂片图块进行自监督训练，去掉局部裁剪与KoLeo正则，改用Sinkhorn–Knopp居中。冻结后用线性分类器和近邻法，在Elsafty四个来源中逐一单源训练、其余来源分别测试。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
开发时用过Elsafty来源1→2选配置，Chula和DSE采用各自内部五折。【核查】预训练含白细胞图像，不能据此称其从未见过白细胞。§2.1和§2.2均引用数据文献[20]，DSE是否完全排除在预训练外需核清。 作者给出异常细胞受抑的解释，图 2 没有按异常类给出召回。Chula 在此文用于评测。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
保留全局细胞形态的自监督裁剪与居中策略。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/Snarci/RedDino
【原文】2×NVIDIA A100 80GB，各模型2000次迭代，small/base/large批量512/384/256，时长unknown。
18个公开来源，测试Elsafty、Chula、DSE
表1，Elsafty四来源单源训练跨源测试，线性探针wF1/bAcc（%），RedDino base=88.1±4.9/89.3±4.7，RedDino large=88.5±5.5/89.1±5.2，DINOv2 large=86.0±5.6/87.2±4.6。表2，DSE域内五折bAcc（%），RedDino large=60.1±4.8，DinoBloom-L=60.7±3.6。 Elsafty 来源 1 训练、来源 2 测试，图 2 各配置的加权 F1 包括单细胞 88.9、去局部裁剪 89.4、图块 90.8、无 KoLeo 92.2、Sinkhorn 92.9。
公开的小模型配置把局部裁剪数设为 1，但损失分支要求大于 1。单看配置容易误判。RedDino 版本 65d1380，部署配置 1_gpu/s.yaml 第 49、71、115 行另见 KoLeo 权重为零、Sinkhorn-Knopp 居中。五折脚本 general_fixed_split_patch_eval_no_save_kfold.py 第 303–308 行使用训练折拟合。公开代码不能替代原跑次日志。 部署配置第 123–128 行和 augmentations.py 第 292–355、400–438 行使用 SomeOf 选择候选增强，不能理解为每幅图同时使用 32 种。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
Elsafty 四个来源按单源训练、其余来源直测，报告平衡准确率。

## 笔记


[来源: WR-001 · 阅读深度: full-text+code · 依据: full-text+code｜MICCAI 2025 §2–3，图 1–2，表 1–2。https://github.com/Snarci/RedDino/blob/65d138039af323c23b4966caa322e0f00317861b/train/dinov2/train/ssl_meta_arch.py#L388。WR-043 本地核对。§2.1–3.1、图 2、表 1–2。代码 65d1380。]
