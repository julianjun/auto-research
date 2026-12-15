---
id: L041
title: T041 未标前景、染色与跨库退化反例
route: failure
queries:
- unlabeled foreground treated as background cell segmentation
- stain variability white blood cell classification generalization
- blood smear hematology foundation model acquisition shift segmentation
abstraction: null
sources: [crossref]
source_status:
  crossref:
    ok: 3
year_from: null
obs: [EXP-118]
idea: null
n_results: 18
picked: [1, 3, 4, 7]
screened: true
created: "2026-12-16T02:33:50+08:00"
author: codex_coder
warnings: []
screened_at: "2026-12-16T02:34:10+08:00"
---

# 检索日志 L041：T041 未标前景、染色与跨库退化反例

- 路线：**failure**
- 查询：`unlabeled foreground treated as background cell segmentation`；`stain variability white blood cell classification generalization`；`blood smear hematology foundation model acquisition shift segmentation`
- 数据源：crossref(ok×3)
- 结果：18 篇（去重后），完整数据见 `results.jsonl`

## 结果（按综合得分）

| # | 标题 | 年份 | 发表 | 标记 | 来源 |
|---|---|---|---|---|---|
| 1 | [TransNet–SAM2: A Transformer–Foundation Model Framework for Prompt-Free Segmentation of White Blood Cells in M](https://doi.org/10.3390/diagnostics16111737) | 2026 | Diagnostics |  | crossref |
| 2 | [RGB-D Cameras for Background-Foreground Segmentation](https://doi.org/10.1201/b17223-27) | 2014 | Background Modeling and Foreground Detec |  | crossref |
| 3 | [Dynamic preprocessing for domain generalization with episodic test-time adaptation in white blood cell classif](https://doi.org/10.1016/j.rineng.2026.114701) | 2026 | Results in Engineering |  | crossref |
| 4 | [Improved Generalization of White Blood Cell Classification by Learnable Illumination Intensity Invariant Layer](https://doi.org/10.1109/lsp.2023.3347155) | 2024 | IEEE Signal Processing Letters |  | crossref |
| 5 | [BGS Library: A Library Framework for Algorithms Evaluation in Foreground/Background Segmentation](https://doi.org/10.1201/b17223-33) | 2014 | Background Modeling and Foreground Detec |  | crossref |
| 6 | [Preparation and Examination of Peripheral Blood Smear](https://doi.org/10.5005/jp/books/11445_7) | 2010 | Practical Hematology for BDS |  | crossref |
| 7 | [Robust White Blood Cell Classification With Stain-Normalized Decoupled Learning and Ensembling](https://doi.org/10.1109/isbi61048.2026.11515472) | 2026 | 2026 IEEE 23rd International Symposium o |  | crossref |
| 8 | [Scalable system for classification of white blood cells from Leishman stained blood stain images](https://doi.org/10.4103/2153-3539.109883) | 2013 | Journal of Pathology Informatics |  | crossref |
| 9 | [SSeg: A Three-Stage Unsupervised Foreground and Background Segmentation Network_supp5-3404348.pdf](https://doi.org/10.1109/lsp.2024.3404348/mm4) |  |  | preprint | crossref |
| 10 | [Peripheral Blood Smear Examination](https://doi.org/10.5005/jp/books/12955_43) | 2017 | Essentials in Hematology and Clinical Pa |  | crossref |
| 11 | [Complete Blood Count and Peripheral Smear Examination](https://doi.org/10.1016/b978-0-12-800241-4.00001-2) | 2015 | Hematology and Coagulation |  | crossref |
| 12 | [SSeg: A Three-Stage Unsupervised Foreground and Background Segmentation Network_supp2-3404348.pdf](https://doi.org/10.1109/lsp.2024.3404348/mm1) |  |  | preprint | crossref |
| 13 | [Evaluating Cross-Domain Transfer and Adaptation-Free External Generalization of Retinal- and ImageNet-Pretrain](https://doi.org/10.3390/app162311876) | 2026 | Applied Sciences |  | crossref |
| 14 | [Minimal Hematology Analyzer Plus Blood Smear Digital Imaging/ Analysis Provides Better Clinical Hematology Res](https://doi.org/10.1182/blood.v128.22.4731.4731) | 2016 | Blood |  | crossref |
| 15 | [SSeg: A Three-Stage Unsupervised Foreground and Background Segmentation Network_supp3-3404348.pdf](https://doi.org/10.1109/lsp.2024.3404348/mm2) |  |  | preprint | crossref |
| 16 | [Lightweight, Stain-Normalized White Blood Cell Classification with Explainability and Web-Deployed Prototype](https://doi.org/10.1109/iccit68739.2025.11490503) | 2025 | 2025 28th International Conference on Co |  | crossref |
| 17 | [Blood Smear Preparation and Evaluation](https://doi.org/10.1002/9781119985655.ch16) | 2024 | Clinical Atlas of Small Animal Cytology  |  | crossref |
| 18 | [SSeg: A Three-Stage Unsupervised Foreground and Background Segmentation Network_supp6-3404348.pdf](https://doi.org/10.1109/lsp.2024.3404348/mm5) |  |  | preprint | crossref |

## 筛选记录

<!-- 用 `rh lit pick L041 <序号> --why "..."` 记录每篇入选理由；全部看完后 `rh lit pick L041 --done`。 -->
- #1 TransNet–SAM2: A Transformer–Foundation Model Framework for Prompt-Free Segmentation of White Blood Cells in Microscopic Blood Smear Images（Diagnostics 2026）— 来源内已有分割、白细胞照明和分类处理，以及是否允许目标端适配的对照。仅列检索线索。
- #3 Dynamic preprocessing for domain generalization with episodic test-time adaptation in white blood cell classification（Results in Engineering 2026）— 来源内已有分割、白细胞照明和分类处理，以及是否允许目标端适配的对照。仅列检索线索。
- #4 Improved Generalization of White Blood Cell Classification by Learnable Illumination Intensity Invariant Layer（IEEE Signal Processing Letters 2024）— 来源内已有分割、白细胞照明和分类处理，以及是否允许目标端适配的对照。仅列检索线索。
- #7 Robust White Blood Cell Classification With Stain-Normalized Decoupled Learning and Ensembling（2026 IEEE 23rd International Symposium on Biomedical Imaging (ISBI) 2026）— 来源内已有分割、白细胞照明和分类处理，以及是否允许目标端适配的对照。仅列检索线索。

## 结论

- （这一轮检索告诉了我们什么？哪些方向已被做过？哪些跨域机制值得借鉴？）
