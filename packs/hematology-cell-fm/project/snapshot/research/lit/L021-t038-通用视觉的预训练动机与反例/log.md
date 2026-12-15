---
id: L021
title: T038 通用视觉的预训练动机与反例
route: same-track
queries:
- What Do Self-Supervised Vision Transformers Learn
- DenseDINO Boosting Dense Self-Supervised Learning
- What Makes for Good Views for Contrastive Learning
- Do Better ImageNet Models Transfer Better
abstraction: null
sources: [crossref, arxiv]
source_status:
  crossref:
    ok: 4
  arxiv:
    ok: 3
    empty: 1
year_from: null
obs: []
idea: null
n_results: 14
picked: [1, 2, 5]
screened: true
created: "2026-12-15T20:05:35+08:00"
author: codex_coder
warnings: []
screened_at: "2026-12-15T20:08:46+08:00"
---

# 检索日志 L021：T038 通用视觉的预训练动机与反例

- 路线：**same-track**
- 查询：`What Do Self-Supervised Vision Transformers Learn`；`DenseDINO Boosting Dense Self-Supervised Learning`；`What Makes for Good Views for Contrastive Learning`；`Do Better ImageNet Models Transfer Better`
- 数据源：crossref(ok×4)，arxiv(ok×3,empty×1)
- 结果：14 篇（去重后），完整数据见 `results.jsonl`

## 结果（按综合得分）

| # | 标题 | 年份 | 发表 | 标记 | 来源 |
|---|---|---|---|---|---|
| 1 | [Do Better ImageNet Models Transfer Better?](https://doi.org/10.1109/cvpr.2019.00277) | 2019 | 2019 IEEE/CVF Conference on Computer Vis | CVPR | crossref,arxiv |
| 2 | [DenseDINO: Boosting Dense Self-Supervised Learning with Token-Based Point-Level Consistency](https://doi.org/10.24963/ijcai.2023/188) | 2023 | Proceedings of the Thirty-Second Interna | IJCAI | crossref,arxiv |
| 3 | [Learning and teaching: Teachers’ and pupils’ views](https://doi.org/10.4324/9780203134252-8) | 2002 | What Makes a Good Primary School Teacher |  | crossref |
| 4 | [Self-supervised Pretraining of Vision Transformers for Earth Observation](https://doi.org/10.22215/etd/2023-15793) |  |  | preprint | crossref |
| 5 | [What Do Self-Supervised Vision Transformers Learn?](https://arxiv.org/abs/2305.00729) | 2023 | arXiv | preprint | arxiv |
| 6 | [Review for "A Semi-Supervised Self-Boosting Learning Method for InSAR Phase Denoising"](https://doi.org/10.1109/tgrs.2025.3568932/v1/review1) | 2025 |  | preprint | crossref |
| 7 | [Diverse Imagenet Models Transfer Better](https://doi.org/10.1109/wacv57701.2024.00192) | 2024 | 2024 IEEE/CVF Winter Conference on Appli |  | crossref |
| 8 | [Leveraging Self-Supervised Vision Transformers for Segmentation-based Transfer Function Design_supp1-3401755.m](https://doi.org/10.1109/tvcg.2024.3401755/mm1) |  |  | preprint | crossref |
| 9 | [Vision Transformers Learn Word Meaning from Images Alone](https://arxiv.org/abs/2610.13252) | 2026 | arXiv | preprint | arxiv |
| 10 | [Do Better ImageNet Models Transfer Better... for Image Recommendation?](https://arxiv.org/abs/1807.09870) | 2018 | arXiv | preprint | arxiv |
| 11 | [Self-Supervised Vision Transformers for Semantic Segmentation](https://doi.org/10.2139/ssrn.4785076) | 2024 |  | preprint | crossref |
| 12 | [Tubelet-Contrastive Self-Supervision for Video-Efficient Generalization](https://arxiv.org/abs/2303.11003) | 2023 | arXiv | preprint 自称:ICCV | arxiv |
| 13 | [Predicting Copolymerization Reactivity Ratios: Do We Need Better Models or Better Data?](https://doi.org/10.1021/acs.macromol.6c01785.s003) |  |  | preprint | crossref |
| 14 | [Do Adversarially Robust ImageNet Models Transfer Better?](https://arxiv.org/abs/2007.08489) | 2020 | arXiv | preprint | arxiv |

## 筛选记录

<!-- 用 `rh lit pick L021 <序号> --why "..."` 记录每篇入选理由；全部看完后 `rh lit pick L021 --done`。 -->
- #1 Do Better ImageNet Models Transfer Better?（2019 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR) 2019）— 原文分别区分固定特征与微调、对象错位和跨目标局部语义，多项证据与首稿的预训练归因范围直接相关。
- #2 DenseDINO: Boosting Dense Self-Supervised Learning with Token-Based Point-Level Consistency（Proceedings of the Thirty-Second International Joint Conference on Artificial Intelligence 2023）— 原文分别区分固定特征与微调、对象错位和跨目标局部语义，多项证据与首稿的预训练归因范围直接相关。
- #5 What Do Self-Supervised Vision Transformers Learn?（arXiv 2023）— 原文分别区分固定特征与微调、对象错位和跨目标局部语义，多项证据与首稿的预训练归因范围直接相关。

## 结论

- （这一轮检索告诉了我们什么？哪些方向已被做过？哪些跨域机制值得借鉴？）
