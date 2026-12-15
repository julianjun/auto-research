---
id: L022
title: T038 表征和真实预测之间的证据
route: cross-domain
queries:
- Understanding Dimensional Collapse in Contrastive Self-Supervised Learning
- RankMe Assessing the Downstream Performance
- Can You Trust Your Models Uncertainty Evaluating Predictive Uncertainty Under Dataset Shift
- Beyond Accuracy Behavioral Testing of NLP Models with CheckList
abstraction: 观测到的差异是否造成可重复的任务损失，何种反例足以推翻原来的解释
sources: [crossref, arxiv]
source_status:
  crossref:
    ok: 4
  arxiv:
    empty: 3
    ok: 1
year_from: null
obs: []
idea: null
n_results: 11
picked: [5, 6]
screened: true
created: "2026-12-15T20:05:54+08:00"
author: codex_coder
warnings: []
screened_at: "2026-12-15T20:08:46+08:00"
---

# 检索日志 L022：T038 表征和真实预测之间的证据

- 路线：**cross-domain**｜抽象：观测到的差异是否造成可重复的任务损失，何种反例足以推翻原来的解释
- 查询：`Understanding Dimensional Collapse in Contrastive Self-Supervised Learning`；`RankMe Assessing the Downstream Performance`；`Can You Trust Your Models Uncertainty Evaluating Predictive Uncertainty Under Dataset Shift`；`Beyond Accuracy Behavioral Testing of NLP Models with CheckList`
- 数据源：crossref(ok×4)，arxiv(empty×3,ok×1)
- 结果：11 篇（去重后），完整数据见 `results.jsonl`

## 结果（按综合得分）

| # | 标题 | 年份 | 发表 | 标记 | 来源 |
|---|---|---|---|---|---|
| 1 | [CERT: Contrastive Self-supervised Learning for Language Understanding](https://doi.org/10.36227/techrxiv.12308378.v1) | 2020 |  | preprint | crossref |
| 2 | [You Can Have Your Trust and Calculativeness, Too: Uncertainty, Trustworthiness and the Williamson Thesis](https://doi.org/10.2139/ssrn.2351870) | 2013 | Journal of Trust Research |  | crossref |
| 3 | [Beyond Accuracy: Behavioral Testing of NLP Models with Checklist (Extended Abstract)](https://doi.org/10.24963/ijcai.2021/659) | 2021 | Proceedings of the Thirtieth Internation | IJCAI | crossref |
| 4 | [Downstream of the CO2 Electrolyzer: Assessing the Energy Intensity of Product Separation](https://doi.org/10.1021/acsenergylett.1c02263.s001) |  |  | preprint | crossref |
| 5 | [Can You Trust Your Model's Uncertainty? Evaluating Predictive Uncertainty Under Dataset Shift](https://arxiv.org/abs/1906.02530) | 2019 | arXiv | preprint | arxiv |
| 6 | [Beyond Accuracy: Behavioral Testing of NLP Models with CheckList](https://doi.org/10.18653/v1/2020.acl-main.442) | 2020 | Proceedings of the 58th Annual Meeting o | ACL | crossref |
| 7 | [Industrial Policy and Downstream Export Performance](https://doi.org/10.3386/w18694) | 2013 |  | preprint | crossref |
| 8 | [Assessing the Impact of OCR Quality on Downstream NLP Tasks](https://doi.org/10.5220/0009169004840496) | 2020 | Proceedings of the 12th International Co |  | crossref |
| 9 | [Why rare events can cause a risky shift in decisions under uncertainty](https://doi.org/10.1037/e633962013-645) | 2006 | PsycEXTRA Dataset |  | crossref |
| 10 | [Overcoming Dimensional Collapse in Self-Supervised Contrastive Learning for Medical Image Segmentation](https://doi.org/10.1109/isbi56570.2024.10635740) | 2024 | 2024 IEEE International Symposium on Bio |  | crossref |
| 11 | [AUDITING ML SYSTEMS BEYOND ACCURACY: A SCENARIO-BASED BEHAVIORAL TESTING APPROACH](https://doi.org/10.32743/unitech.2026.145.4.22430) | 2026 | Universum:Technical sciences |  | crossref |

## 筛选记录

<!-- 用 `rh lit pick L022 <序号> --why "..."` 记录每篇入选理由；全部看完后 `rh lit pick L022 --done`。 -->
- #5 Can You Trust Your Model's Uncertainty? Evaluating Predictive Uncertainty Under Dataset Shift（arXiv 2019）— 核查跨分布的概率可靠性与行为测试的反例边界，保留各自的原任务性质。
- #6 Beyond Accuracy: Behavioral Testing of NLP Models with CheckList（Proceedings of the 58th Annual Meeting of the Association for Computational Linguistics 2020）— 核查跨分布的概率可靠性与行为测试的反例边界，保留各自的原任务性质。

## 结论

- （这一轮检索告诉了我们什么？哪些方向已被做过？哪些跨域机制值得借鉴？）
