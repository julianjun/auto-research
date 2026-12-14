---
id: L010
title: 细胞与切片的单实例特征是否被直接消融
route: same-track
queries:
- Virchow
- patch tokens histopathology
- DINOv2 embeddings pooling
- blood cell representations
- whole slide image classification multiple instance learning CLS
abstraction: null
sources: [arxiv, openreview]
source_status:
  arxiv:
    ok: 4
    network_error: 1
  openreview:
    ok: 2
    network_error: 3
year_from: 2023
obs: []
idea: null
n_results: 57
picked: [1, 2, 6, 18, 20]
screened: true
created: "2026-12-14T22:35:34+08:00"
author: codex_coder
warnings:
- openreview 对查询“patch tokens histopathology”network_error
- openreview 对查询“blood cell representations”network_error
- arxiv 对查询“whole slide image classification multiple instance learning CLS”network_error
- openreview 对查询“whole slide image classification multiple instance learning CLS”network_error
screened_at: "2026-12-14T22:36:20+08:00"
---

# 检索日志 L010：细胞与切片的单实例特征是否被直接消融

- 路线：**same-track**
- 查询：`Virchow`；`patch tokens histopathology`；`DINOv2 embeddings pooling`；`blood cell representations`；`whole slide image classification multiple instance learning CLS`
- 数据源：arxiv(ok×4,network_error×1)，openreview(ok×2,network_error×3)
- 结果：57 篇（去重后），完整数据见 `results.jsonl`
- ⚠️ openreview 对查询“patch tokens histopathology”network_error
- ⚠️ openreview 对查询“blood cell representations”network_error
- ⚠️ arxiv 对查询“whole slide image classification multiple instance learning CLS”network_error
- ⚠️ openreview 对查询“whole slide image classification multiple instance learning CLS”network_error

## 结果（按综合得分）

