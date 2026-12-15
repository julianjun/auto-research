---
id: L040
title: T041 掩膜欠标、跨域少样本及局部结构反证
route: cross-domain
queries:
- few shot segmentation disjoint support query domain shift
- partially labeled instance segmentation unlabeled regions
- self supervised visual pretraining spatial bias dense representation
abstraction: 支持集分组与不完整标签改变迁移结论的条件
sources: [crossref]
source_status:
  crossref:
    ok: 3
year_from: null
obs: []
idea: null
n_results: 18
picked: [6, 8, 16]
screened: true
created: "2026-12-16T02:33:12+08:00"
author: codex_coder
warnings: []
screened_at: "2026-12-16T02:33:45+08:00"
---

# 检索日志 L040：T041 掩膜欠标、跨域少样本及局部结构反证

- 路线：**cross-domain**｜抽象：支持集分组与不完整标签改变迁移结论的条件
- 查询：`few shot segmentation disjoint support query domain shift`；`partially labeled instance segmentation unlabeled regions`；`self supervised visual pretraining spatial bias dense representation`
- 数据源：crossref(ok×3)
- 结果：18 篇（去重后），完整数据见 `results.jsonl`

## 结果（按综合得分）

| # | 标题 | 年份 | 发表 | 标记 | 来源 |
|---|---|---|---|---|---|
| 1 | [Minimizing Labeled, Maximizing Unlabeled: An Image-Driven Approach for Video Instance Segmentation](https://doi.org/10.1109/cvpr52734.2025.01798) | 2025 | 2025 IEEE/CVF Conference on Computer Vis | CVPR | crossref |
| 2 | [Ordered Support-Conditioned Query Exchange for Cross-Domain Few-Shot Remote Sensing Detection](https://doi.org/10.21203/rs.3.rs-11608186/v1) | 2026 |  | preprint | crossref |
| 3 | [Ordered Hidden Markov Model Pretraining for Self-Supervised 3D Seismic Representation Learning](https://doi.org/10.22541/essoar.15013971/v1) | 2026 |  | preprint | crossref |
| 4 | [Neural Networks Incorporating Unlabeled and Partially-labeled Data for Cross-domain Chinese Word Segmentation](https://doi.org/10.24963/ijcai.2018/640) | 2018 | Proceedings of the Twenty-Seventh Intern | IJCAI | crossref |
| 5 | [Global–Local Query-Support Cross-Attention for Few-Shot Semantic Segmentation](https://doi.org/10.3390/math12182936) | 2024 | Mathematics |  | crossref |
| 6 | [Cross-Domain Few-Shot Segmentation via Iterative Support-Query Correspondence Mining](https://doi.org/10.1109/cvpr52733.2024.00325) | 2024 | 2024 IEEE/CVF Conference on Computer Vis | CVPR | crossref |
| 7 | [Boost Supervised Pretraining for Visual Transfer Learning: Implications of Self-Supervised Contrastive Represe](https://doi.org/10.1609/aaai.v36i2.20129) | 2022 | Proceedings of the AAAI Conference on Ar | AAAI | crossref |
| 8 | [Labeled-to-unlabeled distribution alignment for partially-supervised multi-organ medical image segmentation](https://doi.org/10.1016/j.media.2024.103333) | 2025 | Medical Image Analysis | MedIA | crossref |
| 9 | [Self-Supervised Dense Visual Representation Learning](https://doi.org/10.1109/siu61531.2024.10600771) | 2024 | 2024 32nd Signal Processing and Communic |  | crossref |
| 10 | [Cluster-to-adapt: Few Shot Domain Adaptation for Semantic Segmentation across Disjoint Labels](https://doi.org/10.1109/cvprw56347.2022.00457) | 2022 | 2022 IEEE/CVF Conference on Computer Vis | workshop | crossref |
| 11 | [Federated 3D multi-organ segmentation with partially labeled and unlabeled data](https://doi.org/10.1007/s11548-024-03139-6) | 2024 | International Journal of Computer Assist |  | crossref |
| 12 | [Learning Instance Weighted Naive Bayes from labeled and unlabeled data](https://doi.org/10.1007/s10844-011-0153-8) | 2011 | Journal of Intelligent Information Syste |  | crossref |
| 13 | [Heuristic Attention Representation Learning for Self-Supervised Pretraining](https://doi.org/10.3390/s22145169) | 2022 | Sensors |  | crossref |
| 14 | [Self-Supervised Pretraining for Enhancing Supervised Learning in Low-Data Regimes](https://doi.org/10.36227/techrxiv.175355306.62458021/v1) | 2025 |  | preprint | crossref |
| 15 | [Self-supervised Pretraining of Vision Transformers for Earth Observation](https://doi.org/10.22215/etd/2023-15793) |  |  | preprint | crossref |
| 16 | [CoDA-Few: Few Shot Domain Adaptation for Medical Image Semantic Segmentation](https://doi.org/10.5220/0011616800003417) | 2023 | Proceedings of the 18th International Jo |  | crossref |
| 17 | [ReLiFSS: reliability-aware few-shot medical image segmentation via query pseudo-prototype and reverse support ](https://doi.org/10.1007/s00530-026-02457-w) | 2026 | Multimedia Systems |  | crossref |
| 18 | [Multi-instance Methods for Partially Supervised Image Segmentation](https://doi.org/10.1007/978-3-642-28258-4_12) | 2012 | Partially Supervised Learning |  | crossref |

## 筛选记录

<!-- 用 `rh lit pick L040 <序号> --why "..."` 记录每篇入选理由；全部看完后 `rh lit pick L040 --done`。 -->
- #6 Cross-Domain Few-Shot Segmentation via Iterative Support-Query Correspondence Mining（2024 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR) 2024）— 核查分割支持集与查询集是否隔离、不完整标注和跨域评估的适用范围。
- #8 Labeled-to-unlabeled distribution alignment for partially-supervised multi-organ medical image segmentation（Medical Image Analysis 2025）— 核查分割支持集与查询集是否隔离、不完整标注和跨域评估的适用范围。
- #16 CoDA-Few: Few Shot Domain Adaptation for Medical Image Semantic Segmentation（Proceedings of the 18th International Joint Conference on Computer Vision, Imaging and Computer Graphics Theory and Applications 2023）— 核查分割支持集与查询集是否隔离、不完整标注和跨域评估的适用范围。

## 结论

- （这一轮检索告诉了我们什么？哪些方向已被做过？哪些跨域机制值得借鉴？）
