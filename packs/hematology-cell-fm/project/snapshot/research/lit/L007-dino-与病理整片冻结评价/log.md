---
id: L007
title: DINO 与病理整片冻结评价
route: same-track
queries: [DINOv2, Virchow, whole slide image classification]
abstraction: null
sources: [s2, arxiv, openreview]
source_status:
  s2:
    rate_limited: 2
    network_error: 1
  arxiv:
    ok: 2
    network_error: 1
  openreview:
    ok: 2
    network_error: 1
year_from: 2023
obs: []
idea: null
n_results: 16
picked: [1, 4]
screened: true
created: "2026-12-14T22:33:20+08:00"
author: codex_coder
warnings:
- s2 对查询“DINOv2”rate_limited（可设置 S2_API_KEY）
- s2 对查询“Virchow”rate_limited（可设置 S2_API_KEY）
- s2 对查询“whole slide image classification”network_error（可设置 S2_API_KEY）
- arxiv 对查询“whole slide image classification”network_error
- openreview 对查询“whole slide image classification”network_error
screened_at: "2026-12-14T22:33:52+08:00"
---

# 检索日志 L007：DINO 与病理整片冻结评价

- 路线：**same-track**
- 查询：`DINOv2`；`Virchow`；`whole slide image classification`
- 数据源：s2(rate_limited×2,network_error×1)，arxiv(ok×2,network_error×1)，openreview(ok×2,network_error×1)
- 结果：16 篇（去重后），完整数据见 `results.jsonl`
- ⚠️ s2 对查询“DINOv2”rate_limited（可设置 S2_API_KEY）
- ⚠️ s2 对查询“Virchow”rate_limited（可设置 S2_API_KEY）
- ⚠️ s2 对查询“whole slide image classification”network_error（可设置 S2_API_KEY）
- ⚠️ arxiv 对查询“whole slide image classification”network_error
- ⚠️ openreview 对查询“whole slide image classification”network_error

## 结果（按综合得分）

| # | 标题 | 年份 | 发表 | 标记 | 来源 |
|---|---|---|---|---|---|
| 1 | [Virchow2: Scaling Self-Supervised Mixed Magnification Models in Pathology](https://openreview.net/forum?id=RSpXNMnu4n) | 2024 | CoRR 2024 |  | openreview |
| 2 | [General Purpose Image Encoder DINOv2 for Medical Image Registration](https://arxiv.org/abs/2402.15687) | 2024 | arXiv | preprint | arxiv |
| 3 | [DINOv2 Feature Distillation for Recurrent Local-Update Image Classifiers](https://openreview.net/forum?id=TeTIxX7sLm) |  | LIGHT Poster |  | openreview |
| 4 | [Virchow: A Million-Slide Digital Pathology Foundation Model](https://arxiv.org/abs/2309.07778) | 2023 | arXiv | preprint | arxiv |
| 5 | [DINOv2KAN: Kolmogorov–Arnold Network with DINOv2 Vision Transformer for enhanced characterization of Alzheimer](https://openreview.net/forum?id=YuGCFKnZIt) | 2026 | Biomed. Signal Process. Control. 2026 |  | openreview |
| 6 | [DINOv2 Meets Text: A Unified Framework for Image- and Pixel-Level Vision-Language Alignment](https://openreview.net/forum?id=KeWmFfFU0c) | 2024 | CVPR 2025 | CVPR | openreview |
| 7 | [DINOv2 Rocks Geological Image Analysis: Classification, Segmentation, and Interpretability](https://arxiv.org/abs/2407.18100) | 2024 | arXiv | preprint | arxiv |
| 8 | [RoboMP-DINOv2: Prompts, Not Filters for Robust Robot Manipulation](https://arxiv.org/abs/2609.25506) | 2026 | arXiv | preprint | arxiv |
| 9 | [Linearized MIL Attention Reveals a Traversable Direction in the Virchow2 Embedding Space](https://openreview.net/forum?id=0clGvkoeoQ) | 2026 | COMPAYL 2026 |  | openreview |
| 10 | [Optimizing DINOv2 with Registers for Face Anti-Spoofing](https://arxiv.org/abs/2510.17201) | 2025 | arXiv | preprint | arxiv |
| 11 | [Towards General Purpose Vision Foundation Models for Medical Image Analysis: An Experimental Study of DINOv2 o](https://openreview.net/forum?id=EcclbiY3OI) | 2023 | CoRR 2023 |  | openreview |
| 12 | [Beyond Classification: Pathology Foundation Models as Detection Encoders for Mitotic Figures](https://openreview.net/forum?id=Y4T1z6fO4w) | 2026 | COMPAYL 2026 |  | openreview |
| 13 | [Comparative Analysis of Pre-trained Deep Learning Models and DINOv2 for Cushing's Syndrome Diagnosis in Facial](https://arxiv.org/abs/2501.12023) | 2025 | arXiv | preprint | arxiv |
| 14 | [Correction to: Tumour origin and R1 rates in pancreatic resections: towards consilience in pathology reporting](https://openreview.net/forum?id=k8Oefa5Vww) |  | Virchows Archiv |  | openreview |
| 15 | [Comparative Analysis of ImageNet Pre-Trained Deep Learning Models and DINOv2 in Medical Imaging Classification](https://arxiv.org/abs/2402.07595) | 2024 | arXiv | preprint | arxiv |
| 16 | [Ensemble of Pathology Foundation Models for Fine-Grained Histologic Classification of Glioma](https://openreview.net/forum?id=XSOIw7RNXA) | 2026 | Submitted to BraTS-Path 2026 | not-accepted | openreview |

## 筛选记录

<!-- 用 `rh lit pick L007 <序号> --why "..."` 记录每篇入选理由；全部看完后 `rh lit pick L007 --done`。 -->
- #1 Virchow2: Scaling Self-Supervised Mixed Magnification Models in Pathology（CoRR 2024 2024）— 查病理从图内 CLS 与空间特征到病例级汇总，分别核对单块和病例实验。
- #4 Virchow: A Million-Slide Digital Pathology Foundation Model（arXiv 2023）— 查病理从图内 CLS 与空间特征到病例级汇总，分别核对单块和病例实验。

## 结论

- （这一轮检索告诉了我们什么？哪些方向已被做过？哪些跨域机制值得借鉴？）
