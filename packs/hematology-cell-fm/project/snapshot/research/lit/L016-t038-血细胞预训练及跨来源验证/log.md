---
id: L016
title: T038 血细胞预训练及跨来源验证
route: same-track
queries:
- DinoBloom hematology pretraining
- blood cell foundation model self supervised learning
- morphology blood cell segmentation pretraining
abstraction: null
sources: [openalex, crossref]
source_status:
  openalex:
    rate_limited: 3
  crossref:
    ok: 3
year_from: 2023
obs: []
idea: null
n_results: 15
picked: [4, 7]
screened: true
created: "2026-12-15T19:42:38+08:00"
author: codex_coder
warnings:
- openalex 对查询“DinoBloom hematology pretraining”rate_limited（可设置 OPENALEX_API_KEY）
- openalex 对查询“blood cell foundation model self supervised learning”rate_limited（可设置 OPENALEX_API_KEY）
- openalex 对查询“morphology blood cell segmentation pretraining”rate_limited（可设置 OPENALEX_API_KEY）
screened_at: "2026-12-15T19:46:27+08:00"
---

# 检索日志 L016：T038 血细胞预训练及跨来源验证

- 路线：**same-track**
- 查询：`DinoBloom hematology pretraining`；`blood cell foundation model self supervised learning`；`morphology blood cell segmentation pretraining`
- 数据源：openalex(rate_limited×3)，crossref(ok×3)
- 结果：15 篇（去重后），完整数据见 `results.jsonl`
- ⚠️ openalex 对查询“DinoBloom hematology pretraining”rate_limited（可设置 OPENALEX_API_KEY）
- ⚠️ openalex 对查询“blood cell foundation model self supervised learning”rate_limited（可设置 OPENALEX_API_KEY）
- ⚠️ openalex 对查询“morphology blood cell segmentation pretraining”rate_limited（可设置 OPENALEX_API_KEY）

## 结果（按综合得分）

| # | 标题 | 年份 | 发表 | 标记 | 来源 |
|---|---|---|---|---|---|
| 1 | [A Self-Supervised Learning of a Foundation Model for Analog Layout Design Automation](https://doi.org/10.36227/techrxiv.171995374.42519886/v1) | 2024 |  | preprint | crossref |
| 2 | [pretraining, n.](https://doi.org/10.1093/oed/7084502770) | 2024 | Oxford English Dictionary |  | crossref |
| 3 | [Pretraining Transfer, Adaptation Dependence, and Dense Evaluation in Low-Label Cell Instance Segmentation: A C](https://doi.org/10.21203/rs.3.rs-10471077/v1) | 2026 |  | preprint | crossref |
| 4 | [DinoBloom: A Foundation Model for Generalizable Cell Embeddings in Hematology](https://doi.org/10.1007/978-3-031-72390-2_49) | 2024 | Medical Image Computing and Computer Ass | MICCAI | crossref |
| 5 | [Generative pretraining](https://doi.org/10.1016/b978-0-443-27436-7.00003-5) | 2025 | ChatGPT |  | crossref |
| 6 | [TifBERT: a self-supervised foundation model for normalization-robust bulk RNA-seq representation learning](https://doi.org/10.64898/2026.06.08.728683) | 2026 |  | preprint | crossref |
| 7 | [Generalizable representations of hematologic morphology through large-scale cell-centric pretraining](https://doi.org/10.21203/rs.3.rs-11839172/v1) | 2026 |  | preprint | crossref |
| 8 | [Deep learning-based image annotation for leukocyte segmentation and classification of blood cell morphology](https://doi.org/10.1186/s12880-024-01254-z) | 2024 | BMC Medical Imaging |  | crossref |
| 9 | [VITaL Pretraining: Visuo-Tactile Pretraining for Tactile and Non-Tactile Manipulation Policies](https://doi.org/10.1109/icra55743.2025.11128336) | 2025 | 2025 IEEE International Conference on Ro |  | crossref |
| 10 | [A Self-Supervised Foundation Model of Blood Tests for Pan-Cancer Risk Enrichment](https://doi.org/10.2139/ssrn.7361092) | 2026 |  | preprint | crossref |
| 11 | [MAE-UNETR++: Masked Autoencoder Pretraining for 3-D Lung Nodule Segmentation](https://doi.org/10.64898/2026.06.17.733000) | 2026 |  | preprint | crossref |
| 12 | [Molecule-Morphology Contrastive Pretraining for Transferable Molecular Representation](https://doi.org/10.1101/2023.05.01.538999) | 2023 |  | preprint | crossref |
| 13 | [ptLasso: Pretraining the Lasso](https://doi.org/10.32614/cran.package.ptlasso) | 2026 | CRAN: Contributed Packages |  | crossref |
| 14 | [Does Learning from Unlabeled Data Help Cancer Diagnosis and Prognosis? Semi-Supervised and Self-Supervised Lea](https://doi.org/10.3390/cancers18223701) | 2026 | Cancers |  | crossref |
| 15 | [Self-Supervised Learning of Foundation Models](https://doi.org/10.7551/mitpress/15378.003.0009) | 2024 | Artificial General Intelligence |  | crossref |

## 筛选记录

<!-- 用 `rh lit pick L016 <序号> --why "..."` 记录每篇入选理由；全部看完后 `rh lit pick L016 --done`。 -->
- #4 DinoBloom: A Foundation Model for Generalizable Cell Embeddings in Hematology（Medical Image Computing and Computer Assisted Intervention – MICCAI 2024 2024）— 核对 DinoBloom 原始资料、同领域大规模预训练的相关书目。第二篇留作检索线索，原文未核前不作依据。
- #7 Generalizable representations of hematologic morphology through large-scale cell-centric pretraining（ 2026）— 核对 DinoBloom 原始资料、同领域大规模预训练的相关书目。第二篇留作检索线索，原文未核前不作依据。

## 结论

- （这一轮检索告诉了我们什么？哪些方向已被做过？哪些跨域机制值得借鉴？）
