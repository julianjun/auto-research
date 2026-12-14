# WR-036 领域 DINO 后续研究的文献入库记录

本档案由研究员提供的 [HTML 索引](../../../../../misc/DINO-Evidence-Index.html) 和 [PDF 报告](../../../../../misc/DINO-Research-Guide.pdf) 整理。PDF 第 19–38 页题名与 HTML 编号逐项相符。保留原编号，详情见 [100 条处理清单](intake-index.tsv)。本地生成的任务包只作接收登记。

以下 86 条是本轮新增文献。13 条旧记录沿用原状态，另有 1 条因关联较弱未收录。正文选读、只读摘要及核对版本在各条中分列，未复跑代码。书目核验与论文结论核验分开记录。

## 001　PathVQ　完整保留

```paper
title: PathVQ: Reforming Computational Pathology Foundation Model for Whole Slide Image Analysis via Vector Quantization
venue: NeurIPS
year: 2025
url: https://proceedings.neurips.cc/paper_files/paper/2025/hash/59f278de1619bdb6b53fd04e8e0976e0-Abstract-Conference.html
venue_type: conference-main
doi: 10.52202/085713-2086
track: field
paper_category: med-algo
problem_and_setting: 病理中的读出问题。相关工作与比较对象包括 UNI、UNI-2、ABMIL。
method_summary: 向量量化图块内部的局部 token，再卷积重组并做多实例聚合。
data_and_splits: BRACS，UNI、UNI-2 与 ABMIL。
relevance: 病理方向的PathVQ，向量量化图块内部的局部 token，再卷积重组并做多实例聚合。
practice: 向量量化图块内部的局部 token，再卷积重组并做多实例聚合。
counterevidence: 还改变了信息重组和训练过程，不能把全部 AUC 增益归给保留局部特征。
limitations: 还改变了信息重组和训练过程，不能把全部 AUC 增益归给保留局部特征。
key_findings: 全切片通常只存每个图块的 CLS。先测能否重建空间 token，再测 BRACS。UNI + ABMIL 的 AUC 为 0.875，换 UNI-2 为 0.887，保留并量化 UNI 局部特征为 0.902。
takeaway_med_data: BRACS，UNI、UNI-2 与 ABMIL。
takeaway_algo: 向量量化图块内部的局部 token，再卷积重组并做多实例聚合。
read_depth: full-text
evidence_loc: WR-036 #001，报告第 4、19 页。本地核对正文选段，图 1、4，表 1
exception_note: WR-036 #001 · 主会论文，PathVQ。
```

## 002　MINT　完整保留

```paper
title: MINT: Molecularly Informed Training with Spatial Transcriptomics Supervision for Pathology Foundation Models
venue: MICCAI
year: 2026
url: https://papers.miccai.org/miccai-2026/0658-Paper5167.html
venue_type: conference-main
doi: 10.1007/978-3-032-38059-3_38
track: field
paper_category: med-algo
problem_and_setting: 病理中的遗忘问题。相关工作与比较对象包括 H-optimus-0、UNI2-h。
method_summary: 比较直接监督 CLS、蒸馏及单独分子 token 的等维融合。
data_and_splits: HEST 与 EVA-CLS 的七项分类和整片任务。
relevance: 病理方向的MINT，比较直接监督 CLS、蒸馏及单独分子 token 的等维融合。
practice: 比较直接监督 CLS、蒸馏及单独分子 token 的等维融合。
counterevidence: 表 3 的七任务均值与表 2 的九任务均值口径不同，使用配对转录组。
limitations: 表 3 的七任务均值与表 2 的九任务均值口径不同，使用配对转录组。
key_findings: 对 H-optimus-0 直接监督 CLS 预测基因且不加特征蒸馏，HEST 相关从 0.415 到 0.424，EVA-CLS 从 0.830 降至 0.811。分开 token 后等维相加为 0.431 和 0.837。UNI2-h 也有同向现象。
takeaway_med_data: HEST 与 EVA-CLS 的七项分类和整片任务。
takeaway_algo: 比较直接监督 CLS、蒸馏及单独分子 token 的等维融合。
read_depth: full-text
evidence_loc: WR-036 #002，报告第 5、19 页。本地核对正文选段，表 1–3，重点看表 3
exception_note: WR-036 #002 · 主会论文，MINT。
```

## 003　PathoROB　完整保留

```paper
title: Towards robust foundation models for digital pathology
venue: Nature Communications
year: 2026
url: https://doi.org/10.1038/s41467-026-73923-2
venue_type: journal
doi: 10.1038/s41467-026-73923-2
track: protocol
paper_category: med-algo
problem_and_setting: 病理，捷径。含 UNI2-h、Virchow、Virchow2、HIPT 在内的 20 个编码器
practice: PathoROB 在控制训练集混杂强度后测量冻结表征的预测表现，并分解技术干扰。
method_summary: PathoROB 在控制训练集混杂强度后测量冻结表征的预测表现，并分解技术干扰。
data_and_splits: Camelyon 肿瘤检测，20 个病理基础模型，平衡至完全相关为构造分布。
relevance: 直接调节医院与标签的相关性，报告固定表征后对分类的损害。
counterevidence: 完全相关属于人为压力测试，区间横跨模型，无实际医院误诊率含义。
limitations: 完全相关属于人为压力测试，区间横跨模型，无实际医院误诊率含义。
key_findings: Camelyon 肿瘤检测，训练时医院与标签平衡时各模型准确率均超过 92%，完全相关时为 53%–87%。
takeaway_med_data: Camelyon 肿瘤检测，20 个病理基础模型，平衡至完全相关为构造分布。 Camelyon 肿瘤检测，训练时医院与标签平衡时各模型准确率均超过 92%，完全相关时为 53%–87%。
takeaway_algo: PathoROB 在控制训练集混杂强度后测量冻结表征的预测表现，并分解技术干扰。
read_depth: full-text
evidence_loc: WR-036 #003，报告第 19 页。本地核对正文选段，图 3、4，补充说明 7
exception_note: WR-036 #003 · 直接调节医院与标签的相关性，报告固定表征后对分类的损害。
```

## 004　OphFM-bench　完整保留

```paper
title: Benchmarking Foundation Models for Early Multi-retinopathy Detection at National Scale: Performance, Generalization, and Bias
venue: MICCAI
year: 2026
url: https://papers.miccai.org/miccai-2026/0094-Paper4580.html
venue_type: conference-main
doi: 10.1007/978-3-032-38470-6_3
track: protocol
paper_category: med-algo
problem_and_setting: 眼底中的评价问题。相关工作与比较对象包括 RETFound-DINO、RETFound、MedSigLIP。
method_summary: 同时报告曲线下面积、固定召回率下的特异度和地域迁移。
data_and_splits: 多种视网膜疾病，区分全调、线性探测和跨地域测试。
relevance: 眼底方向的OphFM-bench，同时报告曲线下面积、固定召回率下的特异度和地域迁移。
practice: 同时报告曲线下面积、固定召回率下的特异度和地域迁移。
counterevidence: 固定召回率不等于共用阈值，RETFound-DINO 和 RETFound 也是不同模型。
limitations: 固定召回率不等于共用阈值，RETFound-DINO 和 RETFound 也是不同模型。
key_findings: 全量微调后，AMD 的 RETFound-DINO 与 MedSigLIP 的 AUROC 为 88.20 和 87.75，召回 95% 时特异度为 54.99 和 58.29。召回 99% 时次序再变。
takeaway_med_data: 多种视网膜疾病，区分全调、线性探测和跨地域测试。
takeaway_algo: 同时报告曲线下面积、固定召回率下的特异度和地域迁移。
read_depth: full-text
evidence_loc: WR-036 #004，报告第 12、19 页。本地核对正文选段，表 1–3，AMD 行
exception_note: WR-036 #004 · 主会论文，OphFM-bench。
```

## 005　Curia-2　完整保留

```paper
title: Curia-2: Scaling Self-Supervised Learning for Radiology Foundation Models
venue: MICCAI
year: 2026
url: https://papers.miccai.org/miccai-2026/0234-Paper6594.html
venue_type: conference-main
doi: 10.1007/978-3-032-38062-3_14
track: field
paper_category: med-algo
problem_and_setting: 放射影像中的裁剪问题。相关工作与比较对象包括 Curia 与放射影像上的 DINOv2 配方。
method_summary: 分步改变背景裁剪、KoLeo 与 SigReg，比较损失及不同分辨率的稳定性。
data_and_splits: 放射影像，ViT-B 的 256 和 512 分辨率结果分列。
relevance: 放射影像方向的Curia-2，分步改变背景裁剪、KoLeo 与 SigReg，比较损失及不同分辨率的稳定性。
practice: 分步改变背景裁剪、KoLeo 与 SigReg，比较损失及不同分辨率的稳定性。
counterevidence: 34.6 点是 256 配置失稳后的恢复，同为 512 的 Curia-B 和 Curia-2-B 是 84.8 和 85.1。
limitations: 34.6 点是 256 配置失稳后的恢复，同为 512 的 Curia-B 和 Curia-2-B 是 84.8 和 85.1。
key_findings: ViT-B 以 256 分辨率重训失稳。限制背景后多任务均分 46.9→81.5，去掉 KoLeo 为 83.1，再加入 SigReg 仍为 83.1。
takeaway_med_data: 放射影像，ViT-B 的 256 和 512 分辨率结果分列。
takeaway_algo: 分步改变背景裁剪、KoLeo 与 SigReg，比较损失及不同分辨率的稳定性。
read_depth: full-text
evidence_loc: WR-036 #005，报告第 7、19 页。本地核对正文选段，图 1、2，表 2
exception_note: WR-036 #005 · 主会论文，Curia-2。
```

## 006　SkySense V2　完整保留

```paper
title: SkySense V2: A Unified Foundation Model for Multi-modal Remote Sensing
venue: ICCV
year: 2025
url: https://openaccess.thecvf.com/content/ICCV2025/html/Zhang_SkySense_V2_A_Unified_Foundation_Model_for_Multi-modal_Remote_Sensing_ICCV_2025_paper.html
venue_type: conference-main
arxiv: 2507.13812
doi: 10.1109/iccv51701.2025.00854
track: neighbor
paper_category: med-algo
problem_and_setting: 遥感中的裁剪问题。相关工作与比较对象包括 SkySense 的教师学生式多粒度学习。
method_summary: 共享语义查询聚合不同视图的对应区域。
data_and_splits: SkySense 多模态遥感及组件消融。
relevance: 遥感方向的SkySense V2，共享语义查询聚合不同视图的对应区域。
practice: 共享语义查询聚合不同视图的对应区域。
counterevidence: 整套模型还更新了主干、提示和混合专家。
limitations: 整套模型还更新了主干、提示和混合专家。
key_findings: 同一影像中的不同裁剪可能分别覆盖建筑、林地和水面。作者改为用相同查询汇集两个视图中的对应语义，再进行对齐，并做 kNN 组件消融。
takeaway_med_data: SkySense 多模态遥感及组件消融。
takeaway_algo: 共享语义查询聚合不同视图的对应区域。
read_depth: full-text
evidence_loc: WR-036 #006，报告第 10、20 页。本地核对正文选段，图 2、7、9，§4.4
exception_note: WR-036 #006 · 主会论文，SkySense V2。
```

## 007　HASD　完整保留

```paper
title: HASD: Hierarchical Adaption for Pathology Slide-Level Domain-Shift
venue: MICCAI
year: 2025
url: https://papers.miccai.org/miccai-2025/0402-Paper1963.html
venue_type: conference-main
doi: 10.1007/978-3-032-04978-0_32
track: protocol
paper_category: med-algo
problem_and_setting: 病理中的域偏移问题。相关工作与比较对象包括 UNI 图块特征、ABMIL。
method_summary: 从图块、切片到标签分布进行分层适配。
data_and_splits: HER2 分级，域内外比较。
relevance: 病理方向的HASD，从图块、切片到标签分布进行分层适配。
practice: 从图块、切片到标签分布进行分层适配。
counterevidence: 使用了目标域特征，属于域适应。
limitations: 使用了目标域特征，属于域适应。
key_findings: 同一图块编码器移到另一中心，图块、整张切片及标签分布都可能变。HER2 分级中 ABMIL 的域内外 AUROC 为 85.8／75.8，Reinhard 归一化为 85.3／75.3，HASD 为 86.1／79.9。
takeaway_med_data: HER2 分级，域内外比较。
takeaway_algo: 从图块、切片到标签分布进行分层适配。
read_depth: full-text
evidence_loc: WR-036 #007，报告第 6、20 页。本地核对正文选段，表 1、2，图 2
exception_note: WR-036 #007 · 主会论文，HASD。
```

## 008　TAPFM　完整保留

```paper
title: Single GPU Task Adaptation of Pathology Foundation Models for Whole Slide Image Analysis
venue: NeurIPS
year: 2025
url: https://proceedings.neurips.cc/paper_files/paper/2025/hash/10a3b1c30b8cceb507b9e8ddcc9a1a6a-Abstract-Conference.html
venue_type: conference-main
doi: 10.52202/085713-0378
track: field
paper_category: med-algo
problem_and_setting: 病理中的弱监督问题。相关工作与比较对象包括 UNI、GigaPath、H-Optimus-0 加 MIL。
method_summary: 分开计算聚合器和图块编码器的梯度。
data_and_splits: 整片弱监督，含院内膀胱癌 FGFR3 五折评估。
relevance: 病理方向的TAPFM，分开计算聚合器和图块编码器的梯度。
practice: 分开计算聚合器和图块编码器的梯度。
counterevidence: 聚合方式和采样也影响结果。
limitations: 聚合方式和采样也影响结果。
key_findings: 整片弱标签让编码器更新依赖图块抽样和聚合权重。把聚合器与骨干的计算图分开。院内膀胱癌 FGFR3 任务中 H-Optimus-0 + ABMIL 冻结、微调、TAPFM 的 AUC 依次为 0.8412、0.8512、0.8837。
takeaway_med_data: 整片弱监督，含院内膀胱癌 FGFR3 五折评估。
takeaway_algo: 分开计算聚合器和图块编码器的梯度。
read_depth: full-text
evidence_loc: WR-036 #008，报告第 20 页。本地核对正文选段，表 1、2，附录图 5 的训练稳定性对照
exception_note: WR-036 #008 · 主会论文，TAPFM。
```

## 009　COBRA　完整保留

```paper
title: Unsupervised Foundation Model-Agnostic Slide-Level Representation Learning
venue: CVPR
year: 2025
url: https://openaccess.thecvf.com/content/CVPR2025/html/Lenz_Unsupervised_Foundation_Model-Agnostic_Slide-Level_Representation_Learning_CVPR_2025_paper.html
venue_type: conference-main
arxiv: 2411.13623
doi: 10.1109/cvpr52734.2025.02869
track: field
paper_category: med-algo
problem_and_setting: 病理中的尺度问题。相关工作与比较对象包括 UNI、Virchow 系等冻结图块编码器与切片模型。
method_summary: 以同张切片的不同倍率和编码器构造特征视图。
data_and_splits: 冻结图块编码器，测试不同倍率及未见编码器。
relevance: 病理方向的COBRA，以同张切片的不同倍率和编码器构造特征视图。
practice: 以同张切片的不同倍率和编码器构造特征视图。
counterevidence: 比较位于整片聚合层，多编码器推理增加计算。
limitations: 比较位于整片聚合层，多编码器推理增加计算。
key_findings: 图块模型可能已对常规像素增强不敏感。改用同片不同编码器和倍率构造特征视图。多编码器推理时，三种倍率预训练相对单一 0.5 MPP 平均 AUC 提高约 1.73 点，还测试未见编码器。
takeaway_med_data: 冻结图块编码器，测试不同倍率及未见编码器。
takeaway_algo: 以同张切片的不同倍率和编码器构造特征视图。
read_depth: full-text
evidence_loc: WR-036 #009，报告第 20 页。本地核对正文选段，§4.5–4.6
exception_note: WR-036 #009 · 主会论文，COBRA。
```

## 010　THUNDER　完整保留

