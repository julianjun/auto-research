---
id: L009
title: 补查纯读出反例与按实例聚合
route: same-track
queries:
- Revisiting CLS and Patch Token Interaction
- CLS is Not Enough Multi-Label Recognition
- DINOv2 patch pooling histopathology
- spatial tokens whole slide feature aggregation
abstraction: null
sources: [arxiv, openreview]
source_status:
  arxiv:
    empty: 3
    network_error: 1
  openreview:
    ok: 4
year_from: null
obs: []
idea: null
n_results: 22
picked: [1, 2, 5, 14]
screened: true
created: "2026-12-14T22:34:40+08:00"
author: codex_coder
warnings: [arxiv 对查询“spatial tokens whole slide feature aggregation”network_error]
screened_at: "2026-12-14T22:35:04+08:00"
---

# 检索日志 L009：补查纯读出反例与按实例聚合

- 路线：**same-track**
- 查询：`Revisiting CLS and Patch Token Interaction`；`CLS is Not Enough Multi-Label Recognition`；`DINOv2 patch pooling histopathology`；`spatial tokens whole slide feature aggregation`
- 数据源：arxiv(empty×3,network_error×1)，openreview(ok×4)
- 结果：22 篇（去重后），完整数据见 `results.jsonl`
- ⚠️ arxiv 对查询“spatial tokens whole slide feature aggregation”network_error

## 结果（按综合得分）

