# 共享数据目录说明节选

目录名相对服务器数据根目录。现行协议见对应轮次。

## 当前有哪些数据

| 目录 | 大概是什么、适合做什么 | 优先查看的入口 |
|---|---|---|
| `wbcbench2026/` | WBCBench 2026，13 类单细胞白细胞分类；同时有干净图像和退化图像，适合类别不平衡、冻结表征、分类与抗退化评估。 | `README.md`、`metadata/class_legend.csv`、`metadata/labels.csv`；图像位于 `pristine/*.parquet` 和 `degraded/*.parquet`。 |
| `cytologia/` | CytologIA，含正常与病理细胞的 23 类血涂片图像/细胞框标注；适合细胞分类、病理细胞表征及跨数据集迁移。原始发布包含 69,168 张 JPG、75,437 个细胞框，同图可能多细胞。 | `images/`、`cytologia_labels.csv`（`NAME,x1,y1,x2,y2,class`）；保留 `cytologia_images.zip` 原包。 |
| `Haemorasis/` | 血涂片大幅 TIFF、白/红细胞形态学特征，以及分割、质量筛选等官方资源；适合切图、形态学分析与样本级 MIL。 | 原图 `data/`；`official_assets/README.md`；`official_assets/P0_morphometric_features/`；已生成图像资源见 `derived/haemorasis_rgb_cells/` 各版本。 |
| `aml-hehr/` | AML-Cytomorphology_MLL_Helmholtz_v1；按 AML 分子亚型及对照组织的细胞图像，适合患者级白血病分型、MIL。目录组为 `CBFB_MYH11`、`NPM1`、`PML_RARA`、`RUNX1_RUNX1T1`、`control`。 | `COOKBOOK.md`、`data/`、`download_logs/status.json`。已有报告记录 81,214 文件完成并通过独立 MD5；本次未重做全量校验。 |
| `caitomorph/` | CaitoMorph 测试集，按患者组织细胞图像，配粗/细诊断标签，适合患者级疾病分类及外部评估。 | `metadata.csv`；`caitomorph_test_set/metadata.csv` 与 `caitomorph_test_set/patients/`；保留测试集 ZIP。 |
| `blood_patient/` | 已整理的患者级研究数据工作区，含 AML-Hehr、APL/AML、CaitoMorph 的既有 DinoBloom 特征、名单/划分及原始下载。它是整合工作区，会与上面独立目录包含同源数据，不能当作一个额外独立队列。 | `manifests/acquisition_20260906T030211Z/h5_summaries.json`、`split_audits.json`、`features/DinoBloom_hemato_embeddings/`、`sources/GenBloom/`。 |

说明：新增两个数据集已经下载与校验；其余四个目录本轮只核对用途和已有说明，未重新全量审计。目录存在、ZIP 存在或已有特征，不自动证明原始数据完整。

## WBCBench 2026：最少需要知道的事

- 来源：https://huggingface.co/datasets/Xin-Tian/wbcbench2026 。现有下载 revision：`bb00cc1ad76db5158b6f4f86134705009653d88a`。
- Parquet 内嵌图像字节；不是必须先找一个 JPG 图片目录。类别定义看 `metadata/class_legend.csv`，划分与配对字段看 `metadata/labels.csv`。
- 干净/退化配对依赖 `original_image_id`，强度字段为 `severity`。退化目录中标记 `pristine` 的图像也不能直接认定为原图，干净基线使用 `pristine/` 中对应图像。
- `patient_hash` 实际是 **case ID**，不能据此声称严格患者级独立。
- 已有下载 manifest 和校验报告副本放在 `_provenance/`。数据使用条件以原始 `LICENSE` 为准。

## CytologIA：最少需要知道的事

- 来源：https://www.data.gouv.fr/datasets/cytologia ，引用 DOI：`10.60597/9st8-xe88`。
- 按 CSV 框裁剪后才是单细胞分类样本；原图数和细胞标注数不同。框可能越界、图像可能重复，新实验须重新审计并保存清洗名单，避免同原图细胞跨 train/test。
- 23 类混合形态及病理细胞类别，不要凭缩写自行解释或跨数据集强行合并。
- `PNN` 与 WBCBench `SNE` 的严格定义等价尚未证实；类别映射与敏感性分析须在新实验协议中明确。
- `_provenance/` 保存来源和下载校验副本；其中 `split_reference/` 保存此前从主办方关联 MPWARE 方案仓库恢复的原始挑战赛 train/test 名单与说明。测试名单按图像列出；最终细胞标签来自发布 CSV。去重、裁剪及 validation 划分须由新实验协议明确，不是发布原包自带的划分。