```paper
title: THUNDER: Tile-level Histopathology image UNDERstanding benchmark
venue: NeurIPS Datasets and Benchmarks Track
year: 2025
url: https://proceedings.neurips.cc/paper_files/paper/2025/hash/e3a2bd22ef74970b2fff74a16f806237-Abstract-Datasets_and_Benchmarks_Track.html
venue_type: conference-track
doi: 10.52202/085713-5181
track: protocol
paper_category: med-algo
problem_and_setting: 病理，评价。含 UNI2-h 的 23 个模型
practice: THUNDER 以图块为单位对照多种病理编码器和读出头，分别报告判别能力、校准误差与不变性。
method_summary: THUNDER 以图块为单位对照多种病理编码器和读出头，分别报告判别能力、校准误差与不变性。
data_and_splits: 16 个病理数据集，23 个编码器。
relevance: 正式基准专轨，在同一框架中同时记录判别、校准及增强一致性。
counterevidence: 校准依赖下游头，图块上的结论不直接推广到整张切片。
limitations: 校准依赖下游头，图块上的结论不直接推广到整张切片。
key_findings: 不同模型的判别力、特征一致性和校准排名存在差异，改变读出头也会影响校准。
takeaway_med_data: 16 个病理数据集，23 个编码器。 不同模型的判别力、特征一致性和校准排名存在差异，改变读出头也会影响校准。
takeaway_algo: THUNDER 以图块为单位对照多种病理编码器和读出头，分别报告判别能力、校准误差与不变性。
read_depth: full-text
evidence_loc: WR-036 #010，报告第 20 页。本地核对正文选段，图 5、6，补充表 S6
exception_note: WR-036 #010 · 正式基准专轨，在同一框架中同时记录判别、校准及增强一致性。
```

## 011　临床病理基准　仅保留数据与评测

```paper
title: A clinical benchmark of public self-supervised pathology foundation models
venue: Nature Communications
year: 2025
url: https://doi.org/10.1038/s41467-025-58796-1
venue_type: journal
doi: 10.1038/s41467-025-58796-1
track: protocol
paper_category: med-domain
problem_and_setting: 病理，评价。UNI、Prov-GigaPath、Virchow 系等
practice: 统一评估公开自监督病理编码器在疾病检测和生物标志物预测中的表现。
method_summary: 统一评估公开自监督病理编码器在疾病检测和生物标志物预测中的表现。
data_and_splits: 三个医疗中心，22 个切片级终点，区分诊断与标志物。
relevance: 保留临床终点及预训练接触分析，和现有病理基准有重叠。
counterevidence: 模型与数据并非独立控制，部分 MSKCC 评估样本与预训练的重叠无法排除。
limitations: 模型与数据并非独立控制，部分 MSKCC 评估样本与预训练的重叠无法排除。
key_findings: 疾病检测中多种病理模型接近，生物标志物任务上的差异更大。
takeaway_med_data: 三个医疗中心，22 个切片级终点，区分诊断与标志物。 疾病检测中多种病理模型接近，生物标志物任务上的差异更大。
takeaway_algo: 统一评估公开自监督病理编码器在疾病检测和生物标志物预测中的表现。
read_depth: full-text
evidence_loc: WR-036 #011，报告第 21 页。本地核对正文选段，结果中的疾病检测、标志物分组与讨论
exception_note: WR-036 #011 · 保留临床终点及预训练接触分析，和现有病理基准有重叠。
```

## 012　Midnight　完整保留

```paper
title: Training state-of-the-art pathology foundation models with orders of magnitude less data
venue: MICCAI
year: 2025
url: https://papers.miccai.org/miccai-2025/0947-Paper4651.html
venue_type: conference-main
doi: 10.1007/978-3-032-04984-1_55
track: protocol
paper_category: med-algo
problem_and_setting: 病理中的训练稳定性问题。相关工作与比较对象包括 DINOv2、Virchow2、UNI-2。
method_summary: 对照数据过滤、正则和高分辨率后训练。
data_and_splits: 病理切片，Midnight-92k 与 92k/392。
relevance: 病理方向的Midnight，对照数据过滤、正则和高分辨率后训练。
practice: 对照数据过滤、正则和高分辨率后训练。
counterevidence: 高分辨率版增加了训练步数，测试分辨率也改变。
limitations: 高分辨率版增加了训练步数，测试分辨率也改变。
key_findings: 原 KoLeo 且无 HSV 过滤时小模型不收敛。92k 版高分辨率后训练后，总均分 0.767→0.778，MoNuSAC Dice 0.656→0.708，HEST 相关却从 0.425 降至 0.415。
takeaway_med_data: 病理切片，Midnight-92k 与 92k/392。
takeaway_algo: 对照数据过滤、正则和高分辨率后训练。
read_depth: full-text
evidence_loc: WR-036 #012，报告第 8、21 页。本地核对正文选段，表 2、3，消融实验
exception_note: WR-036 #012 · 主会论文，Midnight。
```

## 013　LaGuadia　完整保留

```paper
title: LaGuadia: Language-Guided Adaptive Distillation from Pathology Foundation Models
venue: MICCAI
year: 2026
url: https://papers.miccai.org/miccai-2026/0542-Paper6364.html
venue_type: conference-main
doi: 10.1007/978-3-032-38062-3_30
track: field
paper_category: med-algo
problem_and_setting: 病理中的蒸馏问题。相关工作与比较对象包括 UNI、GigaPath 等多教师。
method_summary: 根据临床关键词调整多教师蒸馏权重。
data_and_splits: THCA 的描述与生存分析。
relevance: 病理方向的LaGuadia，根据临床关键词调整多教师蒸馏权重。
practice: 根据临床关键词调整多教师蒸馏权重。
counterevidence: 单队列消融，引入了文本信息。
limitations: 单队列消融，引入了文本信息。
key_findings: THCA 上均匀蒸馏使描述 METEOR 从 0.2699 到 0.2739，生存任务表列分数却从 0.5425 降到 0.5180。用临床关键词调整教师权重后为 0.5843。
takeaway_med_data: THCA 的描述与生存分析。
takeaway_algo: 根据临床关键词调整多教师蒸馏权重。
read_depth: full-text
evidence_loc: WR-036 #013，报告第 21 页。本地核对正文选段，表 4
exception_note: WR-036 #013 · 主会论文，LaGuadia。
```

## 014　SmartStu　完整保留

```paper
title: Harnessing Adversarial Distillation to Customise Debiased, Disease-Specific Pathology Foundation Models for Breast Cancer
venue: MICCAI
year: 2026
url: https://papers.miccai.org/miccai-2026/0447-Paper0753.html
venue_type: conference-main
doi: 10.1007/978-3-032-38224-5_20
track: neighbor
paper_category: med-algo
problem_and_setting: 病理中的蒸馏问题。相关工作与比较对象包括 多癌种病理教师与乳腺专用学生。
method_summary: 用干扰属性预测模型辅助对抗蒸馏。
data_and_splits: 乳腺癌，三个外部队列。
relevance: 病理方向的SmartStu，用干扰属性预测模型辅助对抗蒸馏。
practice: 用干扰属性预测模型辅助对抗蒸馏。
counterevidence: 外部任务表现不足以单独证明站点偏差已消除。
limitations: 外部任务表现不足以单独证明站点偏差已消除。
key_findings: 用边缘等干扰目标的预测模型进行对抗式蒸馏，在三个外部乳腺队列评估学生模型。
takeaway_med_data: 乳腺癌，三个外部队列。
takeaway_algo: 用干扰属性预测模型辅助对抗蒸馏。
read_depth: abstract-only
evidence_loc: WR-036 #014，报告第 21 页。书目与摘要，主会摘要与公开评议
exception_note: WR-036 #014 · 主会论文，SmartStu。
```

## 015　SpaPath-Bench　完整保留

```paper
title: Benchmarking Pathology Foundation Models for Spatial Domain Understanding
venue: MICCAI
year: 2026
url: https://papers.miccai.org/miccai-2026/0095-Paper2389.html
venue_type: conference-main
doi: 10.1007/978-3-032-38470-6_4
track: protocol
paper_category: med-algo
problem_and_setting: 病理中的评价问题。相关工作与比较对象包括 19 个现成病理编码器。
method_summary: 将编码器与空间分区算法组合比较。
data_and_splits: 42 张配对切片，19 个编码器与 7 种分区方法。
relevance: 病理方向的SpaPath-Bench，将编码器与空间分区算法组合比较。
practice: 将编码器与空间分区算法组合比较。
counterevidence: 空间连续性还受聚类和平滑影响。
limitations: 空间连续性还受聚类和平滑影响。
key_findings: 在 42 张配对切片上，将 19 个编码器和 7 种分区方法组合，用空间连续性、转录组一致性和专家参照评估组织分区。
takeaway_med_data: 42 张配对切片，19 个编码器与 7 种分区方法。
takeaway_algo: 将编码器与空间分区算法组合比较。
read_depth: abstract-only
evidence_loc: WR-036 #015，报告第 21 页。书目与摘要，主会摘要与公开评议
exception_note: WR-036 #015 · 主会论文，SpaPath-Bench。
```

## 016　PathDino　完整保留

```paper
title: Rotation-Agnostic Image Representation Learning for Digital Pathology
venue: CVPR
year: 2024
url: https://openaccess.thecvf.com/content/CVPR2024/html/Alfasly_Rotation-Agnostic_Image_Representation_Learning_for_Digital_Pathology_CVPR_2024_paper.html
venue_type: conference-main
arxiv: 2311.08359
doi: 10.1109/cvpr52733.2024.01110
track: field
paper_category: med-algo
problem_and_setting: 病理中的不变性问题。相关工作与比较对象包括 HIPT、DinoSSLPathology。
method_summary: 结合 HistoRotate 和轻量 DINO 做病理图块检索与分类。
data_and_splits: 20 倍图块预训练，多数据集评价。
relevance: 病理方向的PathDino，结合 HistoRotate 和轻量 DINO 做病理图块检索与分类。
practice: 结合 HistoRotate 和轻量 DINO 做病理图块检索与分类。
counterevidence: 网络、裁剪、增强同时改变。
limitations: 网络、裁剪、增强同时改变。
key_findings: 病理图块可以任意旋转，方向通常不改变组织类别。论文组合 HistoRotate 与轻量 DINO，并对检索、分类及多数据集做评估。
takeaway_med_data: 20 倍图块预训练，多数据集评价。
takeaway_algo: 结合 HistoRotate 和轻量 DINO 做病理图块检索与分类。
read_depth: full-text
evidence_loc: WR-036 #016，报告第 22 页。本地核对正文选段，图 1，表 3–5，局限
exception_note: WR-036 #016 · 主会论文，PathDino。
```

## 017　RMLP　完整保留

```paper
title: Randomized-MLP Regularization Improves Domain Adaptation and Interpretability in DINOv2
venue: NeurIPS
year: 2025
url: https://proceedings.neurips.cc/paper_files/paper/2025/hash/01498f17142547dadb60999c39bd0a09-Abstract-Conference.html
venue_type: conference-main
doi: 10.52202/085713-0027
track: protocol
paper_category: med-algo
problem_and_setting: 眼底中的局部性问题。相关工作与比较对象包括 原版 RETFound 与 DINOv2-S 等。
method_summary: 用图像标签可预测性检查低信息区 token，另评估随机化 MLP 适配。
data_and_splits: Eckardt、OCTID 与眼底图像。
relevance: 眼底方向的RMLP，用图像标签可预测性检查低信息区 token，另评估随机化 MLP 适配。
practice: 用图像标签可预测性检查低信息区 token，另评估随机化 MLP 适配。
counterevidence: RETFound 原版采用 MAE，随机化适配在 DINOv2 上进行，局部能预测整图标签并不等于局部信息消失。
limitations: RETFound 原版采用 MAE，随机化适配在 DINOv2 上进行，局部能预测整图标签并不等于局部信息消失。
key_findings: 检查空白区等低信息位置的 token 能否预测整图标签。Eckardt 数据上，随机森林用 RETFound 的 CLS、最低范数、最高范数 token 的准确率分别为 1.00、0.92、0.87。又查解剖对齐与分割。
takeaway_med_data: Eckardt、OCTID 与眼底图像。
takeaway_algo: 用图像标签可预测性检查低信息区 token，另评估随机化 MLP 适配。
read_depth: full-text
evidence_loc: WR-036 #017，报告第 11、22 页。本地核对正文选段，表 2、4a、4c，图 4
exception_note: WR-036 #017 · 主会论文，RMLP。
```

## 018　标准色空间 MIM　完整保留

```paper
title: Revisiting Masked Image Modeling with Standardized Color Space for Domain Generalized Fundus Photography Classification
venue: MICCAI
year: 2025
url: https://papers.miccai.org/miccai-2025/0784-Paper4143.html
venue_type: conference-main
doi: 10.1007/978-3-032-04981-0_51
track: protocol
paper_category: med-algo
problem_and_setting: 眼底中的域偏移问题。相关工作与比较对象包括 RETFound 全调、线性探测、LoRA。
method_summary: 在标准色空间重建并联合双视图学习。
data_and_splits: 4DR 留一域眼底分类。
relevance: 眼底方向的标准色空间 MIM，在标准色空间重建并联合双视图学习。
practice: 在标准色空间重建并联合双视图学习。
counterevidence: 包含重建和下游流程差异，各域排序不一致。
limitations: 包含重建和下游流程差异，各域排序不一致。
key_findings: 4DR 留一域测试中，RET-FT、RET-LP、RET-LoRA 平均准确率依次为 52.2%、48.7%、60.5%，标准色空间重建与双视图联合学习为 65.0%。
takeaway_med_data: 4DR 留一域眼底分类。
takeaway_algo: 在标准色空间重建并联合双视图学习。
read_depth: full-text
evidence_loc: WR-036 #018，报告第 22 页。本地核对正文选段，图 1，表 1–3
exception_note: WR-036 #018 · 主会论文，标准色空间 MIM。
```

## 019　RetFiner　完整保留

```paper
title: RetFiner: A Vision-Language Refinement Scheme for Retinal Foundation Models
venue: MICCAI
year: 2025
url: https://papers.miccai.org/miccai-2025/0775-Paper0660.html
venue_type: conference-main
doi: 10.1007/978-3-032-04971-1_51
track: field
paper_category: med-algo
problem_and_setting: 眼底中的语义问题。相关工作与比较对象包括 RETFound、UrFound、VisionFM。
method_summary: 以文本为辅助监督细化已有模型。
data_and_splits: 三种眼底编码器，七个分类任务。
relevance: 眼底方向的RetFiner，以文本为辅助监督细化已有模型。
practice: 以文本为辅助监督细化已有模型。
counterevidence: 额外文本是训练信息，结果针对线性探测。
limitations: 额外文本是训练信息，结果针对线性探测。
key_findings: 用文本辅助细化三个已有 OCT 模型。七个分类任务线性探测平均各提高 5.7、3.9、2.1 个百分点。
takeaway_med_data: 三种眼底编码器，七个分类任务。
takeaway_algo: 以文本为辅助监督细化已有模型。
read_depth: abstract-only
evidence_loc: WR-036 #019，报告第 22 页。书目与摘要，主会摘要，七项分类任务
exception_note: WR-036 #019 · 主会论文，RetFiner。
```

## 020　双队列 RETFound　完整保留

```paper
title: Understanding pre-training data effects in retinal foundation models using two large fundus cohorts
venue: Nature Communications
year: 2026
url: https://doi.org/10.1038/s41467-026-70077-z
venue_type: journal
doi: 10.1038/s41467-026-70077-z
track: protocol
paper_category: med-algo
problem_and_setting: 眼底，域偏移。医院与社区眼底数据，MAE 与 DINOv2
practice: 在医院与社区眼底队列分开预训练 MAE 和 DINOv2，按任务、年龄及协议报告表现。
method_summary: 在医院与社区眼底队列分开预训练 MAE 和 DINOv2，按任务、年龄及协议报告表现。
data_and_splits: Moorfields Eye Hospital 和 SDPP 两个来源，眼病与全身疾病任务。
relevance: 相同自监督模型家族跨来源对照，给出分人群方向相反的结果。
counterevidence: 来源、设备、人群结构与疾病谱同时不同，年龄亚组差值只对应指定评估。
limitations: 来源、设备、人群结构与疾病谱同时不同，年龄亚组差值只对应指定评估。
key_findings: 糖网检测线性探针中，FM-SDPP 相对 FM-MEH 的平均 AUROC 在年轻组高 0.073，在高龄组低 0.047。
takeaway_med_data: Moorfields Eye Hospital 和 SDPP 两个来源，眼病与全身疾病任务。 糖网检测线性探针中，FM-SDPP 相对 FM-MEH 的平均 AUROC 在年轻组高 0.073，在高龄组低 0.047。
takeaway_algo: 在医院与社区眼底队列分开预训练 MAE 和 DINOv2，按任务、年龄及协议报告表现。
read_depth: full-text
evidence_loc: WR-036 #020，报告第 22 页。本地核对正文选段，图 3–4、补充数据 6、讨论
exception_note: WR-036 #020 · 相同自监督模型家族跨来源对照，给出分人群方向相反的结果。
```

