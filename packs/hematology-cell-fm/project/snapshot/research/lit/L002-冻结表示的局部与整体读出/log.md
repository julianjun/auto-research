---
id: L002
title: 冻结表示的局部与整体读出
route: cross-domain
queries:
- class token global average pooling vision transformer
- token pooling DINOv2
- A Closer Look at the CLS Token
abstraction: 冻结表示在域变动下，全局向量与局部均值的判别信息是否互补
sources: [crossref, dblp]
source_status:
  crossref:
    ok: 3
  dblp:
    error: 3
year_from: null
obs: []
idea: null
n_results: 23
picked: [4]
screened: true
created: "2026-12-14T22:26:06+08:00"
author: codex_coder
warnings:
- dblp 对查询“class token global average pooling vision transformer”error（DBLP 可能返回反爬页面，改用 openalex/s2）
- dblp 对查询“token pooling DINOv2”error（DBLP 可能返回反爬页面，改用 openalex/s2）
- dblp 对查询“A Closer Look at the CLS Token”error（DBLP 可能返回反爬页面，改用 openalex/s2）
screened_at: "2026-12-14T22:26:39+08:00"
---

# 检索日志 L002：冻结表示的局部与整体读出

- 路线：**cross-domain**｜抽象：冻结表示在域变动下，全局向量与局部均值的判别信息是否互补
- 查询：`class token global average pooling vision transformer`；`token pooling DINOv2`；`A Closer Look at the CLS Token`
- 数据源：crossref(ok×3)，dblp(error×3)
- 结果：23 篇（去重后），完整数据见 `results.jsonl`
- ⚠️ dblp 对查询“class token global average pooling vision transformer”error（DBLP 可能返回反爬页面，改用 openalex/s2）
- ⚠️ dblp 对查询“token pooling DINOv2”error（DBLP 可能返回反爬页面，改用 openalex/s2）
- ⚠️ dblp 对查询“A Closer Look at the CLS Token”error（DBLP 可能返回反爬页面，改用 openalex/s2）

## 结果（按综合得分）

