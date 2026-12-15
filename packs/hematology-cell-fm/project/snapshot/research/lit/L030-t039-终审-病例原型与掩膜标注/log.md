---
id: L030
title: T039 终审 病例原型与掩膜标注
route: same-track
queries:
- hematology interpretable multiple instance learning peripheral blood smears
- WBCAtt morphological annotations
- morphological prototyping unsupervised slide
abstraction: null
sources: [crossref]
source_status:
  crossref:
    ok: 3
year_from: null
obs: []
idea: null
n_results: 9
picked: [1, 2, 4]
screened: true
created: "2026-12-15T23:08:32+08:00"
author: codex_coder
warnings: []
screened_at: "2026-12-15T23:11:35+08:00"
---

# 检索日志 L030：T039 终审 病例原型与掩膜标注

- 路线：**same-track**
- 查询：`hematology interpretable multiple instance learning peripheral blood smears`；`WBCAtt morphological annotations`；`morphological prototyping unsupervised slide`
- 数据源：crossref(ok×3)
- 结果：9 篇（去重后），完整数据见 `results.jsonl`

## 结果（按综合得分）

| # | 标题 | 年份 | 发表 | 标记 | 来源 |
|---|---|---|---|---|---|
| 1 | [Morphological Prototyping for Unsupervised Slide Representation Learning in Computational Pathology](https://doi.org/10.1109/cvpr52733.2024.01099) | 2024 | 2024 IEEE/CVF Conference on Computer Vis | CVPR | crossref |
| 2 | [WBCAtt+: Fine-grained pixel-level morphological annotations for white blood cell images](https://doi.org/10.1016/j.media.2026.104137) | 2026 | Medical Image Analysis | MedIA | crossref |
| 3 | [A geometry-constrained multiple-instance learning pipeline with clinical abstention for differentiating iron d](https://doi.org/10.1007/s10489-026-07573-8) | 2026 | Applied Intelligence |  | crossref |
| 4 | [WBCAtt: A White Blood Cell Dataset Annotated with Detailed Morphological Attributes](https://doi.org/10.52202/075280-2210) | 2023 | Advances in Neural Information Processin | NeurIPS | crossref |
| 5 | [Contrastive Multiple Instance Learning: An Unsupervised Framework for Learning Slide-Level Representations of ](https://doi.org/10.3390/cancers14235778) | 2022 | Cancers |  | crossref |
| 6 | [Megakaryocytes in Neonatal Peripheral Blood Smears](https://doi.org/10.4274/tjh.galenos.2025.2025.0096) | 2025 | Turkish Journal of Hematology |  | crossref |
| 7 | [Hierarchical Cross-Consistency Network based Unsupervised Domain Adaptation for Pathology Whole Slide Image Se](https://doi.org/10.1109/ojemb.2025.3624582/mm1) |  |  | preprint | crossref |
| 8 | [Peripheral Blood Smears](https://doi.org/10.1016/b978-0-323-01317-8.50017-1) | 2002 | Diagnostic Cytology and Hematology of th |  | crossref |
| 9 | [The cosmological constant — historical annotations](https://doi.org/10.1007/3-540-51223-3_138) |  | Morphological Cosmology |  | crossref |

## 筛选记录

<!-- 用 `rh lit pick L030 <序号> --why "..."` 记录每篇入选理由；全部看完后 `rh lit pick L030 --done`。 -->
- #1 Morphological Prototyping for Unsupervised Slide Representation Learning in Computational Pathology（2024 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR) 2024）— 终审分别核对逐例原型、像素掩膜和形态属性的来源与允许的解释。
- #2 WBCAtt+: Fine-grained pixel-level morphological annotations for white blood cell images（Medical Image Analysis 2026）— 终审分别核对逐例原型、像素掩膜和形态属性的来源与允许的解释。
- #4 WBCAtt: A White Blood Cell Dataset Annotated with Detailed Morphological Attributes（Advances in Neural Information Processing Systems 36 2023）— 终审分别核对逐例原型、像素掩膜和形态属性的来源与允许的解释。

## 结论

- （这一轮检索告诉了我们什么？哪些方向已被做过？哪些跨域机制值得借鉴？）