## 022　UrFound　完整保留

```paper
title: UrFound: Towards Universal Retinal Foundation Models via Knowledge-Guided Masked Modeling
venue: MICCAI
year: 2024
url: https://papers.miccai.org/miccai-2024/825-Paper1942.html
venue_type: conference-main
doi: 10.1007/978-3-031-72390-2_70
track: field
paper_category: med-algo
problem_and_setting: 眼底中的语义问题。相关工作与比较对象包括 RETFound 等眼底预训练模型。
method_summary: 用专家知识引导跨模态掩码预训练。
data_and_splits: 眼底照片与 OCT。
relevance: 眼底方向的UrFound，用专家知识引导跨模态掩码预训练。
practice: 用专家知识引导跨模态掩码预训练。
counterevidence: 数据和知识监督共同变化。
limitations: 数据和知识监督共同变化。
key_findings: 用眼底照片、OCT 和专家知识引导掩码学习，检查图像重建之外的语义监督对迁移是否有用。
takeaway_med_data: 眼底照片与 OCT。
takeaway_algo: 用专家知识引导跨模态掩码预训练。
read_depth: abstract-only
evidence_loc: WR-036 #022，报告第 23 页。书目与摘要，主会摘要与作者回复
exception_note: WR-036 #022 · 主会论文，UrFound。
```

## 025　FLEX　完整保留

```paper
title: Knowledge-guided adaptation of pathology foundation models effectively improves cross-domain generalization and demographic fairness
venue: Nature Communications
year: 2025
url: https://doi.org/10.1038/s41467-025-66300-y
venue_type: journal
doi: 10.1038/s41467-025-66300-y
track: protocol
paper_category: med-algo
problem_and_setting: 病理，捷径。以 CONCH + ABMIL 为核心，病理视觉语言路线
practice: FLEX 用视觉和文本知识引导任务相关信息瓶颈，考察站点和人口学因素。
method_summary: FLEX 用视觉和文本知识引导任务相关信息瓶颈，考察站点和人口学因素。
data_and_splits: TCGA 的 16 个任务，按站点保留评估形态、分子标志物及基因突变。
relevance: 既有按站点留出的对照，也有领域知识辅助的适配及公平性评估。
counterevidence: 核心对照为 CONCH 与 ABMIL，不能据此认定为 DINO 特有问题。
limitations: 核心对照为 CONCH 与 ABMIL，不能据此认定为 DINO 特有问题。
key_findings: TCGA 留站点评估的形态任务平均 AUROC 从 0.918 降至 0.853。染色标准化未完全消除中心线索。
takeaway_med_data: TCGA 的 16 个任务，按站点保留评估形态、分子标志物及基因突变。 TCGA 留站点评估的形态任务平均 AUROC 从 0.918 降至 0.853。染色标准化未完全消除中心线索。
takeaway_algo: FLEX 用视觉和文本知识引导任务相关信息瓶颈，考察站点和人口学因素。
read_depth: full-text
evidence_loc: WR-036 #025，报告第 23 页。本地核对正文选段，图 2，站点保留交叉验证
exception_note: WR-036 #025 · 既有按站点留出的对照，也有领域知识辅助的适配及公平性评估。
```

## 026　SelaVPR++　完整保留

```paper
title: SelaVPR++: Towards Seamless Adaptation of Foundation Models for Efficient Place Recognition
venue: TPAMI
year: 2026
url: https://doi.org/10.1109/tpami.2025.3629287
venue_type: journal
doi: 10.1109/tpami.2025.3629287
arxiv: 2502.16601
track: protocol
paper_category: general-algo
problem_and_setting: 地点识别中的效率问题。相关工作与比较对象包括 SelaVPR，DINOv2 上的地点识别适配。
method_summary: 旁路多尺度适配，二值初筛后用浮点描述符重排。
data_and_splits: Pitts30k 地点检索。
relevance: 地点识别方向的SelaVPR++，旁路多尺度适配，二值初筛后用浮点描述符重排。
practice: 旁路多尺度适配，二值初筛后用浮点描述符重排。
counterevidence: 表中时间不含图像编码，按 2026 年卷期记载。
limitations: 表中时间不含图像编码，按 2026 年卷期记载。
key_findings: 冻结参数仍可能要经骨干反传。改为旁路多尺度适配，检索改用二值初筛和浮点全局重排。Pitts30k 单次检索 75.53 ms 降至 0.40 或 0.51 ms。
takeaway_med_data: none
takeaway_algo: 旁路多尺度适配，二值初筛后用浮点描述符重排。
read_depth: full-text
evidence_loc: WR-036 #026，报告第 14、24 页。本地核对正文选段（预印本，另核正式出版信息），表 IV、XII、XIII
exception_note: WR-036 #026 · 计算机期刊，SelaVPR++。
```

## 027　SemVPR　完整保留

```paper
title: Efficient Visual Place Recognition Through Multimodal Semantic Knowledge Integration
venue: ICCV
year: 2025
url: https://openaccess.thecvf.com/content/ICCV2025/html/Zhang_Efficient_Visual_Place_Recognition_Through_Multimodal_Semantic_Knowledge_Integration_ICCV_2025_paper.html
venue_type: conference-main
doi: 10.1109/iccv51701.2025.00531
track: protocol
paper_category: general-algo
problem_and_setting: 地点识别中的效率问题。相关工作与比较对象包括 SALAD、SelaVPR 等。
method_summary: 在位置描述符中整合图文语义并比较不同压缩维度。
data_and_splits: Pitts30k、Tokyo24/7、SPED。
relevance: 地点识别方向的SemVPR，在位置描述符中整合图文语义并比较不同压缩维度。
practice: 在位置描述符中整合图文语义并比较不同压缩维度。
counterevidence: 教师、训练数据与描述符维度都影响结果。
limitations: 教师、训练数据与描述符维度都影响结果。
key_findings: 同一检索任务在描述符维度受限时可能换排名。把图文语义用于更紧凑的位置特征，画 Recall@1 随维数变化的曲线。
takeaway_med_data: none
takeaway_algo: 在位置描述符中整合图文语义并比较不同压缩维度。
read_depth: full-text
evidence_loc: WR-036 #027，报告第 24 页。网页端正文选读，描述符维数分析，Pitts30k、Tokyo24/7、SPED
exception_note: WR-036 #027 · 主会论文，SemVPR。
```

## 028　Concerto　完整保留

```paper
title: Concerto: Joint 2D-3D Self-Supervised Learning Emerges Spatial Representations
venue: NeurIPS
year: 2025
url: https://proceedings.neurips.cc/paper_files/paper/2025/hash/649a31f2cb31a73b92c68b15bbf44442-Abstract-Conference.html
venue_type: conference-main
doi: 10.52202/085713-2338
track: protocol
paper_category: general-algo
problem_and_setting: 三维点云中的互补性问题。相关工作与比较对象包括 Sonata 与投影到点云的 DINOv2。
method_summary: 比较二维、三维、特征拼接与联合预训练。
data_and_splits: ScanNet 验证集，冻结线性探测。
relevance: 三维点云方向的Concerto，比较二维、三维、特征拼接与联合预训练。
practice: 比较二维、三维、特征拼接与联合预训练。
counterevidence: 拼接本身已有收益，联合学习相对拼接的增量为 1.41 点。
limitations: 拼接本身已有收益，联合学习相对拼接的增量为 1.41 点。
key_findings: 冻结线性探测的 ScanNet 验证集 mIoU 分别为 DINOv2 63.09、Sonata 72.52、特征拼接 75.91、联合自监督 77.32。
takeaway_med_data: none
takeaway_algo: 比较二维、三维、特征拼接与联合预训练。
read_depth: full-text
evidence_loc: WR-036 #028，报告第 13、24 页。本地核对正文选段，图 1，表 1，§2
exception_note: WR-036 #028 · 主会论文，Concerto。
```

## 029　PointINS　完整保留

```paper
title: Towards Foundation Models for 3D Scene Understanding: Instance-Aware Self-Supervised Learning for Point Clouds
venue: CVPR
year: 2026
url: https://openaccess.thecvf.com/content/CVPR2026/html/Yang_Towards_Foundation_Models_for_3D_Scene_Understanding_Instance-Aware_Self-Supervised_Learning_CVPR_2026_paper.html
venue_type: conference-main
arxiv: 2603.25165
track: neighbor
paper_category: general-algo
problem_and_setting: 三维点云中的任务粒度问题。相关工作与比较对象包括 Sonata、DOS 等三维 SSL。
method_summary: 用几何偏移预测强化同类物体的实例区分。
data_and_splits: 室内外点云，实例与全景分割。
relevance: 三维点云方向的PointINS，用几何偏移预测强化同类物体的实例区分。
practice: 用几何偏移预测强化同类物体的实例区分。
counterevidence: 解码器和聚类也影响实例分割。
limitations: 解码器和聚类也影响实例分割。
key_findings: 语义分割表现好，却不一定能把相邻同类物体分开。按线性探测、解码器训练和全调分开测实例与全景分割，引入几何偏移预测。
takeaway_med_data: none
takeaway_algo: 用几何偏移预测强化同类物体的实例区分。
read_depth: full-text
evidence_loc: WR-036 #029，报告第 24 页。网页端正文选读，图 1，室内及室外分割表
exception_note: WR-036 #029 · 主会论文，PointINS。
```

## 030　PointCSP　完整保留

```paper
title: PointCSP: Cross-Sample Semantic Propagation and Stability Preservation in Self-Supervised Point Cloud Learning
venue: CVPR
year: 2026
url: https://openaccess.thecvf.com/content/CVPR2026/html/Yu_PointCSP_Cross-Sample_Semantic_Propagation_and_Stability_Preservation_in_Self-Supervised_Point_CVPR_2026_paper.html
venue_type: conference-main
arxiv: 2605.01759
track: neighbor
paper_category: general-algo
problem_and_setting: 三维点云中的一致性问题。相关工作与比较对象包括 Sonata 等点云模型。
method_summary: 跨样本传播语义并约束更新稳定性。
data_and_splits: 跨场景点云表示与分割。
relevance: 三维点云方向的PointCSP，跨样本传播语义并约束更新稳定性。
practice: 跨样本传播语义并约束更新稳定性。
counterevidence: 同一场景的视图一致性不能保证跨场景对应。
limitations: 同一场景的视图一致性不能保证跨场景对应。
key_findings: 同一场景的不同视图一致，不保证不同场景里的同类区域一致。借助跨样本语义传播并约束更新稳定性。
takeaway_med_data: none
takeaway_algo: 跨样本传播语义并约束更新稳定性。
read_depth: full-text
evidence_loc: WR-036 #030，报告第 24 页。网页端正文选读，图 1，点云分割比较
exception_note: WR-036 #030 · 主会论文，PointCSP。
```

## 031　Depth Anything V2　完整保留

```paper
title: Depth Anything V2
venue: NeurIPS
year: 2024
url: https://proceedings.neurips.cc/paper_files/paper/2024/hash/26cfdcd8fe6fd75cc53e92963a656c58-Abstract-Conference.html
venue_type: conference-main
doi: 10.52202/079017-0688
arxiv: 2406.09414
track: protocol
paper_category: general-algo
problem_and_setting: 单目深度中的监督质量问题。相关工作与比较对象包括 DINOv2 骨干的 Depth Anything V1。
method_summary: 对比真实标签和教师监督，另测透明及反光表面。
data_and_splits: DIML 同图监督对照、DA-2K 及透明表面挑战。
relevance: 单目深度方向的Depth Anything V2，对比真实标签和教师监督，另测透明及反光表面。
practice: 对比真实标签和教师监督，另测透明及反光表面。
counterevidence: 完整版本还改变教师规模与数据来源。
limitations: 完整版本还改变教师规模与数据来源。
key_findings: 回查透明、反光和细结构的深度真值。用同一批 DIML 图像换监督，DA-2K 准确率 80.2%→89.7%。透明表面挑战零样本 δ1 由 V1 的 0.535 到 V2 的 0.836。
takeaway_med_data: none
takeaway_algo: 对比真实标签和教师监督，另测透明及反光表面。
read_depth: full-text
evidence_loc: WR-036 #031，报告第 9、25 页。本地核对正文选段，图 3–4，表 6，附录 B.5 表 12
exception_note: WR-036 #031 · 主会论文，Depth Anything V2。
```

## 033　EndoMamba　完整保留

```paper
title: EndoMamba: An Efficient Foundation Model for Endoscopic Videos via Hierarchical Pre-training
venue: MICCAI
year: 2025
url: https://papers.miccai.org/miccai-2025/0293-Paper2130.html
venue_type: conference-main
doi: 10.1007/978-3-032-05114-1_22
track: protocol
paper_category: med-algo
problem_and_setting: 内镜中的效率问题。相关工作与比较对象包括 EndoFM、VideoMAE v2。
method_summary: 采用分层时序预训练和状态空间架构。
data_and_splits: 内镜视频，长度 32 的吞吐量对照。
relevance: 内镜方向的EndoMamba，采用分层时序预训练和状态空间架构。
practice: 采用分层时序预训练和状态空间架构。
counterevidence: 速度依赖硬件及输入，架构与数据同时变化。
limitations: 速度依赖硬件及输入，架构与数据同时变化。
key_findings: 视频记忆越长，推理瓶颈越明显。表 5 在长度 32 时 EndoFM 9.2 FPS，EndoMamba 46.7 FPS。另比较共享 MIX7 和扩展 MIX12。
takeaway_med_data: 内镜视频，长度 32 的吞吐量对照。
takeaway_algo: 采用分层时序预训练和状态空间架构。
read_depth: full-text
evidence_loc: WR-036 #033，报告第 25 页。本地核对正文选段，图 3，表 5
exception_note: WR-036 #033 · 主会论文，EndoMamba。
```

## 034　SegDINO　完整保留

```paper
title: SegDINO: Introducing Multi-Scale Structure into DINO for Efficient Medical Image Segmentation
venue: MICCAI
year: 2026
url: https://papers.miccai.org/miccai-2026/0933-Paper0067.html
venue_type: conference-main
doi: 10.1007/978-3-032-38085-2_48
track: neighbor
paper_category: med-algo
problem_and_setting: 医学分割中的尺度问题。相关工作与比较对象包括 DINOv3 单尺度拼接基线。
method_summary: 将层间特征显式变成多尺度表示，单列解码器消融。
data_and_splits: PanCT 与 TN3K。
relevance: 医学分割方向的SegDINO，将层间特征显式变成多尺度表示，单列解码器消融。
practice: 将层间特征显式变成多尺度表示，单列解码器消融。
counterevidence: 跨库同时改变模态与器官，不能单独归因于目标大小。
limitations: 跨库同时改变模态与器官，不能单独归因于目标大小。
key_findings: 把多层变成多尺度后，PanCT 的 Dice 从 0.7758 到 0.8525，仅改解码为 0.7906，两者一起为 0.8657。在 TN3K 上单加金字塔只从 0.8318 到 0.8379。
takeaway_med_data: PanCT 与 TN3K。
takeaway_algo: 将层间特征显式变成多尺度表示，单列解码器消融。
read_depth: full-text
evidence_loc: WR-036 #034，报告第 15、25 页。本地核对正文选段，表 2，§3.4
exception_note: WR-036 #034 · 主会论文，SegDINO。
```

## 035　DINO-3DRA　完整保留

