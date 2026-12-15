---
id: L019
title: T038 来源可分性与概率校准
route: cross-domain
queries: [domain distinguishability domain generalization, calibration under dataset shift]
abstraction: 能识别采集来源是否伴随预测误差或置信偏差
sources: [openalex, crossref]
source_status:
  openalex:
    rate_limited: 2
  crossref:
    ok: 2
year_from: null
obs: []
idea: null
n_results: 10
picked: [4]
screened: true
created: "2026-12-15T19:43:39+08:00"
author: codex_coder
warnings:
- openalex 对查询“domain distinguishability domain generalization”rate_limited（可设置 OPENALEX_API_KEY）
- openalex 对查询“calibration under dataset shift”rate_limited（可设置 OPENALEX_API_KEY）
screened_at: "2026-12-15T19:46:27+08:00"
---

# 检索日志 L019：T038 来源可分性与概率校准

- 路线：**cross-domain**｜抽象：能识别采集来源是否伴随预测误差或置信偏差
- 查询：`domain distinguishability domain generalization`；`calibration under dataset shift`
- 数据源：openalex(rate_limited×2)，crossref(ok×2)
- 结果：10 篇（去重后），完整数据见 `results.jsonl`
- ⚠️ openalex 对查询“domain distinguishability domain generalization”rate_limited（可设置 OPENALEX_API_KEY）
- ⚠️ openalex 对查询“calibration under dataset shift”rate_limited（可设置 OPENALEX_API_KEY）

## 结果（按综合得分）

| # | 标题 | 年份 | 发表 | 标记 | 来源 |
|---|---|---|---|---|---|
| 1 | [Domain Adaptation and Domain Generalization with Representation Learning](https://doi.org/10.26686/wgtn.17014700) |  |  | preprint | crossref |
| 2 | [Target-Adaptive Probability Calibration for Reliable Student Risk Prediction under Cross-Module Dataset Shift](https://doi.org/10.21203/rs.3.rs-10648448/v1) | 2026 |  | preprint | crossref |
| 3 | [Domain Generalization Using Category Information Independent of Domain Differences](https://doi.org/10.5220/0013300300003905) | 2025 | Proceedings of the 14th International Co |  | crossref |
| 4 | [Calibration, Uncertainty, and Data Efficiency of Deep Learning Chest Radiograph Classifiers Under Cross-Datase](https://doi.org/10.64898/2026.10.14.26365516) | 2026 |  | preprint | crossref |
| 5 | [Domain Generalization Via Inter-Domain Alignment and Intra-Domain Expansion](https://doi.org/10.2139/ssrn.4377059) | 2023 |  | preprint | crossref |
| 6 | [Improved quantification under dataset shift](https://doi.org/10.11606/d.104.2019.tde-08082019-101051) |  |  | preprint | crossref |
| 7 | [Simple Domain Generalization Methods are Strong Baselines for Open Domain Generalization](https://doi.org/10.1109/ijcnn60899.2024.10650639) | 2024 | 2024 International Joint Conference on N |  | crossref |
| 8 | [Temporal Reasoning and Calibration-Aware Training for Physical Contact Prediction Under Distribution Shift](https://doi.org/10.2139/ssrn.7585020) | 2026 |  | preprint | crossref |
| 9 | [Domain Commonality is Not Domain Invariance: A Supervised Mirror Contrastive Learning Framework for Domain Gen](https://doi.org/10.2139/ssrn.5037408) | 2024 |  | preprint | crossref |
| 10 | [Robustness and Probability Calibration of Multi-class Memory Malware Classification under Distribution Shift a](https://doi.org/10.54254/2755-2721/2026.39343) | 2026 | Applied and Computational Engineering |  | crossref |

## 筛选记录

<!-- 用 `rh lit pick L019 <序号> --why "..."` 记录每篇入选理由；全部看完后 `rh lit pick L019 --done`。 -->
- #4 Calibration, Uncertainty, and Data Efficiency of Deep Learning Chest Radiograph Classifiers Under Cross-Dataset Distribution Shift: A Multi-Dataset Benchmark（ 2026）— 跨数据集置信度问题相同。医学影像预印本，仅作核查线索，不引用该文数值。

## 结论

- （这一轮检索告诉了我们什么？哪些方向已被做过？哪些跨域机制值得借鉴？）
