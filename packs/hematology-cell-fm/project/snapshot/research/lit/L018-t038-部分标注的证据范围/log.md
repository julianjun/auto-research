---
id: L018
title: T038 部分标注的证据范围
route: cross-domain
queries:
- object detection missing annotations
- sparsely annotated object detection
- multi task partially annotated data
abstraction: 观测只覆盖部分对象时，如何辨别目标缺失与标注缺失
sources: [openalex, crossref]
source_status:
  openalex:
    rate_limited: 3
  crossref:
    ok: 3
year_from: null
obs: []
idea: null
n_results: 14
picked: [2, 5, 6]
screened: true
created: "2026-12-15T19:43:24+08:00"
author: codex_coder
warnings:
- openalex 对查询“object detection missing annotations”rate_limited（可设置 OPENALEX_API_KEY）
- openalex 对查询“sparsely annotated object detection”rate_limited（可设置 OPENALEX_API_KEY）
- openalex 对查询“multi task partially annotated data”rate_limited（可设置 OPENALEX_API_KEY）
screened_at: "2026-12-15T19:46:27+08:00"
---

# 检索日志 L018：T038 部分标注的证据范围

- 路线：**cross-domain**｜抽象：观测只覆盖部分对象时，如何辨别目标缺失与标注缺失
- 查询：`object detection missing annotations`；`sparsely annotated object detection`；`multi task partially annotated data`
- 数据源：openalex(rate_limited×3)，crossref(ok×3)
- 结果：14 篇（去重后），完整数据见 `results.jsonl`
- ⚠️ openalex 对查询“object detection missing annotations”rate_limited（可设置 OPENALEX_API_KEY）
- ⚠️ openalex 对查询“sparsely annotated object detection”rate_limited（可设置 OPENALEX_API_KEY）
- ⚠️ openalex 对查询“multi task partially annotated data”rate_limited（可设置 OPENALEX_API_KEY）

## 结果（按综合得分）

| # | 标题 | 年份 | 发表 | 标记 | 来源 |
|---|---|---|---|---|---|
| 1 | [Multi-Task Learning to Leverage Partially Annotated Data for PPI Interface Prediction](https://doi.org/10.21203/rs.3.rs-1269779/v1) | 2022 | Scientific Reports |  | crossref |
| 2 | [Modeling Missing Annotations for Incremental Learning in Object Detection](https://doi.org/10.1109/cvprw56347.2022.00414) | 2022 | 2022 IEEE/CVF Conference on Computer Vis | workshop | crossref |
| 3 | [Igcdet: Independence Guided Co-Training for Sparsely Annotated Object Detection](https://doi.org/10.2139/ssrn.5025343) | 2024 |  | preprint | crossref |
| 4 | [Semi-Supervised Object Detection With Sparsely Annotated Dataset](https://doi.org/10.1109/icip42928.2021.9506790) | 2021 | 2021 IEEE International Conference on Im |  | crossref |
| 5 | [DiffusionMTL: Learning Multi-Task Denoising Diffusion Model from Partially Annotated Data](https://doi.org/10.1109/cvpr52733.2024.02641) | 2024 | 2024 IEEE/CVF Conference on Computer Vis | CVPR | crossref |
| 6 | [SparseDet: Improving Sparsely Annotated Object Detection with Pseudo-positive Mining](https://doi.org/10.1109/iccv51070.2023.00623) | 2023 | 2023 IEEE/CVF International Conference o | ICCV | crossref |
| 7 | [Recurrent Box Supervision for Robust Remote Sensing Object Detection with Noisy Bounding Boxes and Missing Ann](https://doi.org/10.1109/cait70489.2026.11553926) | 2026 | 2026 China Aerospace Information Technol |  | crossref |
| 8 | [Progressive Exploration-Conformal Learning for Sparsely Annotated Object Detection in Aerial Images](https://doi.org/10.52202/079017-1284) | 2024 | Advances in Neural Information Processin | NeurIPS | crossref |
| 9 | [LLM-Assisted Semantic Guidance for Sparsely Annotated Remote Sensing Object Detection](https://doi.org/10.1109/iccv51701.2025.02091) | 2025 | 2025 IEEE/CVF International Conference o | ICCV | crossref |
| 10 | [Task Prototype-Based Knowledge Retrieval for Multi-Task Learning from Partially Annotated Data](https://doi.org/10.1609/aaai.v40i29.39644) | 2026 | Proceedings of the AAAI Conference on Ar | AAAI | crossref |
| 11 | [EEG/ERP portal - Extending object oriented code for the missing semantics using Java annotations](https://doi.org/10.3389/conf.fninf.2011.08.00117) | 2011 | Frontiers in Neuroinformatics |  | crossref |
| 12 | [An End-to-End Framework For Universal Lesion Detection With Missing Annotations](https://doi.org/10.1109/icsp56322.2022.9965335) | 2022 | 2022 16th IEEE International Conference  |  | crossref |
| 13 | [Few-shot concealed object detection in sub-THz security images using improved pseudo- annotations](https://doi.org/10.21203/rs.3.rs-3492151/v1) | 2023 |  | preprint | crossref |
| 14 | [GR-MG: Leveraging Partially-Annotated Data Via Multi-Modal Goal-Conditioned Policy_supp1-3526436.mp4](https://doi.org/10.1109/lra.2025.3526436/mm1) |  |  | preprint | crossref |

## 筛选记录

<!-- 用 `rh lit pick L018 <序号> --why "..."` 记录每篇入选理由；全部看完后 `rh lit pick L018 --done`。 -->
- #2 Modeling Missing Annotations for Incremental Learning in Object Detection（2022 IEEE/CVF Conference on Computer Vision and Pattern Recognition Workshops (CVPRW) 2022）— 分别覆盖增量类别缺标、整项任务缺标和实例稀疏标注，便于核查材料能否支持稿件说法。
- #5 DiffusionMTL: Learning Multi-Task Denoising Diffusion Model from Partially Annotated Data（2024 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR) 2024）— 分别覆盖增量类别缺标、整项任务缺标和实例稀疏标注，便于核查材料能否支持稿件说法。
- #6 SparseDet: Improving Sparsely Annotated Object Detection with Pseudo-positive Mining（2023 IEEE/CVF International Conference on Computer Vision (ICCV) 2023）— 分别覆盖增量类别缺标、整项任务缺标和实例稀疏标注，便于核查材料能否支持稿件说法。

## 结论

- （这一轮检索告诉了我们什么？哪些方向已被做过？哪些跨域机制值得借鉴？）