```paper
title: DINO-3DRA: Leveraging 2D Foundation Model Semantics for 3D Cerebral Aneurysm Segmentation
venue: MICCAI
year: 2026
url: https://papers.miccai.org/miccai-2026/0282-Paper2993.html
venue_type: conference-main
doi: 10.1007/978-3-032-38085-2_13
track: protocol
paper_category: med-algo
problem_and_setting: 医学分割中的负迁移问题。相关工作与比较对象包括 3D U-Net 与冻结 DINOv3-S。
method_summary: 比较二维特征直接拼接、空间混合和校准。
data_and_splits: 三维动脉瘤分割，表 2 的架构消融。
relevance: 医学分割方向的DINO-3DRA，比较二维特征直接拼接、空间混合和校准。
practice: 比较二维特征直接拼接、空间混合和校准。
counterevidence: 该表和摘要中的跨队列数据口径不同。
limitations: 该表和摘要中的跨队列数据口径不同。
key_findings: 表 2 中动脉瘤 Dice 从纯 3D 的 0.871 降到朴素拼接的 0.850，空间混合及校准为 0.899。多方向输入也未自然占优。
takeaway_med_data: 三维动脉瘤分割，表 2 的架构消融。
takeaway_algo: 比较二维特征直接拼接、空间混合和校准。
read_depth: full-text
evidence_loc: WR-036 #035，报告第 15、25 页。本地核对正文选段，表 2，a1、a2、a4 行
exception_note: WR-036 #035 · 主会论文，DINO-3DRA。
```

## 036　DINO-Med3D　完整保留

```paper
title: DINO-Med3D: Bridging Dimension and Domain Gaps in Volumetric Segmentation via Progressive Adaptation
venue: MICCAI
year: 2026
url: https://papers.miccai.org/miccai-2026/0283-Paper3353.html
venue_type: conference-main
doi: 10.1007/978-3-032-38072-2_14
track: protocol
paper_category: med-algo
problem_and_setting: 医学分割中的空间上下文问题。相关工作与比较对象包括 DINOv3 从逐片到多切片输入。
method_summary: 逐步适配二维特征并改变输入切片数。
data_and_splits: MSD-Colon 与 BraTS。
relevance: 医学分割方向的DINO-Med3D，逐步适配二维特征并改变输入切片数。
practice: 逐步适配二维特征并改变输入切片数。
counterevidence: 不同器官、层厚和视野下切片数的作用不同。
limitations: 不同器官、层厚和视野下切片数的作用不同。
key_findings: MSD-Colon 上输入 1、3、5 张切片的 DSC 分别为 44.26、53.28、33.10。BraTS 的变化小得多。
takeaway_med_data: MSD-Colon 与 BraTS。
takeaway_algo: 逐步适配二维特征并改变输入切片数。
read_depth: full-text
evidence_loc: WR-036 #036，报告第 15、26 页。本地核对正文选段，表 2、3
exception_note: WR-036 #036 · 主会论文，DINO-Med3D。
```

## 037　MM-DINOv2　完整保留

```paper
title: MM-DINOv2: Adapting Foundation Models for Multi-Modal Medical Image Analysis
venue: MICCAI
year: 2025
url: https://papers.miccai.org/miccai-2025/0573-Paper1896.html
venue_type: conference-main
doi: 10.1007/978-3-032-04984-1_31
track: protocol
paper_category: med-algo
problem_and_setting: 脑 MRI中的缺失模态问题。相关工作与比较对象包括 DINOv2 直接拼接多序列。
method_summary: 比较整序列遮挡训练前后的缺模态鲁棒性。
data_and_splits: 半监督胶质瘤分类，测试时随机缺一个序列。
relevance: 脑 MRI方向的MM-DINOv2，比较整序列遮挡训练前后的缺模态鲁棒性。
practice: 比较整序列遮挡训练前后的缺模态鲁棒性。
counterevidence: 完整模态和缺模态结果分列，随机缺失不等于真实医院的缺失机制。
limitations: 完整模态和缺模态结果分列，随机缺失不等于真实医院的缺失机制。
key_findings: 随机缺一个序列时，有无整序列遮挡训练的外测 MCC 为 0.46 与 0.41。整体指标改善，个别亚型的 F1 可能下降。
takeaway_med_data: 半监督胶质瘤分类，测试时随机缺一个序列。
takeaway_algo: 比较整序列遮挡训练前后的缺模态鲁棒性。
read_depth: full-text
evidence_loc: WR-036 #037，报告第 26 页。本地核对正文选段，表 2、3
exception_note: WR-036 #037 · 主会论文，MM-DINOv2。
```

## 038　脑 MRI 空间先验　完整保留

```paper
title: Brain-Specialized Self-supervised Learning: Neuroanatomy-Aware Spatial Priors for 3D Brain MRI
venue: MICCAI
year: 2026
url: https://papers.miccai.org/miccai-2026/0123-Paper3889.html
venue_type: conference-main
doi: 10.1007/978-3-032-38069-2_5
track: neighbor
paper_category: med-algo
problem_and_setting: 脑 MRI中的空间先验问题。相关工作与比较对象包括 三维 iBOT 基线。
method_summary: 用区域纯度与熵分析空间混合，并使用距离加权去相关。
data_and_splits: 三维脑 MRI 与 ADNI。
relevance: 脑 MRI方向的脑 MRI 空间先验，用区域纯度与熵分析空间混合，并使用距离加权去相关。
practice: 用区域纯度与熵分析空间混合，并使用距离加权去相关。
counterevidence: 不同任务并非一致获益。
limitations: 不同任务并非一致获益。
key_findings: 本研究中的解剖图谱监督降低了部分任务表现。14³ 体素的 token 常横跨多个脑区，距离加权去相关在部分细粒度任务上有增益。
takeaway_med_data: 三维脑 MRI 与 ADNI。
takeaway_algo: 用区域纯度与熵分析空间混合，并使用距离加权去相关。
read_depth: full-text
evidence_loc: WR-036 #038，报告第 26 页。本地核对正文选段，表 1、2，图 3
exception_note: WR-036 #038 · 主会论文，脑 MRI 空间先验。
```

## 039　分辨率条件建模　完整保留

```paper
title: Resolution-Conditioned Representation Learning for Unified Brain MRI Modeling
venue: MICCAI
year: 2026
url: https://papers.miccai.org/miccai-2026/0886-Paper1434.html
venue_type: conference-main
doi: 10.1007/978-3-032-38239-9_45
track: protocol
paper_category: med-algo
problem_and_setting: 脑 MRI中的尺度问题。相关工作与比较对象包括 固定层厚训练、混合层厚训练。
method_summary: 将层厚作为分辨率条件，比较模拟与真实厚层影像。
data_and_splits: 脑 MRI，6 毫米模拟测试与真实临床影像分列。
relevance: 脑 MRI方向的分辨率条件建模，将层厚作为分辨率条件，比较模拟与真实厚层影像。
practice: 将层厚作为分辨率条件，比较模拟与真实厚层影像。
counterevidence: 层厚与来源可能相关。
limitations: 层厚与来源可能相关。
key_findings: 临床厚层与研究薄层 MRI 的体素信息不同。以层厚为条件，分别做模拟 6 mm 的外测和真实厚层影像的分类。
takeaway_med_data: 脑 MRI，6 毫米模拟测试与真实临床影像分列。
takeaway_algo: 将层厚作为分辨率条件，比较模拟与真实厚层影像。
read_depth: full-text
evidence_loc: WR-036 #039，报告第 26 页。本地核对正文选段，表 2–5
exception_note: WR-036 #039 · 主会论文，分辨率条件建模。
```

## 040　Dino U-Net　完整保留

```paper
title: Dino U-Net: Exploiting High-Fidelity Dense Features from Foundation Models for Medical Image Segmentation
venue: MICCAI
year: 2026
url: https://papers.miccai.org/miccai-2026/0281-Paper0995.html
venue_type: conference-main
doi: 10.1007/978-3-032-38082-1_10
track: neighbor
paper_category: med-algo
problem_and_setting: 医学分割中的读出问题。相关工作与比较对象包括 冻结 DINOv3，多尺度 1×1 投影。
method_summary: 比较特征降维投影和保真投影。
data_and_splits: 冻结 DINOv3，四种模型规模。
relevance: 医学分割方向的Dino U-Net，比较特征降维投影和保真投影。
practice: 比较特征降维投影和保真投影。
counterevidence: 分割指标不能单独定位信息损失的环节。
limitations: 分割指标不能单独定位信息损失的环节。
key_findings: 现成特征接到解码器时可能在降维处损失局部信息。四个规模替换为保真投影后，表 4 报 Dice 增量为 0.56–0.79 点。
takeaway_med_data: 冻结 DINOv3，四种模型规模。
takeaway_algo: 比较特征降维投影和保真投影。
read_depth: full-text
evidence_loc: WR-036 #040，报告第 26 页。本地核对正文选段，表 2–4
exception_note: WR-036 #040 · 主会论文，Dino U-Net。
```

## 041　Glasses　完整保留

```paper
title: Glasses: Adapter-Enhanced DINOv3 with Boundary-Aware Multi-Scale Representations for Medical Image Segmentation
venue: MICCAI
year: 2026
url: https://papers.miccai.org/miccai-2026/0429-Paper1781.html
venue_type: conference-main
doi: 10.1007/978-3-032-38085-2_22
track: neighbor
paper_category: med-algo
problem_and_setting: 医学分割中的边界问题。相关工作与比较对象包括 DINOv3 与多尺度适配。
method_summary: 对比独立式和嵌套式边界监督。
data_and_splits: Synapse 分割。
relevance: 医学分割方向的Glasses，对比独立式和嵌套式边界监督。
practice: 对比独立式和嵌套式边界监督。
counterevidence: Dice 与 HD 分列，原表未写 HD95。
limitations: Dice 与 HD 分列，原表未写 HD95。
key_findings: Synapse 上将独立边界监督改为嵌套式，Dice 从 82.99 到 83.52，HD 从 19.49 到 12.28 mm。区域均分容易低估边界差异。
takeaway_med_data: Synapse 分割。
takeaway_algo: 对比独立式和嵌套式边界监督。
read_depth: full-text
evidence_loc: WR-036 #041，报告第 27 页。本地核对正文选段，表 3 最后两行
exception_note: WR-036 #041 · 主会论文，Glasses。
```

## 043　DINO-Reg　完整保留

```paper
title: DINO-Reg: Efficient Multimodal Image Registration With Distilled Features
venue: IEEE TMI
year: 2025
url: https://doi.org/10.1109/tmi.2025.3567247
venue_type: journal
doi: 10.1109/tmi.2025.3567247
track: neighbor
paper_category: med-algo
problem_and_setting: 配准中的效率问题。相关工作与比较对象包括 二维 DINOv2 特征逐片用于三维配准。
method_summary: 先提取二维表征、逐对做 PCA，再蒸馏到三维学生。
data_and_splits: 多模态三维配准。
relevance: 配准方向的DINO-Reg，先提取二维表征、逐对做 PCA，再蒸馏到三维学生。
practice: 先提取二维表征、逐对做 PCA，再蒸馏到三维学生。
counterevidence: 时间只针对特征提取，蒸馏另需训练。
limitations: 时间只针对特征提取，蒸馏另需训练。
key_findings: 为稠密配准上采样提特征、按配对做 PCA，形成时间与显存瓶颈。将特征蒸馏给三维学生网络，作者报告特征提取时间节省约 99%。
takeaway_med_data: 多模态三维配准。
takeaway_algo: 先提取二维表征、逐对做 PCA，再蒸馏到三维学生。
read_depth: full-text
evidence_loc: WR-036 #043，报告第 27 页。网页端正文选读，方法中 DINO-Reg 与蒸馏学生比较
exception_note: WR-036 #043 · 计算机期刊，DINO-Reg。
```

## 044　S²DC　完整保留

```paper
title: Structure-aware Semantic Discrepancy and Consistency for 3D Medical Image Self-supervised Learning
venue: ICCV
year: 2025
url: https://openaccess.thecvf.com/content/ICCV2025/html/Pan_Structure-aware_Semantic_Discrepancy_and_Consistency_for_3D_Medical_Image_Self-supervised_ICCV_2025_paper.html
venue_type: conference-main
arxiv: 2507.02581
doi: 10.1109/iccv51701.2025.01884
track: neighbor
paper_category: med-algo
problem_and_setting: 医学分割中的一致性问题。相关工作与比较对象包括 VoCo、SwinMM、Swin UNETR。
method_summary: 以局部邻域分布约束结构一致性。
data_and_splits: BTCV 13 个器官，轮廓系数和相似度图。
relevance: 医学分割方向的S²DC，以局部邻域分布约束结构一致性。
practice: 以局部邻域分布约束结构一致性。
counterevidence: 器官层面的分析不能替代病灶级结果。
limitations: 器官层面的分析不能替代病灶级结果。
key_findings: 固定大小 patch 不等于一个解剖结构。以相似度图和 BTCV 13 器官轮廓系数诊断同器官不聚、异器官不分，再用邻域分布构造一致性。
takeaway_med_data: BTCV 13 个器官，轮廓系数和相似度图。
takeaway_algo: 以局部邻域分布约束结构一致性。
read_depth: full-text
evidence_loc: WR-036 #044，报告第 27 页。网页端正文选读，图 1、5，表 3
exception_note: WR-036 #044 · 主会论文，S²DC。
```

## 045　VoCo　完整保留

```paper
title: VoCo: A Simple-yet-Effective Volume Contrastive Learning Framework for 3D Medical Image Analysis
venue: CVPR
year: 2024
url: https://openaccess.thecvf.com/content/CVPR2024/html/Wu_VoCo_A_Simple-yet-Effective_Volume_Contrastive_Learning_Framework_for_3D_Medical_CVPR_2024_paper.html
venue_type: conference-main
arxiv: 2402.17300
doi: 10.1109/cvpr52733.2024.02158
track: neighbor
paper_category: med-algo
problem_and_setting: 医学分割中的空间先验问题。相关工作与比较对象包括 三维图像对比预训练。
method_summary: 通过子体积与基准区域的关系学习空间位置。
data_and_splits: 三维医学影像体积预训练。
relevance: 医学分割方向的VoCo，通过子体积与基准区域的关系学习空间位置。
practice: 通过子体积与基准区域的关系学习空间位置。
counterevidence: 依赖相对的位置关系。
limitations: 依赖相对的位置关系。
key_findings: 不同患者的器官相对位置可作为无需标签的监督。通过裁剪子体积与一组基准区域的关系学习位置。
takeaway_med_data: 三维医学影像体积预训练。
takeaway_algo: 通过子体积与基准区域的关系学习空间位置。
read_depth: full-text
evidence_loc: WR-036 #045，报告第 27 页。网页端正文选读，图 1、方法
exception_note: WR-036 #045 · 主会论文，VoCo。
```

## 046　GVSL　完整保留

```paper
title: Geometric Visual Similarity Learning in 3D Medical Image Self-Supervised Pre-Training
venue: CVPR
year: 2023
url: https://openaccess.thecvf.com/content/CVPR2023/html/He_Geometric_Visual_Similarity_Learning_in_3D_Medical_Image_Self-Supervised_Pre-Training_CVPR_2023_paper.html
venue_type: conference-main
arxiv: 2303.00874
doi: 10.1109/cvpr52729.2023.00920
track: neighbor
paper_category: med-algo
problem_and_setting: 医学分割中的一致性问题。相关工作与比较对象包括 跨体积相似度学习。
method_summary: 联合学习局部和全局几何匹配。
data_and_splits: 跨体积医学图像。
relevance: 医学分割方向的GVSL，联合学习局部和全局几何匹配。
practice: 联合学习局部和全局几何匹配。
counterevidence: 几何和强度差异可能同时影响匹配。
limitations: 几何和强度差异可能同时影响匹配。
key_findings: 强度与几何差异会扰乱同解剖结构的相似度，联合学习全局和局部几何匹配。
takeaway_med_data: 跨体积医学图像。
takeaway_algo: 联合学习局部和全局几何匹配。
read_depth: abstract-only
evidence_loc: WR-036 #046，报告第 28 页。书目与摘要，摘要与几何匹配头
exception_note: WR-036 #046 · 主会论文，GVSL。
```

## 047　解剖不变性　完整保留

