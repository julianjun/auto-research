---
id: L017
title: T038 视觉预训练与密集特征核查
route: same-track
queries:
- DINO pretraining dense local features
- vision transformers outlier patch artifacts
- dense self supervised learning object detection
abstraction: null
sources: [openalex, crossref]
source_status:
  openalex:
    rate_limited: 3
  crossref:
    ok: 3
year_from: null
obs: []
idea: null
n_results: 15
picked: [12]
screened: true
created: "2026-12-15T19:43:02+08:00"
author: codex_coder
warnings:
- openalex 对查询“DINO pretraining dense local features”rate_limited（可设置 OPENALEX_API_KEY）
- openalex 对查询“vision transformers outlier patch artifacts”rate_limited（可设置 OPENALEX_API_KEY）
- openalex 对查询“dense self supervised learning object detection”rate_limited（可设置 OPENALEX_API_KEY）
screened_at: "2026-12-15T19:46:27+08:00"
---

# 检索日志 L017：T038 视觉预训练与密集特征核查

- 路线：**same-track**
- 查询：`DINO pretraining dense local features`；`vision transformers outlier patch artifacts`；`dense self supervised learning object detection`
- 数据源：openalex(rate_limited×3)，crossref(ok×3)
- 结果：15 篇（去重后），完整数据见 `results.jsonl`
- ⚠️ openalex 对查询“DINO pretraining dense local features”rate_limited（可设置 OPENALEX_API_KEY）
- ⚠️ openalex 对查询“vision transformers outlier patch artifacts”rate_limited（可设置 OPENALEX_API_KEY）
- ⚠️ openalex 对查询“dense self supervised learning object detection”rate_limited（可设置 OPENALEX_API_KEY）

## 结果（按综合得分）

| # | 标题 | 年份 | 发表 | 标记 | 来源 |
|---|---|---|---|---|---|
| 1 | [LEG-DINO: Local-Evidence-Governed DINO Fusion for Reliable Dense Prediction in Medical Image Segmentation](https://doi.org/10.2139/ssrn.7299983) | 2026 |  | preprint | crossref |
| 2 | [Efficient Patch Pruning for Vision Transformers via Patch Similarity](https://doi.org/10.20944/preprints202504.0596.v1) | 2025 |  | preprint | crossref |
| 3 | [Self-supervised learning of object-centric representations with multi-object detection and segmentation](https://doi.org/10.70675/308e93b7z59d2z4ebfz9423z86a206c816a1) |  |  | preprint | crossref |
| 4 | [Reducing Computational Complexity in Vision Transformers Using Patch Slimming](https://doi.org/10.31224/4452) | 2025 |  | preprint | crossref |
| 5 | [DINO-Based Vision Transformers for Ultrasonic Flaw Detection Without Pretraining](https://doi.org/10.1109/ius62466.2026.11774250) | 2026 | 2026 IEEE International Ultrasonics Symp |  | crossref |
| 6 | [Self-Supervised Structure Learning for Crack Detection](https://doi.org/10.1201/9781003252948-5) | 2023 | Deep Learning for Crack-Like Object Dete |  | crossref |
| 7 | [VCE-DINO: Robust Video Capsule Endoscopy Anatomy Recognition via DINO Pretraining and Imbalance-Aware Learning](https://doi.org/10.1109/mipr70517.2026.00027) | 2026 | 2026 IEEE 9th International Conference o |  | crossref |
| 8 | [Towards Improved Patch Embeddings for Geospatial Vision Transformers](https://doi.org/10.22541/essoar.173463107.72488027/v1) | 2024 |  | preprint | crossref |
| 9 | [Region-Aware Contrastive Learning for Object Detection: A Unified Approach Combining Self-Supervised and Super](https://doi.org/10.2139/ssrn.5219979) | 2025 |  | preprint | crossref |
| 10 | [ORQ-ViT: Outlier resilient Post Training Quantization for vision transformers via outlier decomposition](https://doi.org/10.1016/j.sysarc.2025.103530) | 2025 | Journal of Systems Architecture |  | crossref |
| 11 | [Advc: Adversarial Dense Video Captioning with Unsupervised Pretraining](https://doi.org/10.2139/ssrn.4835759) | 2024 |  | preprint | crossref |
| 12 | [Understanding Outlier-tokens in Vision Transformers: The Scratchpad Hypothesis and an Outlier-Window Attention](https://doi.org/10.2139/ssrn.6581885) | 2026 |  | preprint | crossref |
| 13 | [Disentangled Self-Supervised Video Camouflaged Object Detection and Salient Object Detection](https://doi.org/10.2139/ssrn.5230657) | 2025 |  | preprint | crossref |
| 14 | [Dense Benthic Maps of Mesophotic Coral Ecosystems from Legacy Point Counts Using DINO Vision Transformer Featu](https://doi.org/10.3390/jmse14232318) | 2026 | Journal of Marine Science and Engineerin |  | crossref |
| 15 | [Recyclable Solid Waste Material Detection Using a Self-Paced Learning Algorithm: A Novel Approach for Boosting](https://doi.org/10.2139/ssrn.4493019) | 2023 |  | preprint | crossref |

## 筛选记录

<!-- 用 `rh lit pick L017 <序号> --why "..."` 记录每篇入选理由；全部看完后 `rh lit pick L017 --done`。 -->
- #12 Understanding Outlier-tokens in Vision Transformers: The Scratchpad Hypothesis and an Outlier-Window Attention Mechanism（ 2026）— 题名直接涉及异常图块，预印本只作核查线索，未据此断定血细胞存在异常。

## 结论

- （这一轮检索告诉了我们什么？哪些方向已被做过？哪些跨域机制值得借鉴？）
