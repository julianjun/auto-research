---
id: L028
title: T039 分布表达及预测时的尺度变换
route: cross-domain
queries:
- distribution pooling multiple instance learning
- test time augmentation predictions image classification
- Fixing the train-test resolution discrepancy
abstraction: 从样本集合还原分布。图像变换前后的预测差异。
sources: [crossref, dblp]
source_status:
  crossref:
    ok: 3
  dblp:
    error: 3
year_from: null
obs: []
idea: null
n_results: 15
picked: [5]
screened: true
created: "2026-12-15T22:05:13+08:00"
author: codex_coder
warnings:
- dblp 对查询“distribution pooling multiple instance learning”error（DBLP 可能返回反爬页面，改用 openalex/s2）
- dblp 对查询“test time augmentation predictions image classification”error（DBLP 可能返回反爬页面，改用 openalex/s2）
- dblp 对查询“Fixing the train-test resolution discrepancy”error（DBLP 可能返回反爬页面，改用 openalex/s2）
screened_at: "2026-12-15T22:08:07+08:00"
---

# 检索日志 L028：T039 分布表达及预测时的尺度变换

- 路线：**cross-domain**｜抽象：从样本集合还原分布。图像变换前后的预测差异。
- 查询：`distribution pooling multiple instance learning`；`test time augmentation predictions image classification`；`Fixing the train-test resolution discrepancy`
- 数据源：crossref(ok×3)，dblp(error×3)
- 结果：15 篇（去重后），完整数据见 `results.jsonl`
- ⚠️ dblp 对查询“distribution pooling multiple instance learning”error（DBLP 可能返回反爬页面，改用 openalex/s2）
- ⚠️ dblp 对查询“test time augmentation predictions image classification”error（DBLP 可能返回反爬页面，改用 openalex/s2）
- ⚠️ dblp 对查询“Fixing the train-test resolution discrepancy”error（DBLP 可能返回反爬页面，改用 openalex/s2）

## 结果（按综合得分）

| # | 标题 | 年份 | 发表 | 标记 | 来源 |
|---|---|---|---|---|---|
| 1 | [Comparing the Max and Noisy-Or Pooling Functions in Multiple Instance Learning for Weakly Supervised Sequence ](https://doi.org/10.21437/interspeech.2018-990) | 2018 | Interspeech 2018 |  | crossref |
| 2 | [Fixing the Train-test Objective Discrepancy: Iterative Image Inpainting for Unsupervised Anomaly Detection](https://doi.org/10.2197/ipsjjip.30.495) | 2022 | Journal of Information Processing |  | crossref |
| 3 | [Breast Cancer Image Classification Using Deep Learning and Test-Time Augmentation](https://doi.org/10.5220/0013359200003912) | 2025 | Proceedings of the 20th International Jo |  | crossref |
| 4 | [Multiple – Instance Learning: Christoffel Function Approach to Distribution Regression Problem](https://doi.org/10.2139/ssrn.3239041) | 2018 |  | preprint | crossref |
| 5 | [Exploring the Relationship Between Training and Test-Time Augmentation in Image Classification](https://doi.org/10.1109/access.2026.3745370) | 2026 | IEEE Access |  | crossref |
| 6 | [Supplemental Information 2: Train/test dataset](https://doi.org/10.7717/peerj.14487/supp-2) |  |  | preprint | crossref |
| 7 | [Multiple Instance Learning with Differential Evolutionary Pooling](https://doi.org/10.3390/electronics10121403) | 2021 | Electronics |  | crossref |
| 8 | [Exploring the Relationship Between Training and Test-Time Augmentation in Image Classification_supp1-3745370.p](https://doi.org/10.1109/access.2026.3745370/mm1) |  |  | preprint | crossref |
| 9 | [Road vehicles. Flat attachment fixing nuts for commercial vehicles. Test methods](https://doi.org/10.3403/30252869) |  |  | preprint | crossref |
| 10 | [Multiple Instance Learning with Genetic Pooling for medical data analysis](https://doi.org/10.1016/j.patrec.2020.02.025) | 2020 | Pattern Recognition Letters |  | crossref |
| 11 | [Exploiting Test-Time Augmentation in Federated Learning for Brain Tumor MRI Classification](https://doi.org/10.5220/0014391000004084) | 2026 | Proceedings of the 21st International Co |  | crossref |
| 12 | [Deep Transfer Learning with Test-Time Augmentation for Robust Multi-Class Weather Image Classification](https://doi.org/10.1109/icimia67127.2025.11200688) | 2025 | 2025 4th International Conference on Inn |  | crossref |
| 13 | [Contextual Pooling for Multiple-Instance Learning-based Non-Intrusive Load Monitoring](https://doi.org/10.1109/ijcnn64981.2025.11228935) | 2025 | 2025 International Joint Conference on N |  | crossref |
| 14 | [Supplemental Information 2: Train Super resolution models with dataset.](https://doi.org/10.7717/peerj-cs.2841/supp-2) |  |  | preprint | crossref |
| 15 | [Figure 8: LSTM-train &amp; test loss.](https://doi.org/10.7717/peerj-cs.1163/fig-8) |  |  | preprint | crossref |

## 筛选记录

<!-- 用 `rh lit pick L028 <序号> --why "..."` 记录每篇入选理由；全部看完后 `rh lit pick L028 --done`。 -->
- #5 Exploring the Relationship Between Training and Test-Time Augmentation in Image Classification（IEEE Access 2026）— 核对训练与推理时使用增强的区别，仅作检索入口。

## 结论

- （这一轮检索告诉了我们什么？哪些方向已被做过？哪些跨域机制值得借鉴？）