```paper
title: Anatomical Invariance Modeling and Semantic Alignment for Self-supervised Learning in 3D Medical Image Analysis
venue: ICCV
year: 2023
url: https://openaccess.thecvf.com/content/ICCV2023/html/Jiang_Anatomical_Invariance_Modeling_and_Semantic_Alignment_for_Self-supervised_Learning_in_ICCV_2023_paper.html
venue_type: conference-main
arxiv: 2302.05615
doi: 10.1109/iccv51070.2023.01453
track: neighbor
paper_category: med-algo
problem_and_setting: 医学分割中的不变性问题。相关工作与比较对象包括 三维 CT 与 MR 预训练。
method_summary: 约束跨个体同源解剖结构的语义对齐。
data_and_splits: 三维 CT 与磁共振图像。
relevance: 医学分割方向的解剖不变性，约束跨个体同源解剖结构的语义对齐。
practice: 约束跨个体同源解剖结构的语义对齐。
counterevidence: 器官对应不能证明所有细微差异都被保留。
limitations: 器官对应不能证明所有细微差异都被保留。
key_findings: 多个个体共享解剖结构，单图增强难约束跨个体的相同结构。显式建模解剖不变性和语义对齐。
takeaway_med_data: 三维 CT 与磁共振图像。
takeaway_algo: 约束跨个体同源解剖结构的语义对齐。
read_depth: full-text
evidence_loc: WR-036 #047，报告第 28 页。网页端正文选读，引言与方法
exception_note: WR-036 #047 · 主会论文，解剖不变性。
```

## 048　Adam-v2　完整保留

```paper
title: Representing Part-Whole Hierarchies in Foundation Models by Learning Localizability, Composability, and Decomposability from Anatomy via Self-Supervision
venue: CVPR
year: 2024
url: https://openaccess.thecvf.com/content/CVPR2024/html/Taher_Representing_Part-Whole_Hierarchies_in_Foundation_Models_by_Learning_Localizability_Composability_CVPR_2024_paper.html
venue_type: conference-main
arxiv: 2404.15672
doi: 10.1109/cvpr52733.2024.01071
track: neighbor
paper_category: med-algo
problem_and_setting: 医学影像中的任务粒度问题。相关工作与比较对象包括 Adam 自监督表征。
method_summary: 联合训练定位、部分组合和整体分解。
data_and_splits: 自监督解剖层级表征。
relevance: 医学影像方向的Adam-v2，联合训练定位、部分组合和整体分解。
practice: 联合训练定位、部分组合和整体分解。
counterevidence: 与本批 049 共享方法路线，不作独立复评。
limitations: 与本批 049 共享方法路线，不作独立复评。
key_findings: 多层特征不会自动编码器官与局部的关系。分别训练定位、由部分组成整体和由整体分解部分三个目标。
takeaway_med_data: 自监督解剖层级表征。
takeaway_algo: 联合训练定位、部分组合和整体分解。
read_depth: abstract-only
evidence_loc: WR-036 #048，报告第 28 页。书目与摘要，摘要、三个自监督分支
exception_note: WR-036 #048 · 主会论文，Adam-v2。
```

## 049　Adam-v2 期刊论文　完整保留

```paper
title: Autodidactic dense anatomical models
venue: MedIA
year: 2026
url: https://doi.org/10.1016/j.media.2026.104117
venue_type: journal
doi: 10.1016/j.media.2026.104117
track: neighbor
paper_category: med-algo
problem_and_setting: 医学影像中的任务粒度问题。相关工作与比较对象包括 Adam-v2、Eve-v2。
method_summary: 研究自监督稠密表征中的层级解剖关系。
data_and_splits: Adam-v2 与 Eve-v2。
relevance: 医学影像方向的Adam-v2 期刊论文，研究自监督稠密表征中的层级解剖关系。
practice: 研究自监督稠密表征中的层级解剖关系。
counterevidence: 与本批 048 为相关出版记录，未分解版本增量。
limitations: 与本批 048 为相关出版记录，未分解版本增量。
key_findings: 文章讨论如何通过自监督稠密表征编码解剖部分与整体的层级关系。
takeaway_med_data: Adam-v2 与 Eve-v2。
takeaway_algo: 研究自监督稠密表征中的层级解剖关系。
read_depth: abstract-only
evidence_loc: WR-036 #049，报告第 28 页。书目与摘要，期刊摘要，DOI 10.1016/j.media.2026.104117
exception_note: WR-036 #049 · 计算机期刊，Adam-v2 期刊论文。
```

## 050　AFiRe　完整保留

```paper
title: AFiRe: Anatomy-Driven Self-Supervised Learning for Fine-Grained Representation in Radiographic Images
venue: AAAI
year: 2025
url: https://ojs.aaai.org/index.php/AAAI/article/view/34091
venue_type: conference-main
doi: 10.1609/aaai.v39i18.34091
track: neighbor
paper_category: med-algo
problem_and_setting: 放射影像中的局部性问题。相关工作与比较对象包括 胸片等投影影像上的全局判别。
method_summary: 利用标准投照下的对应位置学习细粒度表征。
data_and_splits: 投影放射影像。
relevance: 放射影像方向的AFiRe，利用标准投照下的对应位置学习细粒度表征。
practice: 利用标准投照下的对应位置学习细粒度表征。
counterevidence: 依赖成像几何和解剖位置相似性。
limitations: 依赖成像几何和解剖位置相似性。
key_findings: 全局判别可能忽略细微结构。利用标准投照下不同患者间的对应位置增强细粒度表示。
takeaway_med_data: 投影放射影像。
takeaway_algo: 利用标准投照下的对应位置学习细粒度表征。
read_depth: full-text
evidence_loc: WR-036 #050，报告第 28 页。网页端正文选读，图 1，解剖一致性
exception_note: WR-036 #050 · 主会论文，AFiRe。
```

## 051　VasoMIM　完整保留

```paper
title: VasoMIM: Vascular Anatomy-Aware Masked Image Modeling for Vessel Segmentation
venue: AAAI
year: 2026
url: https://ojs.aaai.org/index.php/AAAI/article/view/42503
venue_type: conference-main
doi: 10.1609/aaai.v40i6.42503
track: neighbor
paper_category: med-algo
problem_and_setting: 医学分割中的裁剪问题。相关工作与比较对象包括 血管造影通用掩码重建。
method_summary: 优先遮盖血管前景并约束重建语义。
data_and_splits: 血管分割。
relevance: 医学分割方向的VasoMIM，优先遮盖血管前景并约束重建语义。
practice: 优先遮盖血管前景并约束重建语义。
counterevidence: 依赖前景选择，不能直接推广到任意结构。
limitations: 依赖前景选择，不能直接推广到任意结构。
key_findings: 前景稀少使背景主导重建。优先掩盖含血管的块，并约束重建前后的血管语义。
takeaway_med_data: 血管分割。
takeaway_algo: 优先遮盖血管前景并约束重建语义。
read_depth: abstract-only
evidence_loc: WR-036 #051，报告第 29 页。书目与摘要，摘要、图 1
exception_note: WR-036 #051 · 主会论文，VasoMIM。
```

## 052　ProbSSL　完整保留

```paper
title: Mitigating Spurious Invariance in Contrastive Learning: A Probabilistic Self-Supervised Learning Framework for Medical Image Analysis
venue: IEEE TMI
year: 2026
url: https://doi.org/10.1109/tmi.2026.3687158
venue_type: journal
doi: 10.1109/tmi.2026.3687158
track: neighbor
paper_category: med-algo
problem_and_setting: 医学影像中的不变性问题。相关工作与比较对象包括 对比学习的增强不变性。
method_summary: 用概率表示建模增强视图间不确定性。
data_and_splits: 医学分类、分割与低标注迁移。
relevance: 医学影像方向的ProbSSL，用概率表示建模增强视图间不确定性。
practice: 用概率表示建模增强视图间不确定性。
counterevidence: 对比学习的结果不构成特定 DINO 权重的缺陷证据。
limitations: 对比学习的结果不构成特定 DINO 权重的缺陷证据。
key_findings: 关键细节可能只存在于一种增强视图。将表示建模为概率分布，比较更强增强、低标注以及分类与分割。
takeaway_med_data: 医学分类、分割与低标注迁移。
takeaway_algo: 用概率表示建模增强视图间不确定性。
read_depth: abstract-only
evidence_loc: WR-036 #052，报告第 29 页。书目与摘要，期刊摘要，DOI 10.1109/TMI.2026.3687158
exception_note: WR-036 #052 · 计算机期刊，ProbSSL。
```

## 053　BOG-Pretrain　完整保留

```paper
title: Bridging the Objective Gap: A Unified Pre-Training Framework for Few-Shot Medical Image Segmentation
venue: IJCAI
year: 2026
url: https://www.ijcai.org/proceedings/2026/112
venue_type: conference-main
doi: 10.24963/ijcai.2026/112
track: neighbor
paper_category: med-algo
problem_and_setting: 医学分割中的读出问题。相关工作与比较对象包括 少样本分割中的全局对齐或重建。
method_summary: 区分稠密匹配失配和适配引起的表征漂移。
data_and_splits: 少样本医学分割。
relevance: 医学分割方向的BOG-Pretrain，区分稠密匹配失配和适配引起的表征漂移。
practice: 区分稠密匹配失配和适配引起的表征漂移。
counterevidence: 证据针对原型匹配流程。
limitations: 证据针对原型匹配流程。
key_findings: 原型匹配依赖局部边界。将预训练后的稠密匹配失配与适配后的表征漂移分开量化，再对齐训练与使用目标。
takeaway_med_data: 少样本医学分割。
takeaway_algo: 区分稠密匹配失配和适配引起的表征漂移。
read_depth: abstract-only
evidence_loc: WR-036 #053，报告第 29 页。书目与摘要，会议摘要，Drift-Gap
exception_note: WR-036 #053 · 主会论文，BOG-Pretrain。
```

## 054　AnaUS　完整保留

```paper
title: Anatomy-Anchored Self-Supervision: Distilling Vision Foundation Models for Invariant Ultrasound Representation
venue: MICCAI
year: 2026
url: https://papers.miccai.org/miccai-2026/0053-Paper1980.html
venue_type: conference-main
doi: 10.1007/978-3-032-38062-3_4
track: neighbor
paper_category: med-algo
problem_and_setting: 超声中的裁剪问题。相关工作与比较对象包括 帧级超声自监督。
method_summary: 以解剖区域为锚进行蒸馏和局部恢复。
data_and_splits: 超声 UDIAT-B。
relevance: 超声方向的AnaUS，以解剖区域为锚进行蒸馏和局部恢复。
practice: 以解剖区域为锚进行蒸馏和局部恢复。
counterevidence: 区域生成器用过图像与掩膜对。
limitations: 区域生成器用过图像与掩膜对。
key_findings: 帧级正对可能跨越不同器官。按解剖区域对齐并恢复被损坏的核心区域，分开消融区域生成与扰动。
takeaway_med_data: 超声 UDIAT-B。
takeaway_algo: 以解剖区域为锚进行蒸馏和局部恢复。
read_depth: full-text
evidence_loc: WR-036 #054，报告第 29 页。网页端正文选读，表 2，UDIAT-B
exception_note: WR-036 #054 · 主会论文，AnaUS。
```

## 055　AdvDINO　完整保留

```paper
title: AdvDINO: Domain-Adversarial Self-Supervised Representation Learning for Spatial Proteomics
venue: MIDL
year: 2026
url: https://proceedings.mlr.press/v315/su26a.html
venue_type: conference-main
track: neighbor
paper_category: med-algo
problem_and_setting: 病理，捷径。多重免疫荧光上的 DINOv2
practice: AdvDINO 在 DINOv2 中引入梯度反转，抑制切片来源信息，分别检查表型聚类、迁移和弱监督预后。
method_summary: AdvDINO 在 DINOv2 中引入梯度反转，抑制切片来源信息，分别检查表型聚类、迁移和弱监督预后。
data_and_splits: 多重免疫荧光，肺癌队列 414 位患者的 435 个原发灶样本，另考察乳腺队列。
relevance: 直接研究显微表征、切片批次与表型保留，有外部队列和下游对照。
counterevidence: 切片与患者身份可能相关。表 1 的均值与标准差不足以证明单独的生存获益。
limitations: 切片与患者身份可能相关。表 1 的均值与标准差不足以证明单独的生存获益。
key_findings: 表 1 报告 AdvDINO 和 DINOv2 的预后 C-index 分别为 0.799±0.034 与 0.789±0.028。另报告肺癌表型聚类和乳腺队列迁移。
takeaway_med_data: 多重免疫荧光，肺癌队列 414 位患者的 435 个原发灶样本，另考察乳腺队列。 表 1 报告 AdvDINO 和 DINOv2 的预后 C-index 分别为 0.799±0.034 与 0.789±0.028。另报告肺癌表型聚类和乳腺队列迁移。
takeaway_algo: AdvDINO 在 DINOv2 中引入梯度反转，抑制切片来源信息，分别检查表型聚类、迁移和弱监督预后。
read_depth: full-text
evidence_loc: WR-036 #055，报告第 29 页。本地核对正文选段，数据集说明、表 1 及跨队列分析
exception_note: WR-036 #055 · 直接研究显微表征、切片批次与表型保留，有外部队列和下游对照。
```

## 056　DINOv3-FD　仅保留方法

```paper
title: Incentivizing DINOv3 Adaptation for Medical Vision Tasks via Feature Disentanglement
venue: MIDL
year: 2026
url: https://proceedings.mlr.press/v315/he26a.html
venue_type: conference-main
track: neighbor
paper_category: med-algo
problem_and_setting: 医学影像，读出。通用 DINOv3 的参数高效适配
practice: DINOv3-FD 用两个适配分支分离任务相关与无关特征，比较正交损失和分布正则。
method_summary: DINOv3-FD 用两个适配分支分离任务相关与无关特征，比较正交损失和分布正则。
data_and_splits: RSNA、ISIC、ODIR 三组医学分类任务。
relevance: 保留双路特征分解和正交损失消融。
counterevidence: 特征正交本身不证明统计独立，表 2 中各评价指标的变化并不一致。
limitations: 特征正交本身不证明统计独立，表 2 中各评价指标的变化并不一致。
key_findings: 表 2 的 ODIR 准确率从未加两项正则的 65.84% 增至同时加入后的 73.11%，单用正交项为 66.31%。
takeaway_med_data: RSNA、ISIC、ODIR 三组医学分类任务。 表 2 的 ODIR 准确率从未加两项正则的 65.84% 增至同时加入后的 73.11%，单用正交项为 66.31%。
takeaway_algo: DINOv3-FD 用两个适配分支分离任务相关与无关特征，比较正交损失和分布正则。
read_depth: full-text
evidence_loc: WR-036 #056，报告第 30 页。本地核对正文选段，图 1、表 1–2
exception_note: WR-036 #056 · 保留双路特征分解和正交损失消融。
```

## 059　寄存器再检验　完整保留

```paper
title: Register and [CLS] tokens induce a decoupling of local and global features in large ViTs
venue: NeurIPS
year: 2025
url: https://proceedings.neurips.cc/paper_files/paper/2025/hash/01bcbd34b02f3da9700a3ddd0480c156-Abstract-Conference.html
venue_type: conference-main
doi: 10.52202/085713-0037
track: general
paper_category: general-algo
problem_and_setting: 通用视觉中的解释问题。相关工作与比较对象包括 带寄存器与不带寄存器的 ViT。
method_summary: 分析寄存器及 CLS 对局部和全局特征的影响。
data_and_splits: 不同 ViT 的注意力和 token。
relevance: 通用视觉方向的寄存器再检验，分析寄存器及 CLS 对局部和全局特征的影响。
practice: 分析寄存器及 CLS 对局部和全局特征的影响。
counterevidence: 注意力图外观不足以说明局部信息的用途。
limitations: 注意力图外观不足以说明局部信息的用途。
key_findings: 注意力图不一定能揭示局部信息如何进入全局表示。无显式寄存器时 CLS 也能产生类似现象。
takeaway_med_data: none
takeaway_algo: 分析寄存器及 CLS 对局部和全局特征的影响。
read_depth: abstract-only
evidence_loc: WR-036 #059，报告第 30 页。书目与摘要，主会摘要，局部与全局特征分析
exception_note: WR-036 #059 · 主会论文，寄存器再检验。
```

## 061　SINDER　完整保留