| # | 标题 | 年份 | 发表 | 标记 | 来源 |
|---|---|---|---|---|---|
| 1 | [Virchow2: Scaling Self-Supervised Mixed Magnification Models in Pathology](https://openreview.net/forum?id=RSpXNMnu4n) | 2024 | CoRR 2024 |  | openreview |
| 2 | [Virchow: A Million-Slide Digital Pathology Foundation Model](https://arxiv.org/abs/2309.07778) | 2023 | arXiv | preprint | arxiv |
| 3 | [Elicitation format changes zero-shot classification accuracy in a medical vision-language model: a two-center ](https://arxiv.org/abs/2611.28997) | 2026 | arXiv | preprint | arxiv |
| 4 | [Patch-Level DINOv2 Scoring for Gravitational-Wave Glitch Detection: Breaking the Signal Dilution Barrier via V](https://arxiv.org/abs/2606.09933) | 2026 | arXiv | preprint | arxiv |
| 5 | [LMK $>$ CLS: Landmark Pooling Improves Long-Context Dense Embeddings](https://openreview.net/forum?id=f9ctOLPWM3) | 2026 | ACL ARR 2026 May Submission | not-accepted | openreview |
| 6 | [Domain-invariant Representation Learning via Segment Anything Model for Blood Cell Classification](https://arxiv.org/abs/2408.07467) | 2024 | arXiv | preprint | arxiv |
| 7 | [Why Mean Pooling Works: Quantifying Second-Order Collapse in Text Embeddings](https://openreview.net/forum?id=t9YqJc8zXe) | 2026 | ACL (1) 2026 | ACL | openreview |
| 8 | [Beyond Classification: Pathology Foundation Models as Detection Encoders for Mitotic Figures](https://arxiv.org/abs/2607.28007) | 2026 | COMPAYL 2026 |  | arxiv,openreview |
| 9 | [Comparing Computational Pathology Foundation Models using Representational Similarity Analysis](https://arxiv.org/abs/2509.15482) | 2025 | ML4H 2025 Poster |  | arxiv,openreview |
| 10 | [Parameter-efficient fine-tuning (PEFT) of Vision Foundation Models for Atypical Mitotic Figure Classification](https://arxiv.org/abs/2509.16935) | 2025 | arXiv | preprint | arxiv |
| 11 | [Diagnosing Verbalized Confidence in a Medical Vision-Language Model for Selective Prediction on Colorectal His](https://arxiv.org/abs/2611.28993) | 2026 | arXiv | preprint | arxiv |
| 12 | [Sensitivity Limits and Operational Threshold Calibration for DINOv2-based Gravitational-Wave Glitch Characteri](https://arxiv.org/abs/2606.06237) | 2026 | arXiv | preprint | arxiv |
| 13 | [Enhancing Blood Cells Classification using Hybrid Quantum Neural Networks](https://arxiv.org/abs/2605.23324) | 2026 | arXiv | preprint | arxiv |
| 14 | [STREAM: Stochastic Riemannian Flow Matching with Anisotropic Decoder for Digital Histopathology Image Generati](https://arxiv.org/abs/2606.07036) | 2026 | arXiv | preprint ★spotlight 自称:NeurIPS | arxiv |
| 15 | [From Pixels to Patches: Pooling Strategies for Earth Embeddings](https://openreview.net/forum?id=oPfOVLFIrU) | 2026 | ML4RS @ ICLR 2026 (Main) | ICLR | openreview |
| 16 | [Linearized MIL Attention Reveals a Traversable Direction in the Virchow2 Embedding Space](https://openreview.net/forum?id=0clGvkoeoQ) | 2026 | COMPAYL 2026 |  | openreview |
| 17 | [Frozen Foundation-Model Embeddings Discard Small-Lesion Signal in Chest Radiography: Implications for Pre-Depl](https://arxiv.org/abs/2606.11606) | 2026 | arXiv | preprint | arxiv |
| 18 | [Robust White Blood Cell Classification with Stain-Normalized Decoupled Learning and Ensembling](https://arxiv.org/abs/2603.01976) | 2026 | arXiv | preprint | arxiv |
| 19 | [Recursive Attentive Pooling For Extracting Speaker Embeddings From Multi-Speaker Recordings](https://openreview.net/forum?id=D3BQjpPge1) | 2024 | CoRR 2024 |  | openreview |
| 20 | [PRISM: A Multi-Modal Generative Foundation Model for Slide-Level Histopathology](https://arxiv.org/abs/2405.10254) | 2024 | arXiv | preprint | arxiv |
| 21 | [Automated Histopathology Report Generation via Pyramidal Feature Extraction and the UNI Foundation Model](https://arxiv.org/abs/2602.16422) | 2026 | arXiv | preprint | arxiv |
| 22 | [A Shared Encoder Is Not a Shared Task: Conditional Comparison for Deep Expert Pools](https://arxiv.org/abs/2609.27866) | 2026 | arXiv | preprint | arxiv |
| 23 | [Embeddings as epistemic states: Limitations on the use of pooling operators for accumulating knowledge](https://openreview.net/forum?id=8vqorDaEhB) | 2024 | Int. J. Approx. Reason. 2024 |  | openreview |
| 24 | [MS-YOLO: A Multi-Scale Model for Accurate and Efficient Blood Cell Detection](https://arxiv.org/abs/2506.03972) | 2025 | arXiv | preprint | arxiv |
| 25 | [Correction to: Tumour origin and R1 rates in pancreatic resections: towards consilience in pathology reporting](https://openreview.net/forum?id=k8Oefa5Vww) |  | Virchows Archiv |  | openreview |
| 26 | [FMDNN: A Fuzzy-guided Multi-granular Deep Neural Network for Histopathological Image Classification](https://arxiv.org/abs/2407.15312) | 2024 | IEEE Transactions on Fuzzy Systems ( Ear |  | arxiv |
| 27 | [Beyond Compression: Quantifying Spectral Accessibility in Vision Representations](https://arxiv.org/abs/2606.03795) | 2026 | arXiv | preprint | arxiv |
| 28 | [GPU-parallel flicker spectroscopy of red blood cell populations](https://arxiv.org/abs/2612.02317) | 2026 | arXiv | preprint | arxiv |
| 29 | [Ensemble of Pathology Foundation Models for Fine-Grained Histologic Classification of Glioma](https://openreview.net/forum?id=XSOIw7RNXA) | 2026 | Submitted to BraTS-Path 2026 | not-accepted | openreview |
| 30 | [C-LiTE: A Lightweight Foundation Model for Cellular feature learning in Histopathology](https://arxiv.org/abs/2611.26316) | 2026 | arXiv | preprint | arxiv |
| 31 | [Predicting Radiologist Expertise from 3D Gaze Patterns During CT Interpretation](https://arxiv.org/abs/2608.23836) | 2026 | arXiv | preprint 自称:MICCAI | arxiv |
| 32 | [Domain-incremental White Blood Cell Classification with Privacy-aware Continual Learning](https://arxiv.org/abs/2503.19819) | 2025 | arXiv | preprint | arxiv |
| 33 | [GeMM-GAN: A Multimodal Generative Model Conditioned on Histopathology Images and Clinical Descriptions for Gen](https://arxiv.org/abs/2601.15392) | 2026 | arXiv | preprint | arxiv |
| 34 | [DINO-QPM: Adapting Visual Foundation Models for Globally Interpretable Image Classification](https://arxiv.org/abs/2604.07166) | 2026 | arXiv | preprint 自称:CVPR | arxiv |
| 35 | [RedDino: A foundation model for red blood cell analysis](https://arxiv.org/abs/2508.08180) | 2025 | arXiv | preprint | arxiv |
| 36 | [Beyond Frozen Features: Block Expansion of Pathology Foundation Models for Glioblastoma Sub-Region Classificat](https://openreview.net/forum?id=aFum4MYmdI) | 2026 | Submitted to BraTS-Path 2026 | not-accepted | openreview |
| 37 | [TAP-Path: Task-Adaptive Structural and Token Pruning for Efficient and Trustworthy Pathology Foundation Models](https://arxiv.org/abs/2609.04071) | 2026 | arXiv | preprint | arxiv |
| 38 | [Similar Is Not Useful: Selecting In-Context Demonstrations by Closed-Loop Utility](https://arxiv.org/abs/2611.22295) | 2026 | arXiv | preprint | arxiv |
| 39 | [Pooling-first Spatiotemporal Aggregation via Positional Embeddings for Efficient IVUS Segmentation](https://openreview.net/forum?id=MVa1vWpyWx) | 2026 | MIDL 2026 - Short Papers Poster |  | openreview |
| 40 | [Synergizing Deep Learning and Biological Heuristics for Extreme Long-Tail White Blood Cell Classification](https://arxiv.org/abs/2603.16249) | 2026 | arXiv | preprint | arxiv |

（其余 17 篇见 results.jsonl）

## 筛选记录

<!-- 用 `rh lit pick L010 <序号> --why "..."` 记录每篇入选理由；全部看完后 `rh lit pick L010 --done`。 -->
- #1 Virchow2: Scaling Self-Supervised Mixed Magnification Models in Pathology（CoRR 2024 2024）— 追查 Virchow 与 PRISM 的病例读出，同步检索白细胞跨域及颜色处理。
- #2 Virchow: A Million-Slide Digital Pathology Foundation Model（arXiv 2023）— 追查 Virchow 与 PRISM 的病例读出，同步检索白细胞跨域及颜色处理。
- #6 Domain-invariant Representation Learning via Segment Anything Model for Blood Cell Classification（arXiv 2024）— 追查 Virchow 与 PRISM 的病例读出，同步检索白细胞跨域及颜色处理。
- #18 Robust White Blood Cell Classification with Stain-Normalized Decoupled Learning and Ensembling（arXiv 2026）— 追查 Virchow 与 PRISM 的病例读出，同步检索白细胞跨域及颜色处理。
- #20 PRISM: A Multi-Modal Generative Foundation Model for Slide-Level Histopathology（arXiv 2024）— 追查 Virchow 与 PRISM 的病例读出，同步检索白细胞跨域及颜色处理。

## 结论

- （这一轮检索告诉了我们什么？哪些方向已被做过？哪些跨域机制值得借鉴？）