| # | 标题 | 年份 | 发表 | 标记 | 来源 |
|---|---|---|---|---|---|
| 1 | [Metacls a Closer Look at [Cls] Token for Few-Shot Transformer](https://doi.org/10.2139/ssrn.5201363) | 2025 |  | preprint | crossref |
| 2 | [Mixing Pooling Instead of Class Token Representation Learning for Vision Transformer](https://doi.org/10.1109/icaice54393.2021.00013) | 2021 | 2021 2nd International Conference on Art |  | crossref |
| 3 | [Frozen CLIP and DINOv2 Features for Detecting AI-Generated Images: The Effect of Layer and Pooling](https://doi.org/10.20944/preprints202611.2670.v1) | 2026 |  | preprint | crossref |
| 4 | [A Closer Look at the CLS Token for Cross-Domain Few-Shot Learning](https://doi.org/10.52202/079017-2716) | 2024 | Advances in Neural Information Processin | NeurIPS | crossref |
| 5 | [Zero-Shot Industrial Anomaly Detection via CLIP-DINOv2 Multimodal Fusion and Stabilized Attention Pooling](https://doi.org/10.3390/electronics14244785) | 2025 | Electronics |  | crossref |
| 6 | [A lightweight vision transformer with weighted global average pooling: implications for IoMT applications](https://doi.org/10.1007/s40747-025-01842-8) | 2025 | Complex &amp; Intelligent Systems |  | crossref |
| 7 | [Beyond Global Average Pooling: Alternative Feature Aggregations for Weakly Supervised Localization](https://doi.org/10.5220/0010871700003124) | 2022 | Proceedings of the 17th International Jo |  | crossref |
| 8 | [Zero-Shot Prompt Injection Detection via N-gram Pooling of Token-Level Hidden States](https://doi.org/10.1109/tic68483.2026.11701777) | 2026 | 2026 Technology and Innovation Conferenc |  | crossref |
| 9 | [Adaptive class token knowledge distillation for efficient vision transformer](https://doi.org/10.1016/j.knosys.2024.112531) | 2024 | Knowledge-Based Systems |  | crossref |
| 10 | [ADAPT: Anatomy-Guided Token Pooling with Dynamic Anatomical Guidance for Radiology Report Generation](https://doi.org/10.2139/ssrn.7553243) | 2026 |  | preprint | crossref |
| 11 | [Table 4: Word lists similarity matrix (BERT CLS token embedding).](https://doi.org/10.7717/peerjcs.1282/table-4) |  |  | preprint | crossref |
| 12 | [Token-Level Logits Matter: A Closer Look at Speech Foundation Models for Ambiguous Emotion Recognition](https://doi.org/10.21437/interspeech.2025-261) | 2025 | Interspeech 2025 |  | crossref |
| 13 | [Exploring Liquidity Pooling and Automated Trading with COREDAOVIP Token in Decentralized Exchanges](https://doi.org/10.36676/sjmbt.v2.i2.26) | 2024 | Scientific Journal of Metaverse and Bloc |  | crossref |
| 14 | [Figure 3: (A) Is the SE attention module using global average pooling, (B) is the SE attention module using gl](https://doi.org/10.7717/peerj-cs.4169/fig-3) |  |  | preprint | crossref |
| 15 | [Adaptive Global Token Pooling Transformer for Microscope Pollen Image Recognition](https://doi.org/10.1109/iccia59741.2023.00043) | 2023 | 2023 8th International Conference on Com |  | crossref |
| 16 | [A closer look into alterity: eccentricity](https://doi.org/10.1093/med/9780198792062.003.0008) | 2016 | Oxford Medicine Online |  | crossref |
| 17 | [Class-attention pooling and token sparsity based vision transformers for chest X-ray interpretation](https://doi.org/10.1038/s41598-026-37109-6) | 2026 | Scientific Reports |  | crossref |
| 18 | [A lightweight intelligent fault diagnosis method based on fusion of hierarchical token pooling and vision tran](https://doi.org/10.1088/2631-8695/ae7ce0) | 2026 | Engineering Research Express |  | crossref |
| 19 | [Attenuating Catastrophic Forgetting of Token-Level Knowledge in Contrastive Sentence Embeddings with Attentive](https://doi.org/10.21428/594757db.55d4727f) | 2025 | Proceedings of the Canadian Conference o |  | crossref |
| 20 | [A Closer Look at the Turtle’s Eyes](https://doi.org/10.7551/mitpress/9780262034890.003.0011) | 2016 | Impossible Languages |  | crossref |
| 21 | [EEG Seizure Detection Using a Lightweight TCN–Self-Attention Network with Adaptive Token Pooling](https://doi.org/10.1109/gcon69192.2026.11648829) | 2026 | 2026 IEEE Guwahati Subsection Conference |  | crossref |
| 22 | [A Closer Look at Potassium Deficiencies in Cotton](https://doi.org/10.1094/grow-cot-03-19-196) | 2019 | Grow: Plant Health Exchange |  | crossref |
| 23 | [Psoriasis: A Closer Look](https://doi.org/10.5005/jp/books/11979) | 2014 |  | preprint | crossref |

## 筛选记录

<!-- 用 `rh lit pick L002 <序号> --why "..."` 记录每篇入选理由；全部看完后 `rh lit pick L002 --done`。 -->
- #4 A Closer Look at the CLS Token for Cross-Domain Few-Shot Learning（Advances in Neural Information Processing Systems 37 2024）— 用户点名的 NeurIPS 原文，核对颜色亮度、目标标签使用、对照与外推边界。

## 结论

- （这一轮检索告诉了我们什么？哪些方向已被做过？哪些跨域机制值得借鉴？）
