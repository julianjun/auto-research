---
id: L037
title: T041 颜色漂移与局部分割的跨域反例
route: failure
queries:
- loss of color information microscopy classification
- segmentation cross domain performance degradation few shot
- domain invariance failure medical imaging
abstraction: null
sources: [crossref]
source_status:
  crossref:
    ok: 3
year_from: null
obs: [EXP-113]
idea: null
n_results: 18
picked: [1, 6, 11]
screened: true
created: "2026-12-16T01:56:25+08:00"
author: codex_coder
warnings: []
screened_at: "2026-12-16T01:56:43+08:00"
---

# 检索日志 L037：T041 颜色漂移与局部分割的跨域反例

- 路线：**failure**
- 查询：`loss of color information microscopy classification`；`segmentation cross domain performance degradation few shot`；`domain invariance failure medical imaging`
- 数据源：crossref(ok×3)
- 结果：18 篇（去重后），完整数据见 `results.jsonl`

## 结果（按综合得分）

| # | 标题 | 年份 | 发表 | 标记 | 来源 |
|---|---|---|---|---|---|
| 1 | [Failure to Achieve Domain Invariance With Domain Generalization Algorithms: An Analysis in Medical Imaging](https://doi.org/10.1109/access.2023.3268704) | 2023 | IEEE Access |  | crossref |
| 2 | [Supplemental Information 13: Malware category classification Loss curve.](https://doi.org/10.7717/peerj-cs.3412/supp-13) |  |  | preprint | crossref |
| 3 | [Enhance and Revise: Robust Prior Mask Refinement Network for Cross-Domain Few-Shot Segmentation](https://doi.org/10.2139/ssrn.6431233) | 2026 |  | preprint | crossref |
| 4 | [An affine transformation invariance approach to cell tracking](https://doi.org/10.1016/j.compmedimag.2008.06.004) | 2008 | Computerized Medical Imaging and Graphic |  | crossref |
| 5 | [Face Classification Using Color Information](https://doi.org/10.3390/info8040155) | 2017 | Information |  | crossref |
| 6 | [A Frequency-Domain Style Adapter For Cross-Domain Few-Shot Segmentation](https://doi.org/10.1109/cisat66811.2025.11181765) | 2025 | 2025 8th International Conference on Com |  | crossref |
| 7 | [Domain-Generalized Discrete Diffusion Model for Cross-Domain Medical Image Segmentation](https://doi.org/10.1109/tmi.2025.3564474) | 2025 | IEEE Transactions on Medical Imaging | TMI | crossref |
| 8 | [Hallucinated domain generalization network with domain-aware dynamic representation for medical image segmenta](https://doi.org/10.1016/j.compmedimag.2025.102670) | 2025 | Computerized Medical Imaging and Graphic |  | crossref |
| 9 | [Mitigating Spurious Invariance in Contrastive Learning: A Probabilistic Self-Supervised Learning Framework for](https://doi.org/10.1109/tmi.2026.3687158) | 2026 | IEEE Transactions on Medical Imaging | TMI | crossref |
| 10 | [Supplemental Information 7: Custom classification layer with mean-absolute-error loss](https://doi.org/10.7717/peerj-cs.682/supp-7) |  |  | preprint | crossref |
| 11 | [CoDA-Few: Few Shot Domain Adaptation for Medical Image Semantic Segmentation](https://doi.org/10.5220/0011616800003417) | 2023 | Proceedings of the 18th International Jo |  | crossref |
| 12 | [Supplemental Information 1: Source Code of Color space-based crop disease classification using GCNN.](https://doi.org/10.7717/peerj-cs.2136/supp-1) |  |  | preprint | crossref |
| 13 | [Supplemental Information 6: Performance of few-shot medical image Segmentation Methods.](https://doi.org/10.7717/peerj-cs.3761/supp-6) |  |  | preprint | crossref |
| 14 | [Domain Commonality is Not Domain Invariance: A Supervised Mirror Contrastive Learning Framework for Domain Gen](https://doi.org/10.2139/ssrn.5037408) | 2024 |  | preprint | crossref |
| 15 | [Discriminative image representations using spatial and color information for category-level classification](https://doi.org/10.70675/edbb6627z431az4adfz99f8zc3c0df937a51) |  |  | preprint | crossref |
| 16 | [Frequency Domain Feature Enhancement for Cross-Domain Few-Shot Segmentation](https://doi.org/10.1109/iciba68339.2026.11651869) | 2026 | 2026 IEEE 5th International Conference o |  | crossref |
| 17 | [Supplemental Information 11: Custom classification layer with sum of squares error loss](https://doi.org/10.7717/peerj-cs.682/supp-11) |  |  | preprint | crossref |
| 18 | [A Collaborative Feature Denoising and Domain Adaptation Framework for Cross-Domain Few-Shot Semantic Segmentat](https://doi.org/10.1109/iccea69962.2026.11743582) | 2026 | 2026 7th International Conference on Com |  | crossref |

## 筛选记录

<!-- 用 `rh lit pick L037 <序号> --why "..."` 记录每篇入选理由；全部看完后 `rh lit pick L037 --done`。 -->
- #1 Failure to Achieve Domain Invariance With Domain Generalization Algorithms: An Analysis in Medical Imaging（IEEE Access 2023）— 保留域不变性反例和分割少标注研究供核查可见信息及验证方式。
- #6 A Frequency-Domain Style Adapter For Cross-Domain Few-Shot Segmentation（2025 8th International Conference on Computer Information Science and Application Technology (CISAT) 2025）— 保留域不变性反例和分割少标注研究供核查可见信息及验证方式。
- #11 CoDA-Few: Few Shot Domain Adaptation for Medical Image Semantic Segmentation（Proceedings of the 18th International Joint Conference on Computer Vision, Imaging and Computer Graphics Theory and Applications 2023）— 保留域不变性反例和分割少标注研究供核查可见信息及验证方式。

## 结论

- （这一轮检索告诉了我们什么？哪些方向已被做过？哪些跨域机制值得借鉴？）
