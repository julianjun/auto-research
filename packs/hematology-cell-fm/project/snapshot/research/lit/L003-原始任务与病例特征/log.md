---
id: L003
title: 原始任务与病例特征
route: same-track
queries:
- DinoBloom
- DINOv2 histopathology token aggregation multiple instance
- blood cell morphology cross-dataset generalization
abstraction: null
sources: [crossref]
source_status:
  crossref:
    ok: 3
year_from: 2023
obs: []
idea: null
n_results: 20
picked: [2]
screened: true
created: "2026-12-14T22:27:49+08:00"
author: codex_coder
warnings: []
screened_at: "2026-12-14T22:28:23+08:00"
---

# 检索日志 L003：原始任务与病例特征

- 路线：**same-track**
- 查询：`DinoBloom`；`DINOv2 histopathology token aggregation multiple instance`；`blood cell morphology cross-dataset generalization`
- 数据源：crossref(ok×3)
- 结果：20 篇（去重后），完整数据见 `results.jsonl`

## 结果（按综合得分）

| # | 标题 | 年份 | 发表 | 标记 | 来源 |
|---|---|---|---|---|---|
| 1 | [HistoMIL: A Python package for training multiple instance learning models on histopathology slides](https://doi.org/10.1016/j.isci.2023.108073) | 2023 | iScience |  | crossref |
| 2 | [DinoBloom: A Foundation Model for Generalizable Cell Embeddings in Hematology](https://doi.org/10.1007/978-3-031-72390-2_49) | 2024 | Medical Image Computing and Computer Ass | MICCAI | crossref |
| 3 | [Morphology-conditioned pathology foundation models for cross-dataset generalization in cervical cytology class](https://doi.org/10.1038/s41598-026-82106-4) | 2026 | Scientific Reports |  | crossref |
| 4 | [Enhancing Model Generalization through Aggregated Small Scale Image Dataset Training and Cross Dataset Evaluat](https://doi.org/10.66857/2121) | 2026 | Scholarly Journal |  | crossref |
| 5 | [Multiple Instance Learning Framework with Masked Hard Instance Mining for Gigapixel Histopathology Image Analy](https://doi.org/10.1007/s11263-025-02587-0) | 2026 | International Journal of Computer Vision | IJCV | crossref |
| 6 | [MIL-Decoding: Detoxifying Language Models at Token-Level via Multiple Instance Learning](https://doi.org/10.18653/v1/2023.acl-long.11) | 2023 | Proceedings of the 61st Annual Meeting o | ACL | crossref |
| 7 | [Peripheral Blood Smear Cell Morphology in COVID-19 Cases – A Cross Sectional Study](https://doi.org/10.58739/jcbs/v15i3.25.35) | 2025 | JOURNAL OF CLINICAL AND BIOMEDICAL SCIEN |  | crossref |
| 8 | [Impact of Visual Content Diversity on Cross-Dataset Generalization in Image File Fragment Classification](https://doi.org/10.2139/ssrn.6806698) | 2026 |  | preprint | crossref |
| 9 | [Multi-Scale Feature Aggregation Based Multiple Instance Learning for Pathological Image Classification](https://doi.org/10.5220/0011615200003411) | 2023 | Proceedings of the 12th International Co |  | crossref |
| 10 | [Review for "Benchmarking Machine Learning for Therapeutic Deep Eutectic Solvent Screening: Dataset Constructio](https://doi.org/10.1039/d6dd00521g/v1/review4) | 2026 |  | preprint | crossref |
| 11 | [Nuclei-level prior knowledge constrained multiple instance learning for breast histopathology whole slide imag](https://doi.org/10.1016/j.isci.2024.109826) | 2024 | iScience |  | crossref |
| 12 | [Dual-Prototype Learning in Multiple Instance Learning for Histopathology Image Classification](https://doi.org/10.1145/3746027.3755663) | 2025 | Proceedings of the 33rd ACM Internationa | ACM MM | crossref |
| 13 | [Latent Autonomic Regulation States: Dynamic Fingerprints and Cross-dataset Generalization in Three Independent](https://doi.org/10.2139/ssrn.6520188) | 2026 |  | preprint | crossref |
| 14 | [Cross-Dataset Generalization in Deepfake Detection: A Controlled Study of Spatial, Frequency, and Video-Level ](https://doi.org/10.21203/rs.3.rs-11236662/v1) | 2026 |  | preprint | crossref |
| 15 | [Ranking-Aware Multiple Instance Learning for Histopathology Slide Classification: Development and Validation S](https://doi.org/10.2196/preprints.84417) | 2025 |  | preprint | crossref |
| 16 | [Progressive State-Space U-Net for Brain TumorSegmentation with Cross-Dataset Generalization](https://doi.org/10.2139/ssrn.6336571) | 2026 |  | preprint | crossref |
| 17 | [Predicting EGFR-TKI resistance in EGFR-mutant lung adenocarcinoma from H&amp;amp;E histopathology with weakly ](https://doi.org/10.21203/rs.3.rs-10300980/v1) | 2026 |  | preprint | crossref |
| 18 | [Positional Encoding-Guided Transformer-Based Multiple Instance Learning for Histopathology Whole Slide Images ](https://doi.org/10.2139/ssrn.4689105) | 2024 |  | preprint | crossref |
| 19 | [Hierarchical prototype-based domain priors for multiple instance learning in multimodal histopathology analysi](https://doi.org/10.1016/j.inffus.2026.104869) | 2027 | Information Fusion |  | crossref |
| 20 | [QAEL-Net: Quality-Adaptive Enhancement Learning for Robust Diabetic Retinopathy Detection and Cross-Dataset Ge](https://doi.org/10.2139/ssrn.7602312) | 2026 |  | preprint | crossref |

## 筛选记录

<!-- 用 `rh lit pick L003 <序号> --why "..."` 记录每篇入选理由；全部看完后 `rh lit pick L003 --done`。 -->
- #2 DinoBloom: A Foundation Model for Generalizable Cell Embeddings in Hematology（Medical Image Computing and Computer Assisted Intervention – MICCAI 2024 2024）— 原文任务、预训练和留出边界，单细胞和 ABMIL 分开核查。

## 结论

- （这一轮检索告诉了我们什么？哪些方向已被做过？哪些跨域机制值得借鉴？）
