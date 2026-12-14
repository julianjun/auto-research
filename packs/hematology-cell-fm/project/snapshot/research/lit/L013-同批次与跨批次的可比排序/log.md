---
id: L013
title: 同批次与跨批次的可比排序
route: cross-domain
queries:
- covariate-adjusted ROC curve Janes Pepe
- within cluster AUC discrimination multicenter models
- conditional concordance statistic clusters
abstraction: 相同采集批次内的类别排序与跨批排序是否因共同偏移而分离，控制两类边际样本
sources: [crossref]
source_status:
  crossref:
    ok: 3
year_from: null
obs: []
idea: null
n_results: 22
picked: [2]
screened: true
created: "2026-12-14T22:40:52+08:00"
author: codex_coder
warnings: []
screened_at: "2026-12-14T22:41:10+08:00"
---

# 检索日志 L013：同批次与跨批次的可比排序

- 路线：**cross-domain**｜抽象：相同采集批次内的类别排序与跨批排序是否因共同偏移而分离，控制两类边际样本
- 查询：`covariate-adjusted ROC curve Janes Pepe`；`within cluster AUC discrimination multicenter models`；`conditional concordance statistic clusters`
- 数据源：crossref(ok×3)
- 结果：22 篇（去重后），完整数据见 `results.jsonl`

## 结果（按综合得分）

| # | 标题 | 年份 | 发表 | 标记 | 来源 |
|---|---|---|---|---|---|
| 1 | [On the Choice of Test Statistic for Conditional Moment Inequalities](https://doi.org/10.2139/ssrn.2998804) | 2017 | SSRN Electronic Journal |  | crossref |
| 2 | [Adjusting for covariate effects on classification accuracy using the covariate-adjusted receiver operating cha](https://doi.org/10.1093/biomet/asp002) | 2009 | Biometrika |  | crossref |
| 3 | [Table 4: Rules for classifying the discrimination using AUC.](https://doi.org/10.7717/peerj-cs.425/table-4) |  |  | preprint | crossref |
| 4 | [Information borrowing methods for covariate‐adjusted ROC curve](https://doi.org/10.1002/cjs.11145) | 2012 | Canadian Journal of Statistics |  | crossref |
| 5 | [Figure 15: Receiver operating characteristic analysis of neonatal EEG-based brain injury grading models: EN-IC](https://doi.org/10.7717/peerj-cs.3000/fig-15) |  |  | preprint | crossref |
| 6 | [The Covariate-Adjusted ROC Curve: The Concept and Its Importance, Review of Inferential Methods, and a New Bay](https://doi.org/10.1214/21-sts839) | 2022 | Statistical Science |  | crossref |
| 7 | [Covariate Adjusted ROC Curve Analysis and An Application](https://doi.org/10.5505/sakaryamj.2015.95914) | 2015 | Sakarya Medical Journal |  | crossref |
| 8 | [Figure 21: ROC curve of logistic regression classifier achieving perfect discrimination (AUC = 1.00).](https://doi.org/10.7717/peerj-cs.3997/fig-21) |  |  | preprint | crossref |
| 9 | [Inference for parameters identified by conditional moment restrictions using a generalized Bierens maximum sta](https://doi.org/10.47004/wp.cem.2024.2624) | 2024 |  | preprint | crossref |
| 10 | [Meta-analysis of Diagnostic Accuracy and ROC Curves with Covariate Adjusted Semiparametric Mixtures](https://doi.org/10.1007/s11336-014-9430-0) | 2015 | Psychometrika |  | crossref |
| 11 | [Functional covariate-adjusted partial area under the specificity-ROC curve with an application to metabolic sy](https://doi.org/10.1214/16-aoas943) | 2016 | The Annals of Applied Statistics |  | crossref |
| 12 | [Estimation of a regular conditional functional by conditional U‐statistic regression](https://doi.org/10.1111/stan.12350) | 2024 | Statistica Neerlandica |  | crossref |
| 13 | [Figure 13: ROC-AUC of diagnosis models.](https://doi.org/10.7717/peerj-cs.2764/fig-13) |  |  | preprint | crossref |
| 14 | [AROC: Covariate-Adjusted Receiver Operating Characteristic Curve Inference](https://doi.org/10.32614/cran.package.aroc) | 2018 | CRAN: Contributed Packages |  | crossref |
| 15 | [Figure 3: ROC curves for multi-class classification: all grades achieve AUC &gt; 98.9%, with grade 3 and grade](https://doi.org/10.7717/peerj-cs.3329/fig-3) |  |  | preprint | crossref |
| 16 | [Sensitivity Rating Conditional Sensitivity the Discrimination Rate Statistic](https://doi.org/10.1201/9781351076777-4) | 2018 | Some Basic Theory for Statistical Infere |  | crossref |
| 17 | [Table 4: AUC of CBIL and baseline models.](https://doi.org/10.7717/peerjcs.739/table-4) |  |  | preprint | crossref |
| 18 | [Covariate-Specific Roc Curve Analysis Can Accommodate Differences between Covariate Subgroups in the Evaluatio](https://doi.org/10.2139/ssrn.4354919) | 2023 |  | preprint | crossref |
| 19 | [Figure 7: AUC of different models on two datasets.](https://doi.org/10.7717/peerj-cs.3098/fig-7) |  |  | preprint | crossref |
| 20 | [multiflexscan: Information Criterion and Scan Statistic Approach for Detecting Multiple Disease Clusters](https://doi.org/10.32614/cran.package.multiflexscan) | 2026 | CRAN: Contributed Packages |  | crossref |
| 21 | [Table 4: ROC-AUC and PR-AUC of the four knowledge graph embedding models on PredKinKG and PredKinKG-B datasets](https://doi.org/10.7717/peerj.16164/table-4) |  |  | preprint | crossref |
| 22 | [MD-Study of Dynamic-Statistic Properties of Small Clusters](https://doi.org/10.2514/5.9781600865916.0381.0399) | 1989 | Rarefied Gas Dynamics: Physical Phenomen |  | crossref |

## 筛选记录

<!-- 用 `rh lit pick L013 <序号> --why "..."` 记录每篇入选理由；全部看完后 `rh lit pick L013 --done`。 -->
- #2 Adjusting for covariate effects on classification accuracy using the covariate-adjusted receiver operating characteristic curve（Biometrika 2009）— 查同条件排序的估计对象，区分涂片内区分度和跨片刻度变化。

## 结论

- （这一轮检索告诉了我们什么？哪些方向已被做过？哪些跨域机制值得借鉴？）