| # | 标题 | 年份 | 发表 | 标记 | 来源 |
|---|---|---|---|---|---|
| 1 | [[CLS] is Not Enough: Multi-Label Recognition via Patch-Level Inference and Adaptive Aggregation](https://openreview.net/forum?id=TkBXAJ872D) | 2026 | ICML 2026 regular | ICML | openreview |
| 2 | [Revisiting [CLS] and Patch Token Interaction in Vision Transformers](https://openreview.net/forum?id=xs9xwFphLy) | 2026 | ICLR 2026 Poster | ICLR | openreview |
| 3 | [From patch-level to ROI-level deep feature representations for breast histopathology classification](https://openreview.net/forum?id=tBKUTc3Frs) | 2019 | Medical Imaging: Digital Pathology 2019 |  | openreview |
| 4 | [SlideTTT: Slide-Specific Test-Time Training for Generalizable Whole-Slide Images Analysis](https://openreview.net/forum?id=iu3jwnPmO8) | 2027 | ICLR 2027 Conference Submission | not-accepted | openreview |
| 5 | [Beyond [CLS] Token: Query-Driven Token-Level Forgery Purification for Generalizable Deepfake Detection](https://openreview.net/forum?id=NPOodAnibL) | 2026 | CVPR 2026 | CVPR | openreview |
| 6 | [A self-supervised framework for learning whole slide representations](https://openreview.net/forum?id=JHZfCc0kt5) | 2024 | CoRR 2024 |  | openreview |
| 7 | [In Pursuit of Causal Label Correlations for Multi-label Image Recognition](https://openreview.net/forum?id=ISw4qNB3VF) | 2024 | NeurIPS 2024 poster | NeurIPS | openreview |
| 8 | [Scalable Generation of Spatial Transcriptomics from Histology Images via Whole-Slide Flow Matching](https://openreview.net/forum?id=K1pFEwN1zx) | 2025 | ICML 2025 spotlightposter | ICML | openreview |
| 9 | [Tissue Microenvironment as an Additional Prior for Visual Representation Learning in Histopathology](https://openreview.net/forum?id=iFNY9Omyjk) | 2026 | ICLR 2026 Conference Withdrawn Submissio | not-accepted | openreview |
| 10 | [WEAVE: Adaptive Patchification for Gigapixel Whole-Slide Images](https://openreview.net/forum?id=Vzm3Vb6hXm) | 2027 | ICLR 2027 Conference Submission | not-accepted | openreview |
| 11 | [Col-Ln: Fixing Early-Layer [CLS] Errors in Vision Transformer Token Pruning](https://openreview.net/forum?id=tiTITPasRY) |  | Accepted by TMLR |  | openreview |
| 12 | [Unraveling the Impact of Density and Noise on Symbol Recognition in Engineering Drawings](https://openreview.net/forum?id=EcuE4jmCTO) | 2024 | IS 2024 |  | openreview |
| 13 | [Training-Free Histopathology Classification via Confidence-Filtered DINOv2 Retrieval](https://openreview.net/forum?id=cxQ7Er5Guc) | 2026 | DEMI 2026 Poster |  | openreview |
| 14 | [Register and [CLS] tokens induce a decoupling of local and global features in large ViTs](https://openreview.net/forum?id=KhavyzO9kK) | 2025 | NeurIPS 2025 poster | NeurIPS | openreview |
| 15 | [Deep Multimodal Case-Based Retrieval for Large Histopathology Datasets](https://openreview.net/forum?id=NNz0dl8ngw) | 2017 | Patch-MI@MICCAI 2017 | MICCAI | openreview |
| 16 | [Employing Contrastive Strategies for Multi-label Textual Emotion Recognition](https://openreview.net/forum?id=4ouYztPWzw) | 2022 | IIP 2022 |  | openreview |
| 17 | [PATCH](https://openreview.net/forum?id=WRcfZyF1sW) |  | Proceedings of the ACM on Interactive, M |  | openreview |
| 18 | [Nine Dimensions Are Enough for Patch-Level Classification with Histopathology Foundation Model Embeddings](https://openreview.net/forum?id=GcQFQ8DlXB) | 2026 | EMA 2026 Poster |  | openreview |
| 19 | [RecastPrune: Rethinking Token Selection and Information Retention in Visual Token Pruning](https://openreview.net/forum?id=zaD1Gzi2T9) | 2027 | ICLR 2027 Conference Submission | not-accepted | openreview |
| 20 | [Probing Perturbation Invariance in DINOv2: Mechanistic Gaps Between Real and Generated Image Representations](https://openreview.net/forum?id=DsMBY2RCeV) | 2026 | Mech Interp Workshop ICML 2026 Virtualpo | workshop | openreview |
| 21 | [Multi-Label Activity Recognition using Activity-specific Features](https://openreview.net/forum?id=tHXWwrNpvj) | 2020 | CoRR 2020 |  | openreview |
| 22 | [FALFormer: Feature-aware Landmarks self-attention for Whole-slide Image Classification](https://openreview.net/forum?id=gJ3A325is5) | 2024 | CoRR 2024 |  | openreview |

## 筛选记录

<!-- 用 `rh lit pick L009 <序号> --why "..."` 记录每篇入选理由；全部看完后 `rh lit pick L009 --done`。 -->
- #1 [CLS] is Not Enough: Multi-Label Recognition via Patch-Level Inference and Adaptive Aggregation（ICML 2026 regular 2026）— 对照一般 ViT 交互、多标签和跨域场景。以会议原文和轨道实际核对为准。
- #2 Revisiting [CLS] and Patch Token Interaction in Vision Transformers（ICLR 2026 Poster 2026）— 对照一般 ViT 交互、多标签和跨域场景。以会议原文和轨道实际核对为准。
- #5 Beyond [CLS] Token: Query-Driven Token-Level Forgery Purification for Generalizable Deepfake Detection（CVPR 2026 2026）— 对照一般 ViT 交互、多标签和跨域场景。以会议原文和轨道实际核对为准。
- #14 Register and [CLS] tokens induce a decoupling of local and global features in large ViTs（NeurIPS 2025 poster 2025）— 对照一般 ViT 交互、多标签和跨域场景。以会议原文和轨道实际核对为准。

## 结论

- （这一轮检索告诉了我们什么？哪些方向已被做过？哪些跨域机制值得借鉴？）
