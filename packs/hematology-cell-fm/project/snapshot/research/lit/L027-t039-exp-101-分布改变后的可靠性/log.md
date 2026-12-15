---
id: L027
title: T039 EXP-101 分布改变后的可靠性
route: failure
queries: [test time adaptation label shift class imbalance, calibration uncertainty dataset shift]
abstraction: null
sources: [crossref, dblp]
source_status:
  crossref:
    ok: 2
  dblp:
    error: 2
year_from: null
obs: []
idea: null
n_results: 12
picked: [3, 6]
screened: true
created: "2026-12-15T22:04:44+08:00"
author: codex_coder
warnings:
- failure 路线未关联 OBS：请用 --obs 指向诊断出的失败现象
- dblp 对查询“test time adaptation label shift class imbalance”error（DBLP 可能返回反爬页面，改用 openalex/s2）
- dblp 对查询“calibration uncertainty dataset shift”error（DBLP 可能返回反爬页面，改用 openalex/s2）
screened_at: "2026-12-15T22:08:07+08:00"
---

# 检索日志 L027：T039 EXP-101 分布改变后的可靠性

- 路线：**failure**
- 查询：`test time adaptation label shift class imbalance`；`calibration uncertainty dataset shift`
- 数据源：crossref(ok×2)，dblp(error×2)
- 结果：12 篇（去重后），完整数据见 `results.jsonl`
- ⚠️ failure 路线未关联 OBS：请用 --obs 指向诊断出的失败现象
- ⚠️ dblp 对查询“test time adaptation label shift class imbalance”error（DBLP 可能返回反爬页面，改用 openalex/s2）
- ⚠️ dblp 对查询“calibration uncertainty dataset shift”error（DBLP 可能返回反爬页面，改用 openalex/s2）

## 结果（按综合得分）

| # | 标题 | 年份 | 发表 | 标记 | 来源 |
|---|---|---|---|---|---|
| 1 | [ImKWS: Test-Time Adaptation for Keyword Spotting with Class Imbalance](https://doi.org/10.21437/interspeech.2026-258) | 2026 | Interspeech 2026 |  | crossref |
| 2 | [Calibration, Uncertainty, and Data Efficiency of Deep Learning Chest Radiograph Classifiers Under Cross-Datase](https://doi.org/10.64898/2026.10.14.26365516) | 2026 |  | preprint | crossref |
| 3 | [Label Shift Adapter for Test-Time Adaptation under Covariate and Label Shifts](https://doi.org/10.1109/iccv51070.2023.01505) | 2023 | 2023 IEEE/CVF International Conference o | ICCV | crossref |
| 4 | [Shift-ACT: Test-time adaptation via shift-aware class-specific dynamic thresholding for domain generalization](https://doi.org/10.1016/j.neucom.2025.132013) | 2026 | Neurocomputing |  | crossref |
| 5 | [ShiftGuard: Distribution-Shift-Aware Graph Learning for Adaptive Financial Fraud Detection with Uncertainty Ca](https://doi.org/10.2139/ssrn.7345545) | 2026 |  | preprint | crossref |
| 6 | [Beyond Invariance: Test-Time Label-Shift Adaptation for Addressing "Spurious" Correlations](https://doi.org/10.52202/075280-1033) | 2023 | Advances in Neural Information Processin | NeurIPS | crossref |
| 7 | [Uncertainty-Aware Multimodal Deep Learning for Cancer Diagnosis Under Dataset Shift](https://doi.org/10.2139/ssrn.6178359) | 2026 |  | preprint | crossref |
| 8 | [Universal Domain Adaptation for Time Series under Distribution and Label Shift](https://doi.org/10.70675/1b2232a8zc4f5z4d5aza434z0a2425bfeadd) |  |  | preprint | crossref |
| 9 | [Calibration and Uncertainty Quantification in CNNs: A Comparative Study Under Distribution Shift](https://doi.org/10.26678/abcm.uncertainties2026.unc26-0065) | 2026 | Proceedings of the 7th International Sym |  | crossref |
| 10 | [Target-Adaptive Probability Calibration for Reliable Student Risk Prediction under Cross-Module Dataset Shift](https://doi.org/10.21203/rs.3.rs-10648448/v1) | 2026 |  | preprint | crossref |
| 11 | [Logit-Adjusted Test-Time Adaptation under Partial Class Imbalance](https://doi.org/10.1109/wacv61042.2026.00578) | 2026 | 2026 IEEE/CVF Winter Conference on Appli |  | crossref |
| 12 | [QSAR without False Confidence: A Model-Evidence Dossier for Applicability Domains, Calibration, Dataset Shift,](https://doi.org/10.51847/c1xmwpdwx2) | 2025 | International Journal of Pharmaceutical  |  | crossref |

## 筛选记录

<!-- 用 `rh lit pick L027 <序号> --why "..."` 记录每篇入选理由；全部看完后 `rh lit pick L027 --done`。 -->
- #3 Label Shift Adapter for Test-Time Adaptation under Covariate and Label Shifts（2023 IEEE/CVF International Conference on Computer Vision (ICCV) 2023）— 核对测试时协变量分布和类别比例变化的定义与适用条件，供阅读。
- #6 Beyond Invariance: Test-Time Label-Shift Adaptation for Addressing "Spurious" Correlations（Advances in Neural Information Processing Systems 36 2023）— 核对测试时协变量分布和类别比例变化的定义与适用条件，供阅读。

## 结论

- （这一轮检索告诉了我们什么？哪些方向已被做过？哪些跨域机制值得借鉴？）