```paper
title: SINDER: Repairing the Singular Defects of DINOv2
venue: ECCV
year: 2024
url: https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/1055_ECCV_2024_paper.php
venue_type: conference-main
doi: 10.1007/978-3-031-72667-5_2
track: general
paper_category: general-algo
problem_and_setting: 通用视觉中的局部性问题。相关工作与比较对象包括 已有 DINOv2 权重。
method_summary: 分析权重中的奇异方向并微调修复。
data_and_splits: DINOv2 表征及下游任务。
relevance: 通用视觉方向的SINDER，分析权重中的奇异方向并微调修复。
practice: 分析权重中的奇异方向并微调修复。
counterevidence: 结果针对所分析的模型及修复方式。
limitations: 结果针对所分析的模型及修复方式。
key_findings: 从权重主奇异方向解释异常 token，尝试用微调修复，而无需从头训练带寄存器模型。
takeaway_med_data: none
takeaway_algo: 分析权重中的奇异方向并微调修复。
read_depth: abstract-only
evidence_loc: WR-036 #061，报告第 31 页。书目与摘要，摘要、奇异方向分析与下游验证
exception_note: WR-036 #061 · 主会论文，SINDER。
```

## 062　INSID3　完整保留

```paper
title: INSID3: Training-Free In-Context Segmentation with DINOv3
venue: CVPR
year: 2026
url: https://openaccess.thecvf.com/content/CVPR2026/html/Cuttano_INSID3_Training-Free_In-Context_Segmentation_with_DINOv3_CVPR_2026_paper.html
venue_type: conference-main
arxiv: 2603.28480
track: general
paper_category: general-algo
problem_and_setting: 通用视觉中的空间先验问题。相关工作与比较对象包括 DINOv3 与 DINOv2 特征。
method_summary: 用噪声输入估计位置子空间并去偏。
data_and_splits: 上下文分割、语义对应与两代 DINO 对照。
relevance: 通用视觉方向的INSID3，用噪声输入估计位置子空间并去偏。
practice: 用噪声输入估计位置子空间并去偏。
counterevidence: 对伪影训练来源的解释仍属假说。
limitations: 对伪影训练来源的解释仍属假说。
key_findings: 低复杂度图像也会导致同坐标相似。用噪声估计位置子空间并去偏，附录将同一处理用于两代模型，语义对应上的收益不同。
takeaway_med_data: none
takeaway_algo: 用噪声输入估计位置子空间并去偏。
read_depth: full-text
evidence_loc: WR-036 #062，报告第 31 页。网页端正文选读，图 4，补充表 4
exception_note: WR-036 #062 · 主会论文，INSID3。
```

## 063　DenseDINO　完整保留

```paper
title: DenseDINO: Boosting Dense Self-Supervised Learning with Token-Based Point-Level Consistency
venue: IJCAI
year: 2023
url: https://www.ijcai.org/proceedings/2023/188
venue_type: conference-main
doi: 10.24963/ijcai.2023/188
track: general
paper_category: general-algo
problem_and_setting: 通用视觉中的一致性问题。相关工作与比较对象包括 原始 DINO。
method_summary: 用跨视图同一点的对应关系监督图块。
data_and_splits: Pascal VOC 线性分割。
relevance: 通用视觉方向的DenseDINO，用跨视图同一点的对应关系监督图块。
practice: 用跨视图同一点的对应关系监督图块。
counterevidence: 坐标对应依赖已知视图变换。
limitations: 坐标对应依赖已知视图变换。
key_findings: 用同一空间点的跨视图对应监督替代仅靠全局匹配。分类接近时，Pascal VOC 线性分割 mIoU 有明显改善，论文报 +7.2。
takeaway_med_data: none
takeaway_algo: 用跨视图同一点的对应关系监督图块。
read_depth: abstract-only
evidence_loc: WR-036 #063，报告第 31 页。书目与摘要，会议摘要与线性分割实验
exception_note: WR-036 #063 · 主会论文，DenseDINO。
```

## 064　NeCo　完整保留

```paper
title: Near, far: Patch-ordering enhances vision foundation models' scene understanding
venue: ICLR
year: 2025
url: https://proceedings.iclr.cc/paper_files/paper/2025/hash/fbc9981dd6316378aee7fd5975250f21-Abstract-Conference.html
venue_type: conference-main
track: general
paper_category: general-algo
problem_and_setting: 通用视觉中的一致性问题。相关工作与比较对象包括 已有 DINOv2-registers。
method_summary: 通过师生邻居排序进行图块后训练。
data_and_splits: 已有视觉编码器和稠密场景理解。
relevance: 通用视觉方向的NeCo，通过师生邻居排序进行图块后训练。
practice: 通过师生邻居排序进行图块后训练。
counterevidence: 邻居排序取决于教师表征和参照池。
limitations: 邻居排序取决于教师表征和参照池。
key_findings: 正负二分信号不保留多个相似 patch 间的次序。用教师与学生的邻居排序做后训练，检查稠密理解。
takeaway_med_data: none
takeaway_algo: 通过师生邻居排序进行图块后训练。
read_depth: abstract-only
evidence_loc: WR-036 #064，报告第 31 页。书目与摘要，会议摘要，patch 邻居排序
exception_note: WR-036 #064 · 主会论文，NeCo。
```

## 065　Rabbit Hull　完整保留

```paper
title: Into the Rabbit Hull: From Task-Relevant Concepts in DINO to Minkowski Geometry
venue: ICLR
year: 2026
url: https://proceedings.iclr.cc/paper_files/paper/2026/hash/fa68d2dfd8eb6202e7902586197f7629-Abstract-Conference.html
venue_type: conference-main
track: general
paper_category: general-algo
problem_and_setting: 通用视觉中的解释问题。相关工作与比较对象包括 DINOv2 概念字典。
method_summary: 用过完备字典研究任务相关概念。
data_and_splits: 分类、分割和深度。
relevance: 通用视觉方向的Rabbit Hull，用过完备字典研究任务相关概念。
practice: 用过完备字典研究任务相关概念。
counterevidence: 概念激活相关性不能单独证明因果。
limitations: 概念激活相关性不能单独证明因果。
key_findings: 用过完备字典分析不同任务调用哪些概念，观察分类中的反向激活、分割中的边界与深度线索。
takeaway_med_data: none
takeaway_algo: 用过完备字典研究任务相关概念。
read_depth: abstract-only
evidence_loc: WR-036 #065，报告第 31 页。书目与摘要，会议摘要，任务相关概念
exception_note: WR-036 #065 · 主会论文，Rabbit Hull。
```

## 066　XTRA　完整保留

```paper
title: The Extra Tokens Matter: Disentangled Representation Learning with Vision Transformers
venue: ICML
year: 2026
url: https://proceedings.mlr.press/v306/tang26s.html
venue_type: conference-main
track: general
paper_category: general-algo
problem_and_setting: 通用视觉中的任务粒度问题。相关工作与比较对象包括 ViT 附加 token、DINOv2。
method_summary: 以多视图约束和多阶段聚合分解附加 token 的语义。
data_and_splits: ImageNet-1K。
relevance: 通用视觉方向的XTRA，以多视图约束和多阶段聚合分解附加 token 的语义。
practice: 以多视图约束和多阶段聚合分解附加 token 的语义。
counterevidence: 解耦指标与任务表现应分开解释。
limitations: 解耦指标与任务表现应分开解释。
key_findings: 额外 token 可承担内部计算，但不保证语义可分。用多视图约束和多阶段聚合检验能否形成部件分工并避免坍塌。
takeaway_med_data: none
takeaway_algo: 以多视图约束和多阶段聚合分解附加 token 的语义。
read_depth: abstract-only
evidence_loc: WR-036 #066，报告第 32 页。书目与摘要，PMLR 306 摘要
exception_note: WR-036 #066 · 主会论文，XTRA。
```

## 067　STELLAR　完整保留

```paper
title: Learning Sparse Visual Representations via Spatial-Semantic Factorization
venue: ICML
year: 2026
url: https://proceedings.mlr.press/v306/zhao26t.html
venue_type: conference-main
track: general
paper_category: general-algo
problem_and_setting: 通用视觉中的不变性问题。相关工作与比较对象包括 DINO 式不变对齐与 MAE 式重建。
method_summary: 以低秩分解区分语义身份和空间分布。
data_and_splits: 图像重建与语义迁移。
relevance: 通用视觉方向的STELLAR，以低秩分解区分语义身份和空间分布。
practice: 以低秩分解区分语义身份和空间分布。
counterevidence: 结果依赖容量和读出协议。
limitations: 结果依赖容量和读出协议。
key_findings: 全局语义需要对变换稳定，局部重建需要保留空间布局。用低秩分解把概念与空间分布分开处理。
takeaway_med_data: none
takeaway_algo: 以低秩分解区分语义身份和空间分布。
read_depth: abstract-only
evidence_loc: WR-036 #067，报告第 32 页。书目与摘要，PMLR 306 摘要
exception_note: WR-036 #067 · 主会论文，STELLAR。
```

## 068　组合泛化测试　完整保留

```paper
title: Are Object-Centric Representations Better at Compositional Generalization?
venue: ICML
year: 2026
url: https://proceedings.mlr.press/v306/kapl26b.html
venue_type: conference-main
track: protocol
paper_category: general-algo
problem_and_setting: 通用视觉中的评价问题。相关工作与比较对象包括 DINOv2、SigLIP2 和对象中心表征。
method_summary: 在可控场景中留出未见属性组合。
data_and_splits: 合成视觉问答，改变训练数据及下游预算。
relevance: 通用视觉方向的组合泛化测试，在可控场景中留出未见属性组合。
practice: 在可控场景中留出未见属性组合。
counterevidence: 场景难度和数据量改变结论。
limitations: 场景难度和数据量改变结论。
key_findings: 在可控世界中留出属性组合。简单情形密集表示可能占优，困难组合与低样本时对象中心方案更有优势。
takeaway_med_data: none
takeaway_algo: 在可控场景中留出未见属性组合。
read_depth: abstract-only
evidence_loc: WR-036 #068，报告第 32 页。书目与摘要，PMLR 306 摘要
exception_note: WR-036 #068 · 主会论文，组合泛化测试。
```

## 069　SimDINO　完整保留

```paper
title: Simplifying DINO via Coding Rate Regularization
venue: ICML
year: 2025
url: https://proceedings.mlr.press/v267/wu25ar.html
venue_type: conference-main
track: general
paper_category: general-algo
problem_and_setting: 通用视觉中的训练稳定性问题。相关工作与比较对象包括 DINO、DINOv2。
method_summary: 以显式编码率正则简化自蒸馏目标。
data_and_splits: DINO 与 DINOv2，多种架构及超参数。
relevance: 通用视觉方向的SimDINO，以显式编码率正则简化自蒸馏目标。
practice: 以显式编码率正则简化自蒸馏目标。
counterevidence: 不同训练预算下的稳定性不能直接互推。
limitations: 不同训练预算下的稳定性不能直接互推。
key_findings: 复杂防坍塌配方可能在迁移时变脆。用显式编码率正则简化目标，并测试架构和超参数鲁棒性。
takeaway_med_data: none
takeaway_algo: 以显式编码率正则简化自蒸馏目标。
read_depth: abstract-only
evidence_loc: WR-036 #069，报告第 32 页。书目与摘要，PMLR 267 摘要
exception_note: WR-036 #069 · 主会论文，SimDINO。
```

## 070　ExPLoRA　完整保留

```paper
title: ExPLoRA: Parameter-Efficient Extended Pre-Training to Adapt Vision Transformers under Domain Shifts
venue: ICML
year: 2025
url: https://proceedings.mlr.press/v267/khanna25a.html
venue_type: conference-main
track: neighbor
paper_category: general-algo
problem_and_setting: 遥感中的效率问题。相关工作与比较对象包括 自然图像 DINOv2、MAE、LoRA。
method_summary: 在目标域无标注预训练中使用低秩适配并解冻少量层。
data_and_splits: 卫星影像线性探测和微调。
relevance: 遥感方向的ExPLoRA，在目标域无标注预训练中使用低秩适配并解冻少量层。
practice: 在目标域无标注预训练中使用低秩适配并解冻少量层。
counterevidence: 可训练参数量不等于总计算开销。
limitations: 可训练参数量不等于总计算开销。
key_findings: 把低秩适配提前到目标域无标签继续预训练，释放一至两个 Transformer 块，比较后续线性与微调性能。
takeaway_med_data: none
takeaway_algo: 在目标域无标注预训练中使用低秩适配并解冻少量层。
read_depth: abstract-only
evidence_loc: WR-036 #070，报告第 32 页。书目与摘要，PMLR 267 摘要与 PEFT 消融
exception_note: WR-036 #070 · 主会论文，ExPLoRA。
```

## 072　仅裁剪的 DINOv2　完整保留

```paper
title: You Don’t Need Domain-Specific Data Augmentations When Scaling Self-Supervised Learning
venue: NeurIPS
year: 2024
url: https://proceedings.neurips.cc/paper_files/paper/2024/hash/d2964af7bd4e891297a39dc9085fa754-Abstract-Conference.html
venue_type: conference-main
doi: 10.52202/079017-3686
track: general
paper_category: general-algo
problem_and_setting: 通用视觉中的不变性问题。相关工作与比较对象包括 DINOv2 标准增强组。
method_summary: 比较只做裁剪和常规增强的规模效应。
data_and_splits: 大规模视觉自监督。
relevance: 通用视觉方向的仅裁剪的 DINOv2，比较只做裁剪和常规增强的规模效应。
practice: 比较只做裁剪和常规增强的规模效应。
counterevidence: 不能外推到小样本或其他训练预算。
limitations: 不能外推到小样本或其他训练预算。
key_findings: 数据和算力充足时，只做裁剪且不缩放也能得到很强表征。消融结论会随训练规模变化。
takeaway_med_data: none
takeaway_algo: 比较只做裁剪和常规增强的规模效应。
read_depth: abstract-only
evidence_loc: WR-036 #072，报告第 33 页。书目与摘要，主会摘要
exception_note: WR-036 #072 · 主会论文，仅裁剪的 DINOv2。
```

## 073　Franca　完整保留

```paper
title: Franca: Nested Matryoshka Clustering for Scalable Visual Representation Learning
venue: CVPR
year: 2026
url: https://openaccess.thecvf.com/content/CVPR2026/html/Venkataramanan_Franca_Nested_Matryoshka_Clustering_for_Scalable_Visual_Representation_Learning_CVPR_2026_paper.html
venue_type: conference-main
arxiv: 2507.14137
track: general
paper_category: general-algo
problem_and_setting: 通用视觉中的效率问题。相关工作与比较对象包括 DINOv2 的低维读出。
method_summary: 通过嵌套聚类监督不同长度的特征前缀。
data_and_splits: 视觉表征压缩。
relevance: 通用视觉方向的Franca，通过嵌套聚类监督不同长度的特征前缀。
practice: 通过嵌套聚类监督不同长度的特征前缀。
counterevidence: 原始 DINOv2 未针对直接截断训练。
limitations: 原始 DINOv2 未针对直接截断训练。
key_findings: 考察压缩后语义是否保留，用嵌套聚类让不同前缀维度都可用，比较精度随维度下降曲线。
takeaway_med_data: none
takeaway_algo: 通过嵌套聚类监督不同长度的特征前缀。
read_depth: full-text
evidence_loc: WR-036 #073，报告第 33 页。网页端正文选读，图 4，压缩分析
exception_note: WR-036 #073 · 主会论文，Franca。
```

## 074　三维感知微调　完整保留

```paper
title: Improving 2D Feature Representations by 3D-Aware Fine-Tuning
venue: ECCV
year: 2024
url: https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/176_ECCV_2024_paper.php
venue_type: conference-main
doi: 10.1007/978-3-031-72627-9_4
track: neighbor
paper_category: general-algo
problem_and_setting: 三维场景中的空间上下文问题。相关工作与比较对象包括 二维 DINOv2。
method_summary: 以三维高斯表示和重渲染建立跨视图对应。
data_and_splits: 多视角图像、分割及深度线性探测。
relevance: 三维场景方向的三维感知微调，以三维高斯表示和重渲染建立跨视图对应。
practice: 以三维高斯表示和重渲染建立跨视图对应。
counterevidence: 几何信息与配准质量影响结果。
limitations: 几何信息与配准质量影响结果。
key_findings: 把多视角特征提升到三维高斯表示再重渲染，提供同一物理点的一致监督。用分割和深度线性探测验证。
takeaway_med_data: none
takeaway_algo: 以三维高斯表示和重渲染建立跨视图对应。
read_depth: full-text
evidence_loc: WR-036 #074，报告第 33 页。网页端正文选读，正文方法、附录 A
exception_note: WR-036 #074 · 主会论文，三维感知微调。
```

## 075　DINO-Tracker　完整保留

```paper
title: DINO-Tracker: Taming DINO for Self-Supervised Point Tracking in a Single Video
venue: ECCV
year: 2024
url: https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/3799_ECCV_2024_paper.php
venue_type: conference-main
doi: 10.1007/978-3-031-73347-5_21
arxiv: 2403.14548
track: neighbor
paper_category: general-algo
problem_and_setting: 视频跟踪中的局部性问题。相关工作与比较对象包括 DINO 对应与光流。
method_summary: 联合 DINO 对应和光流进行单视频适配。
data_and_splits: 单视频点跟踪。
relevance: 视频跟踪方向的DINO-Tracker，联合 DINO 对应和光流进行单视频适配。
practice: 联合 DINO 对应和光流进行单视频适配。
counterevidence: 有测试时优化成本。
limitations: 有测试时优化成本。
key_findings: 长时语义对应和亚像素短时精度各有所长。在同一视频中用互补信号适配跟踪。
takeaway_med_data: none
takeaway_algo: 联合 DINO 对应和光流进行单视频适配。
read_depth: full-text
evidence_loc: WR-036 #075，报告第 33 页。网页端正文选读，补充材料中 DINO 对应与光流
exception_note: WR-036 #075 · 主会论文，DINO-Tracker。
```

## 076　Dinomaly　完整保留

```paper
title: Dinomaly: The Less Is More Philosophy in Multi-Class Unsupervised Anomaly Detection
venue: CVPR
year: 2025
url: https://openaccess.thecvf.com/content/CVPR2025/html/Guo_Dinomaly_The_Less_Is_More_Philosophy_in_Multi-Class_Unsupervised_Anomaly_CVPR_2025_paper.html
venue_type: conference-main
arxiv: 2405.14325
doi: 10.1109/cvpr52734.2025.01900
track: neighbor
paper_category: general-algo
problem_and_setting: 工业异常中的捷径问题。相关工作与比较对象包括 DINOv2 等编码器和多类重建检测。
method_summary: 比较噪声瓶颈、注意力及重建损失。
data_and_splits: 多类无监督异常检测。
relevance: 工业异常方向的Dinomaly，比较噪声瓶颈、注意力及重建损失。
practice: 比较噪声瓶颈、注意力及重建损失。
counterevidence: 主要检验下游重建流程。
limitations: 主要检验下游重建流程。
key_findings: 重建器若对正常与异常都能近似复制，误差就失去区分度。考察噪声瓶颈、注意力、损失与编码器组件。
takeaway_med_data: none
takeaway_algo: 比较噪声瓶颈、注意力及重建损失。
read_depth: full-text
evidence_loc: WR-036 #076，报告第 34 页。网页端正文选读，引言、组件实验
exception_note: WR-036 #076 · 主会论文，Dinomaly。
```

## 077　DFF-Adapter　完整保留

```paper
title: Fine-Grained DINO Tuning with Dual Supervision for Face Forgery Detection
venue: AAAI
year: 2026
url: https://ojs.aaai.org/index.php/AAAI/article/view/38275
venue_type: conference-main
doi: 10.1609/aaai.v40i15.38275
track: neighbor
paper_category: general-algo
problem_and_setting: 图像取证中的任务粒度问题。相关工作与比较对象包括 DINOv2 任务微调。
method_summary: 将操作类型与真伪识别联合监督。
data_and_splits: 人脸伪造检测。
relevance: 图像取证方向的DFF-Adapter，将操作类型与真伪识别联合监督。
practice: 将操作类型与真伪识别联合监督。
counterevidence: 引入额外操作类型标签。
limitations: 引入额外操作类型标签。
key_findings: 真假标签合并多类不同伪影。把细粒度操作类型和真实性联合监督，检查是否增强局部敏感性。
takeaway_med_data: none
takeaway_algo: 将操作类型与真伪识别联合监督。
read_depth: abstract-only
evidence_loc: WR-036 #077，报告第 34 页。书目与摘要，摘要与双任务设计
exception_note: WR-036 #077 · 主会论文，DFF-Adapter。
```

## 078　未知物分割　完整保留

```paper
title: A Likelihood Ratio-Based Approach to Segmenting Unknown Objects
venue: IJCV
year: 2025
url: https://doi.org/10.1007/s11263-025-02509-0
venue_type: journal
doi: 10.1007/s11263-025-02509-0
track: neighbor
paper_category: general-algo
problem_and_setting: 开放集分割中的遗忘问题。相关工作与比较对象包括 DINOv2 与异常评分。
method_summary: 用外接估计器和似然比分数融合未知物证据。
data_and_splits: 已知类别与未知物分割。
relevance: 开放集分割方向的未知物分割，用外接估计器和似然比分数融合未知物证据。
practice: 用外接估计器和似然比分数融合未知物证据。
counterevidence: 离群监督来源会影响横向比较。
limitations: 离群监督来源会影响横向比较。
key_findings: 为已知类分割模型引入离群监督可能影响原表示。外接轻量估计模块，用似然比融合已知和未知得分。
takeaway_med_data: none
takeaway_algo: 用外接估计器和似然比分数融合未知物证据。
read_depth: full-text
evidence_loc: WR-036 #078，报告第 34 页。本地核对正文选段，表 4，DINOv2 评分对照
exception_note: WR-036 #078 · 计算机期刊，未知物分割。
```

## 079　层级掩码　完整保留

```paper
title: Evolved Hierarchical Masking for Self-Supervised Learning
venue: TPAMI
year: 2025
url: https://doi.org/10.1109/tpami.2024.3490776
venue_type: journal
doi: 10.1109/tpami.2024.3490776
track: general
paper_category: general-algo
problem_and_setting: 通用视觉中的裁剪问题。相关工作与比较对象包括 固定掩码的 MIM。
method_summary: 让训练掩码随学习进度从纹理过渡到语义。
data_and_splits: 掩码图像建模预训练。
relevance: 通用视觉方向的层级掩码，让训练掩码随学习进度从纹理过渡到语义。
practice: 让训练掩码随学习进度从纹理过渡到语义。
counterevidence: 优化日程和掩码集合都影响结果。
limitations: 优化日程和掩码集合都影响结果。
key_findings: 模型早、晚期能理解的内容不同。让掩码随模型从纹理到语义层级逐步变化。
takeaway_med_data: none
takeaway_algo: 让训练掩码随学习进度从纹理过渡到语义。
read_depth: abstract-only
evidence_loc: WR-036 #079，报告第 34 页。书目与摘要，期刊摘要，DOI 10.1109/TPAMI.2024.3490776
exception_note: WR-036 #079 · 计算机期刊，层级掩码。
```

## 082　Virchow　完整保留

```paper
title: A foundation model for clinical-grade computational pathology and rare cancers detection
venue: Nature Medicine
year: 2024
url: https://doi.org/10.1038/s41591-024-03141-0
venue_type: journal
doi: 10.1038/s41591-024-03141-0
track: field
paper_category: med-algo
problem_and_setting: 病理，基线。病理 DINOv2
practice: Virchow 以大规模临床切片进行自监督预训练，评估泛癌检测、标志物和细胞识别。
method_summary: Virchow 以大规模临床切片进行自监督预训练，评估泛癌检测、标志物和细胞识别。
data_and_splits: 约 150 万张全切片，泛癌检测包括 9 种常见和 7 种罕见癌症。
relevance: 后续病理 DINO 研究的重要前作，有常见与罕见癌种的独立评价。
counterevidence: 区分 Virchow 与 Virchow2 的训练配方，标本级评价不能替代细胞级指标。
limitations: 区分 Virchow 与 Virchow2 的训练配方，标本级评价不能替代细胞级指标。
key_findings: 原文摘要报告跨 9 种常见及 7 种罕见癌症的标本级泛癌检测 AUROC 为 0.95。
takeaway_med_data: 约 150 万张全切片，泛癌检测包括 9 种常见和 7 种罕见癌症。 原文摘要报告跨 9 种常见及 7 种罕见癌症的标本级泛癌检测 AUROC 为 0.95。
takeaway_algo: Virchow 以大规模临床切片进行自监督预训练，评估泛癌检测、标志物和细胞识别。
read_depth: full-text
evidence_loc: WR-036 #082，报告第 35 页。本地核对正文选段，摘要、预训练数据及泛癌检测结果
exception_note: WR-036 #082 · 后续病理 DINO 研究的重要前作，有常见与罕见癌种的独立评价。
```

## 083　Prov-GigaPath　完整保留

```paper
title: A whole-slide foundation model for digital pathology from real-world data
venue: Nature
year: 2024
url: https://doi.org/10.1038/s41586-024-07441-w
venue_type: journal
doi: 10.1038/s41586-024-07441-w
track: field
paper_category: med-algo
problem_and_setting: 病理，基线。DINOv2 图块表征与切片编码
practice: Prov-GigaPath 在 DINOv2 图块学习后用 LongNet 进行长序列整片建模。
method_summary: Prov-GigaPath 在 DINOv2 图块学习后用 LongNet 进行长序列整片建模。
data_and_splits: Providence 的 28 个癌症中心，171,189 张切片，约 13 亿个图块。
relevance: 整片模型原始出处，能追踪图块与切片两级学习及后续基准的差异。
counterevidence: 图块编码器单独评估和使用完整整片模型的结果不可直接互换。
limitations: 图块编码器单独评估和使用完整整片模型的结果不可直接互换。
key_findings: 原文区分 DINOv2 图块预训练和整片级 LongNet 训练，覆盖 31 种主要组织类型。
takeaway_med_data: Providence 的 28 个癌症中心，171,189 张切片，约 13 亿个图块。 原文区分 DINOv2 图块预训练和整片级 LongNet 训练，覆盖 31 种主要组织类型。
takeaway_algo: Prov-GigaPath 在 DINOv2 图块学习后用 LongNet 进行长序列整片建模。
read_depth: full-text
evidence_loc: WR-036 #083，报告第 35 页。本地核对正文选段，摘要与双阶段预训练方法
exception_note: WR-036 #083 · 整片模型原始出处，能追踪图块与切片两级学习及后续基准的差异。
```

## 085　SkySense　完整保留

```paper
title: SkySense: A Multi-Modal Remote Sensing Foundation Model Towards Universal Interpretation for Earth Observation Imagery
venue: CVPR
year: 2024
url: https://openaccess.thecvf.com/content/CVPR2024/html/Guo_SkySense_A_Multi-Modal_Remote_Sensing_Foundation_Model_Towards_Universal_Interpretation_CVPR_2024_paper.html
venue_type: conference-main
arxiv: 2312.10115
track: field
paper_category: general-algo
problem_and_setting: 遥感中的基线问题。相关工作与比较对象包括 多模态遥感教师学生自监督。
method_summary: 地理对齐后联合多粒度与跨模态学习。
data_and_splits: 多模态遥感。
relevance: 遥感方向的SkySense，地理对齐后联合多粒度与跨模态学习。
practice: 地理对齐后联合多粒度与跨模态学习。
counterevidence: 同属 DINO 技术路线不能推出使用某个 Meta 检查点。
limitations: 同属 DINO 技术路线不能推出使用某个 Meta 检查点。
key_findings: 利用地理对齐图像、多粒度对比和跨模态对齐。后作检查裁剪后的语义对应和分立骨干开销。
takeaway_med_data: none
takeaway_algo: 地理对齐后联合多粒度与跨模态学习。
read_depth: full-text
evidence_loc: WR-036 #085，报告第 35 页。网页端正文选读，图 3，多粒度对比
exception_note: WR-036 #085 · 主会论文，SkySense。
```

## 086　SelaVPR　完整保留

```paper
title: Towards Seamless Adaptation of Pre-trained Models for Visual Place Recognition
venue: ICLR
year: 2024
url: https://iclr.cc/virtual/2024/poster/18569
venue_type: conference-main
track: field
paper_category: general-algo
problem_and_setting: 地点识别中的基线问题。相关工作与比较对象包括 DINOv2 适配器。
method_summary: 将全局地点检索和局部匹配结合。
data_and_splits: 地点识别和地标重排。
relevance: 地点识别方向的SelaVPR，将全局地点检索和局部匹配结合。
practice: 将全局地点检索和局部匹配结合。
counterevidence: 有监督适配，另有重排开销。
limitations: 有监督适配，另有重排开销。
key_findings: 把全局检索与局部地标匹配结合，附录可见预训练局部匹配与任务适配后的差异。
takeaway_med_data: none
takeaway_algo: 将全局地点检索和局部匹配结合。
read_depth: full-text
evidence_loc: WR-036 #086，报告第 36 页。网页端正文选读，图 1、附录图 6
exception_note: WR-036 #086 · 主会论文，SelaVPR。
```

## 087　SALAD　完整保留

```paper
title: Optimal Transport Aggregation for Visual Place Recognition
venue: CVPR
year: 2024
url: https://openaccess.thecvf.com/content/CVPR2024/html/Izquierdo_Optimal_Transport_Aggregation_for_Visual_Place_Recognition_CVPR_2024_paper.html
venue_type: conference-main
arxiv: 2311.15937
doi: 10.1109/cvpr52733.2024.01672
track: field
paper_category: general-algo
problem_and_setting: 地点识别中的基线问题。相关工作与比较对象包括 DINOv2 地点检索。
method_summary: 使用最优传输聚合局部特征。
data_and_splits: DINOv2 地点检索。
relevance: 地点识别方向的SALAD，使用最优传输聚合局部特征。
practice: 使用最优传输聚合局部特征。
counterevidence: 描述符维度与检索协议影响比较。
limitations: 描述符维度与检索协议影响比较。
key_findings: 在 DINOv2 上使用最优传输聚合，让与场景无关的特征可被忽略。
takeaway_med_data: none
takeaway_algo: 使用最优传输聚合局部特征。
read_depth: full-text
evidence_loc: WR-036 #087，报告第 36 页。网页端正文选读，图 1 与聚合方法
exception_note: WR-036 #087 · 主会论文，SALAD。
```

## 088　Sonata　完整保留

```paper
title: Sonata: Self-Supervised Learning of Reliable Point Representations
venue: CVPR
year: 2025
url: https://openaccess.thecvf.com/content/CVPR2025/html/Wu_Sonata_Self-Supervised_Learning_of_Reliable_Point_Representations_CVPR_2025_paper.html
venue_type: conference-main
arxiv: 2503.16429
doi: 10.1109/cvpr52734.2025.02067
track: field
paper_category: general-algo
problem_and_setting: 三维点云中的捷径问题。相关工作与比较对象包括 点云教师学生自蒸馏。
method_summary: 分析高度、法向及监督尺度产生的捷径。
data_and_splits: 点云自监督、线性探测与全量微调。
relevance: 三维点云方向的Sonata，分析高度、法向及监督尺度产生的捷径。
practice: 分析高度、法向及监督尺度产生的捷径。
counterevidence: 原生点云训练，不能等同于直接迁移图像权重。
limitations: 原生点云训练，不能等同于直接迁移图像权重。
key_findings: 全调好仍可能只学到高度、法向等捷径。用线性探测、扰乱空间线索和改变监督尺度检验表征。
takeaway_med_data: none
takeaway_algo: 分析高度、法向及监督尺度产生的捷径。
read_depth: full-text
evidence_loc: WR-036 #088，报告第 36 页。网页端正文选读，正文动机与 CVPR 主会目录
exception_note: WR-036 #088 · 主会论文，Sonata。
```

## 089　Depth Anything V1　完整保留

```paper
title: Depth Anything: Unleashing the Power of Large-Scale Unlabeled Data
venue: CVPR
year: 2024
url: https://openaccess.thecvf.com/content/CVPR2024/html/Yang_Depth_Anything_Unleashing_the_Power_of_Large-Scale_Unlabeled_Data_CVPR_2024_paper.html
venue_type: conference-main
arxiv: 2401.10891
doi: 10.1109/cvpr52733.2024.00987
track: field
paper_category: general-algo
problem_and_setting: 单目深度中的基线问题。相关工作与比较对象包括 DINOv2 初始化的深度模型。
method_summary: 以标注和无标注数据学习单目深度。
data_and_splits: 半监督深度估计。
relevance: 单目深度方向的Depth Anything V1，以标注和无标注数据学习单目深度。
practice: 以标注和无标注数据学习单目深度。
counterevidence: 使用 DINOv2 作骨干，与纯自监督模型分开。
limitations: 使用 DINOv2 作骨干，与纯自监督模型分开。
key_findings: 将真实标注和大规模无标签影像用于单目深度估计，V2 回看真值系统误差。
takeaway_med_data: none
takeaway_algo: 以标注和无标注数据学习单目深度。
read_depth: full-text
evidence_loc: WR-036 #089，报告第 36 页。网页端正文选读，方法中教师初始化与语义辅助
exception_note: WR-036 #089 · 主会论文，Depth Anything V1。
```

## 090　Endo-FM　完整保留

```paper
title: Foundation Model for Endoscopy Video Analysis via Large-scale Self-supervised Pre-train
venue: MICCAI
year: 2023
url: https://doi.org/10.1007/978-3-031-43996-4_10
venue_type: conference-main
doi: 10.1007/978-3-031-43996-4_10
arxiv: 2306.16741
track: field
paper_category: med-algo
problem_and_setting: 内镜中的基线问题。相关工作与比较对象包括 视频教师学生自监督。
method_summary: 同一视频内构造不同空间和帧率的视图。
data_and_splits: 内镜视频自监督。
relevance: 内镜方向的Endo-FM，同一视频内构造不同空间和帧率的视图。
practice: 同一视频内构造不同空间和帧率的视图。
counterevidence: 属于视频自蒸馏，未确认加载 DINOv2 权重。
limitations: 属于视频自蒸馏，未确认加载 DINOv2 权重。
key_findings: 同一视频内构造不同空间范围和帧率的视图，用于时空表征学习。
takeaway_med_data: 内镜视频自监督。
takeaway_algo: 同一视频内构造不同空间和帧率的视图。
read_depth: abstract-only
evidence_loc: WR-036 #090，报告第 36 页。书目与摘要，DOI 10.1007/978-3-031-43996-4_10
exception_note: WR-036 #090 · 主会论文，Endo-FM。
```

## 091　胎儿超声 DINOv2　完整保留

```paper
title: General Methods Make Great Domain-specific Foundation Models: A Case-study on Fetal Ultrasound
venue: MICCAI
year: 2025
url: https://papers.miccai.org/miccai-2025/0370-Paper4487.html
venue_type: conference-main
doi: 10.1007/978-3-032-04981-0_26
track: field
paper_category: med-algo
problem_and_setting: 超声中的基线问题。相关工作与比较对象包括 领域 DINOv2 与通用、超声预训练模型。
method_summary: 用已有 DINOv2 配方进行领域预训练。
data_and_splits: 胎儿超声分类、分割及少样本任务。
relevance: 超声方向的胎儿超声 DINOv2，用已有 DINOv2 配方进行领域预训练。
practice: 用已有 DINOv2 配方进行领域预训练。
counterevidence: 整套配方的成绩不能分解单个增强或正则贡献。
limitations: 整套配方的成绩不能分解单个增强或正则贡献。
key_findings: 作者评估了领域预训练 DINOv2 在胎儿超声分类、分割和少样本任务中的表现。
takeaway_med_data: 胎儿超声分类、分割及少样本任务。
takeaway_algo: 用已有 DINOv2 配方进行领域预训练。
read_depth: full-text
evidence_loc: WR-036 #091，报告第 37 页。本地核对正文选段，摘要，图 1
exception_note: WR-036 #091 · 主会论文，胎儿超声 DINOv2。
```

## 092　DAX　完整保留

```paper
title: DINO Adapted to X-Ray (DAX): Foundation Models for Intraoperative X-Ray Imaging
venue: MICCAI
year: 2025
url: https://papers.miccai.org/miccai-2025/0241-Paper0521.html
venue_type: conference-main
doi: 10.1007/978-3-032-05127-1_14
track: field
paper_category: med-algo
problem_and_setting: 放射影像中的基线问题。相关工作与比较对象包括 术中 X 线的 DINO。
method_summary: 针对术中成像条件从头训练 DINO。
data_and_splits: 术中 X 线体位与金属植入物等任务。
relevance: 放射影像方向的DAX，针对术中成像条件从头训练 DINO。
practice: 针对术中成像条件从头训练 DINO。
counterevidence: 不能直接外推到胸片或其他采集系统。
limitations: 不能直接外推到胸片或其他采集系统。
key_findings: 针对视野和影像物理条件不同的术中影像，从头训练 DINO，检查体位、金属植入物等多任务迁移。
takeaway_med_data: 术中 X 线体位与金属植入物等任务。
takeaway_algo: 针对术中成像条件从头训练 DINO。
read_depth: full-text
evidence_loc: WR-036 #092，报告第 37 页。本地核对正文选段，图 1，训练配置与下游任务
exception_note: WR-036 #092 · 主会论文，DAX。
```

## 093　SurgeNetDINO　仅保留数据与评测

```paper
title: Towards Effective Surgical Representation Learning with DINO Models
venue: MIDL
year: 2026
url: https://proceedings.mlr.press/v315/jong26a.html
venue_type: conference-main
track: neighbor
paper_category: med-domain
problem_and_setting: 手术视频，基线。DINO v1、v2、v3 手术帧域内预训练
practice: SurgeNetDINO 使用手术图像预训练，比较三代 DINO、不同主干及初始化。
method_summary: SurgeNetDINO 使用手术图像预训练，比较三代 DINO、不同主干及初始化。
data_and_splits: SurgeNetXL 约 470 万帧，分割含 CholecSeg8k 和 RAMIE-seg，另有手术阶段识别。
relevance: 只保留同一领域对三代 DINO 的比较和评测协议。
counterevidence: 单帧表征与时序模型不同，不能把所有差异归入 DINO 版本。
limitations: 单帧表征与时序模型不同，不能把所有差异归入 DINO 版本。
key_findings: 表 1 和表 2 分别列出不同预训练策略的手术场景分割和阶段识别结果。
takeaway_med_data: SurgeNetXL 约 470 万帧，分割含 CholecSeg8k 和 RAMIE-seg，另有手术阶段识别。 表 1 和表 2 分别列出不同预训练策略的手术场景分割和阶段识别结果。
takeaway_algo: SurgeNetDINO 使用手术图像预训练，比较三代 DINO、不同主干及初始化。
read_depth: full-text
evidence_loc: WR-036 #093，报告第 37 页。本地核对正文选段，摘要及表 1–2
exception_note: WR-036 #093 · 只保留同一领域对三代 DINO 的比较和评测协议。
```

## 094　Curia　仅保留方法

```paper
title: Curia: A Multi-Modal Foundation Model for Radiology
venue: arXiv
year: 2025
url: https://arxiv.org/abs/2509.06830
venue_type: preprint
arxiv: 2509.06830
track: field
paper_category: med-algo
problem_and_setting: 放射影像，基线。CT 与 MRI 的 DINOv2
practice: 原始 Curia 使用 DINOv2 在放射影像上预训练，CT 和 MRI 按二维图像计数。
method_summary: 原始 Curia 使用 DINOv2 在放射影像上预训练，CT 和 MRI 按二维图像计数。
data_and_splits: 作者报告约 2 亿张二维影像，覆盖分类、回归、生存及分割。
relevance: 保留 Curia-2 追溯所需的前作配方和版本，仅按预印本收录。
counterevidence: 仅核实 arXiv 版本，同一成像检查可包含多张二维图，不能将图像量换算为病例数。
limitations: 仅核实 arXiv 版本，同一成像检查可包含多张二维图，不能将图像量换算为病例数。
key_findings: 图 1 以二维图像计数并列出预训练构成与多任务评估，后作 Curia-2 的配方对照另见本批 005。
takeaway_med_data: 作者报告约 2 亿张二维影像，覆盖分类、回归、生存及分割。 图 1 以二维图像计数并列出预训练构成与多任务评估，后作 Curia-2 的配方对照另见本批 005。
takeaway_algo: 原始 Curia 使用 DINOv2 在放射影像上预训练，CT 和 MRI 按二维图像计数。
read_depth: full-text
evidence_loc: WR-036 #094，报告第 37 页。本地核对正文选段，预印本图 1 与训练方法
exception_note: WR-036 #094 · 保留 Curia-2 追溯所需的前作配方和版本，仅按预印本收录。
```

## 095　几何子空间干预　完整保留

```paper
title: Understanding Geometric Representations in Self-Supervised Vision Transformers via Subspace Intervention
venue: ECCV
year: 2026
url: https://doi.org/10.1007/978-3-032-37627-5_20
venue_type: conference-main
doi: 10.1007/978-3-032-37627-5_20
arxiv: 2607.01987
track: protocol
paper_category: general-algo
problem_and_setting: 通用视觉中的读出问题。相关工作与比较对象包括 DINOv2 与 MAE。
method_summary: 在线性探针上截断奇异方向，比较不同层。
data_and_splits: 24 层 DINOv2，法线、深度和语义分割。
relevance: 通用视觉方向的几何子空间干预，在线性探针上截断奇异方向，比较不同层。
practice: 在线性探针上截断奇异方向，比较不同层。
counterevidence: 峰值层编号限于特定模型和任务。
limitations: 峰值层编号限于特定模型和任务。
key_findings: 先训练线性探针，再按奇异方向截断并测任务性能。论文所测 24 层 DINOv2 中，法线、深度与语义分割分别在第 18、21、24 层达到峰值。
takeaway_med_data: none
takeaway_algo: 在线性探针上截断奇异方向，比较不同层。
read_depth: full-text
evidence_loc: WR-036 #095，报告第 37 页。本地核对正文选段（预印本，另核正式出版信息），图 5、6，表 1，ECCV 卷 XXIX
exception_note: WR-036 #095 · 主会论文，几何子空间干预。
```

## 096　Selfment　完整保留

```paper
title: Learning Accurate Segmentation Purely from Self-Supervision
venue: ECCV
year: 2026
url: https://doi.org/10.1007/978-3-032-37152-2_26
venue_type: conference-main
doi: 10.1007/978-3-032-37152-2_26
arxiv: 2602.23759
track: general
paper_category: general-algo
problem_and_setting: 图像分割中的边界问题。相关工作与比较对象包括 冻结 DINOv3-7B 的图块亲和图。
method_summary: 迭代图块聚类并以细化伪标签训练分割头。
data_and_splits: 自监督前景分割。
relevance: 图像分割方向的Selfment，迭代图块聚类并以细化伪标签训练分割头。
practice: 迭代图块聚类并以细化伪标签训练分割头。
counterevidence: 前景显著性不等于小目标检出。
limitations: 前景显著性不等于小目标检出。
key_findings: 自监督特征提供粗前景，直接图切割不保证连贯掩膜。迭代优化图块聚类，再用改进的伪掩膜监督分割头。
takeaway_med_data: none
takeaway_algo: 迭代图块聚类并以细化伪标签训练分割头。
read_depth: full-text
evidence_loc: WR-036 #096，报告第 38 页。本地核对正文选段（预印本，另核正式出版信息），方法与实验，ECCV 卷 LXVIII
exception_note: WR-036 #096 · 主会论文，Selfment。
```

## 097　NeuroVFM　仅保留数据与评测

```paper
title: Health system learning enables generalist neuroimaging models
venue: Nature Medicine
year: 2026
url: https://doi.org/10.1038/s41591-026-04497-1
venue_type: journal
doi: 10.1038/s41591-026-04497-1
track: protocol
paper_category: med-domain
problem_and_setting: 放射影像，监督质量。同院内数据的 NeuroMAE、HLIP、PRIMA 与通用 DINOv3
practice: 在一致的检查级读出下比较三维潜在表征预测、体素重建及通用视觉编码器。
method_summary: 在一致的检查级读出下比较三维潜在表征预测、体素重建及通用视觉编码器。
data_and_splits: 156 个诊断任务，NeuroMAE 等为同来源比较，通用模型另列。
relevance: 保留同源预训练对手、冻结探针和对照范围，略去三维临床系统细节。
counterevidence: 输入维度、训练目标和架构可能同时改变，和 DINOv3 的差距还混入预训练来源。
limitations: 输入维度、训练目标和架构可能同时改变，和 DINOv3 的差距还混入预训练来源。
key_findings: 冻结编码器，用一致的检查级探针比较 156 项诊断任务。三维潜在表征预测相对同来源 NeuroMAE 宏 AUROC 高 1.55 点，相对 DINOv3 高 2.24 点。
takeaway_med_data: 156 个诊断任务，NeuroMAE 等为同来源比较，通用模型另列。 冻结编码器，用一致的检查级探针比较 156 项诊断任务。三维潜在表征预测相对同来源 NeuroMAE 宏 AUROC 高 1.55 点，相对 DINOv3 高 2.24 点。
takeaway_algo: 在一致的检查级读出下比较三维潜在表征预测、体素重建及通用视觉编码器。
read_depth: full-text
evidence_loc: WR-036 #097，报告第 38 页。本地核对正文选段，图 2、扩展数据图 3
exception_note: WR-036 #097 · 保留同源预训练对手、冻结探针和对照范围，略去三维临床系统细节。
```

## 099　视野与分辨率　仅保留数据与评测

```paper
title: Resolution and tissue context across eight pathology foundation models: A controlled field-of-view study
venue: Computers in Biology and Medicine
year: 2027
url: https://doi.org/10.1016/j.compbiomed.2026.112109
venue_type: journal
doi: 10.1016/j.compbiomed.2026.112109
track: protocol
paper_category: med-domain
problem_and_setting: 病理，尺度。8 个冻结病理编码器
practice: 在同一组织中心点，比较保持物理视野和扩大视野的图块检索。
method_summary: 在同一组织中心点，比较保持物理视野和扩大视野的图块检索。
data_and_splits: 71 位患者、8 个冻结病理编码器，区分物理覆盖与放大倍率。
relevance: 保留配对控制物理视野与采样密度的证据及版本日期。
counterevidence: 重采样及预训练倍率范围仍可能影响结果。报告按 2026 年收录，正式卷期为 2027 年 1 月。
limitations: 重采样及预训练倍率范围仍可能影响结果。报告按 2026 年收录，正式卷期为 2027 年 1 月。
key_findings: 网页索引摘要记录固定组织中心点后，扩大物理覆盖的检索结果较好，简单融合未稳定超过最佳单尺度。未独立复核数值。
takeaway_med_data: 71 位患者、8 个冻结病理编码器，区分物理覆盖与放大倍率。 网页索引摘要记录固定组织中心点后，扩大物理覆盖的检索结果较好，简单融合未稳定超过最佳单尺度。未独立复核数值。
takeaway_algo: 在同一组织中心点，比较保持物理视野和扩大视野的图块检索。
read_depth: abstract-only
evidence_loc: WR-036 #099，报告第 38 页。仅书目核实及回传摘要，摘要，固定覆盖与扩大覆盖
exception_note: WR-036 #099 · 保留配对控制物理视野与采样密度的证据及版本日期。
```

## 沿用原库状态

- 021　Shifting the retinal foundation models paradigm from slices to volumes for optical coherence tomography（已保留）
- 023　Uni-Hema: Unified Model for Digital Hematopathology（已保留）
- 024　Advancing morphological profiling with self-supervised learning through comparative insights into representation learning of cellular perturbations（已保留）
- 042　SF-DINO: Spatial-Frequency Adapted Foundation Model for Multiple Myeloma Diagnosis（已保留）
- 057　DINOv3（已保留）
- 058　Vision Transformers Need Registers（已保留）
- 060　Denoising Vision Transformers（已保留）
- 071　FastDINOv2: Frequency Based Curriculum Learning Improves Robustness and Training Speed（已保留）
- 080　DINOv2: Learning Robust Visual Features without Supervision（原待选，WR-027）
- 081　Towards a general-purpose foundation model for computational pathology（已保留）
- 084　A foundation model for generalizable disease detection from retinal images（已保留）
- 098　A benchmark study of vision and pathology foundation models for computational pathology（已保留）
- 100　Impact of tissue staining and scanner variation on the performance of pathology foundation models: a study of sarcomas and their mimics（原待选，WR-028）

## 未收录

- 032　Improving Foundation Model for Endoscopy Video Analysis via Representation Learning on Long Sequences。独特部分集中于分钟级内镜视频的时序工作流，和单细胞静态表征关系很弱。同一前后作链已保留两篇 MICCAI。
