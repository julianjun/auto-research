# 临床、数据与评测发现（文献报告）

> 以下数值和结论都是作者报告的，未经本课题复现，只作参考。我们自己跑出来、配置可查的结果才算证据；能用小实验核实的说法，优先设计成实验去测。

## Can You Trust Frozen Hematology Foundation Models under Acquisition Shift?

同一套白细胞分类器换个实验室后，原来最准的模型还会最可靠吗？

相同五类白细胞在三个目标上的宏 F1 和淋巴细胞召回出现明显差异。

表1，源Acevedo，224像素，5次划分，线性探针macro-F1按域内/Matek/MLL23/Raabin顺序，DinoBloom-L=0.997/0.648/0.552/0.385，DinoBloom-B=0.997/0.635/0.553/0.448，DinoBloom-S=0.995/0.613/0.671/0.341，DINOv2-B=0.991/0.595/0.650/0.444，RedDino=0.994/0.544/0.704/0.450。附录A.13表，15编码器未校准ECE域内=0.004、三目标均值=0.348。

Acevedo（BloodMNIST@224）、Matek-LMU、MLL23、Raabin-WBC，共同五类

【原文】图像级划分。以Acevedo为源时，三目标均可能进入DinoBloom预训练，采集因素与预训练暴露未解耦。附录A.14显示模型排名还受输入分辨率影响。【核查】论文列出项目页，未核实公开代码仓库。

https://papers.miccai.org/miccai-2026-sat/HemaRAI_001.html

## A Novel Harmonization-Aware Framework for Cross-Center Blast Detection in Peripheral Blood Leukocyte Classification

为什么汇集更多医院的数据后，整体分类看起来不错，某个中心的原始细胞却几乎全部漏掉？

同患者多视图中，患者排序与原始细胞比例误差可以同时指向不同的结论。

表2，KU→Bodzas/DeepAPL，各自共有类别macro-F1中位数，DinoBloom-B源端微调=0.83/0.44，线性探针=0.78/0.47，DINOv2-B线性探针=0.36/0.30。表3，七源微调DinoBloom-B留一中心，八类macro-F1/原始细胞召回，KU=0.687/0.123，DeepAPL=0.684/0.948，Bodzas=0.927/0.922。 §4.9 正文转述补表 S13，八源冻结特征在 LeukemiaAttri 标注视图六类宏 F1=0.297，原始细胞召回=0.280，患者急慢性分组 AUROC=0.97，比例平均低估 37 个百分点，统一分母低估 40 个百分点。

KU-Optofil、MLL23、Bodzas、DeepAPL、Park、Acevedo、Raabin-WBC、AML-Cytomorphology_LMU，另测LeukemiaData、LeukemiaAttri

【原文】KU是发现问题的中心，六种子配对检验属探索性。LeukemiaAttri四种采集来自同一实验室的相同视野的重拍，覆盖并非完全一致。MLL23可能参与预训练，部分来源无患者标识。代码和划分清单需向作者索取，患者分析基于已挑选的细胞。

https://www.mdpi.com/2075-4418/16/24/4187

## CytoDINO: Risk-Aware and Biologically-Informed Adaptation of DINOv3 for Bone Marrow Cytomorphology

只用一张消费级显卡训练骨髓细胞分类器，能否减少漏认罕见异常细胞，并直接迁移到外周血？

骨髓标签合并为五类后直接外测 Raabin-WBC。

表2，BMC域内weighted F1=88.2%，macro F1=76.5%，balanced accuracy=75.7%。表5，BMC置信阈值95%时覆盖率=66.7%，已覆盖样本准确率=99.5%。§4.6正文（未列表），BMC→Raabin-WBC test set A五类准确率=86.3%。

Bone Marrow Cytomorphology（BMC，MLL骨髓，21类）、Raabin-WBC test set A（外周血，5类）

【原文】极稀有类样本很少，缺骨髓多中心验证。【核查】源集分层80/20未说明按患者隔离。表2对照为线性探针，本法微调，不能归因于骨干。未列完整21→5映射和外测混淆矩阵，图2与§3.2.3对归一化统计范围表述不一。

https://arxiv.org/abs/2512.17930

## Benchmarking White Blood Cell Classification Under Domain Shift

解释为何在原显微镜上几乎全对的分类器，换一批图像就接近随机。

Raabin 到 LISC 的准确率随网络和归一化方案显著变化。

表2 RaabinWBC-A→LISC，ResNet50 准确率（%）98.53±0.18→23.11±3.04，VGG16 98.75±0.06→74.44±2.72。补表4 ResNet50-GN 98.24±0.14→73.07±2.07。

RaabinWBC Train、Test-A、Test-B，LISC。

作者指出 Test-B 只含两类。归一化消融还伴随预训练权重差异，对同一 LISC 反复探索，不能套用到 ViT 上。

https://doi.org/10.1109/ICASSP49357.2023.10097167

## WBCBench 2026: A Challenge for Robust White Blood Cell Classification Under Class Imbalance

同时考验稀有细胞识别和人为降低图像质量后的表现。

单中心十三类挑战记录不同亚型在受扰图像中的表现，稀有类需单列。

表3 比赛 13 类宏 F1，FDVTS_WBC=0.777，ResNet-50=0.635，Swin-Tiny=0.643。表4 前十团队均值，SNE=0.984、BNE=0.423、PC=0.150。

WBCBench 2026，比赛 phase2_test 与赛后发布版应分开。

论文的病人划分说法被官方 v1.0 数据卡更正为血片划分，至少 24 人跨集合。赛后还修订测试标签。冠军使用测试图伪标签，不能当严格直测。

https://doi.org/10.1109/ISBI61048.2026.11515899

## Evaluating Cross-Domain Transfer and Adaptation-Free External Generalization of Retinal- and ImageNet-Pretrained Models for White Blood Cell Classification

用同一组已锁定的模型，检查换两个外部数据集时是否同样掉分。

同一五类标签交集下，WBCBench 到 PBC 与到 Raabin 的损失不同。

表7、§3.2 图2（正文同时指向表S1）同口径五类宏 F1，WBCBench/PBC/Raabin，ConvNeXt-Tiny=0.97526/0.9650/0.7076，RETFound=0.96825/0.8734/0.4408。表6 RETFound 在 Raabin 的嗜酸粒/单核召回=0.0428/0.0482。

公开版 WBCBench→PBC 五类、Raabin-WBC Train+TestA，TestB 另测。

源内只保证按血片隔离，外部缺可靠病例聚类。模型架构与预训练来源同时变，无法单独归因。混用原图和退化副本，区别于比赛。

https://doi.org/10.3390/app162311876

## Task-guided Hierarchical Multi-stain CycleGAN with Contrastive Learning for Robust White Blood Cell Classification

先把染色外观变成训练集的样子，能在没见过的血涂片上提高多少分类性能？

Raabin 参与染色模型训练，Munich 单列为外部来源。

表2，F1（%），No FT 无归一化→THMS-CL，Munich 70.31→71.56，Raabin 2.32→85.40。THMS-CL 在 Munich 用 1%/3% 微调为 85.58/92.19，在 Raabin 为 94.38/95.68，原表末列宏平均=87.47。

Barcelona、Raabin、Munich。分类合并 Munich 的杆状与分叶中性粒细胞。

【原文】只在一个方向组合上研究，缺少多次运行及细结构保存验证。【核查】Raabin 参与了归一化器训练，表1 的 Raabin 有核红细胞计数为零，尽管正文写六个共同类别。表2 末列混合两域和三种监督量。

https://papers.miccai.org/miccai-2026-sat/HemaRAI_002.html

## Retrieval-Augmented Vision Foundation Models for Robust Leukemia Cell Classification across Multiple Microscopy Datasets

随机拆分下近乎完美的白血病细胞分型，能否在来自新来源的细胞上识别少数类？

病种与来源绑定时，留域集可同时出现高总体准确率和少数类零召回。

表4，ALL-IDB2二分类，DinoBloom-B线性/线性加检索macro-F1=0.8923/0.9423。表9，ALL/AML分型，DinoBloom-B线性随机划分/留出ALL-IDB2与AML-Cytomorphology，ALL召回=0.9988/0.0000，准确率=0.9999/0.9620。表8，留域macro-F1=0.4903。

C-NMC 2019、AML-Cytomorphology、Acevedo、AML-Cytomorphology MLL Helmholtz、ALL-IDB2

【原文】分型训练中每个亚型仅来自单一来源，部分细胞继承患者标签，AML外测来源可能参与DinoBloom预训练。【核查】§5将Acevedo列入预训练，与DinoBloom原文相抵触。背景捷径尚缺独立干预，随机与留域测试样本构成同时变化。

https://doi.org/10.1117/12.3112843

## WBCAtt: A White Blood Cell Dataset Annotated with Detailed Morphological Attributes

让模型能回答核形、染色质和胞质等具体形态问题。

WBCAtt 在 PBC 原始图像上补充 11 类形态属性，存在明确派生关系。

表1 ResNet50 属性平均宏 F1（%）=91.20±0.06，核形=76.13±0.59，核质比=96.35±0.06。

PBC 的 10,298 张典型细胞，另有 APL、ALL-IDB 应用。

作者承认仅来自一个来源和典型细胞，颜色定义依赖染色。§3 初次标注时可见类别。§4 的划分数字相加与总数有出入，按文件名核对。

https://proceedings.neurips.cc/paper_files/paper/2023/hash/9f34484e5b8d87f09cc58c292a1c9f5d-Abstract-Datasets_and_Benchmarks.html

## A Large-scale Multi Domain Leukemia Dataset for the White Blood Cells Detection with Morphological Attributes for Explainability

比较同一血片换显微镜、相机或倍率后，检测和形态判断是否仍然可靠。

LeukemiaAttri 在多种采集条件下重复拍摄同一视野，并在视图间转移标注。

表2 H 100× C2 域内 YOLOv5x mAP50–95=26.3、mAP50=44.2。表3 H→L 100× C2 源模型=11.0/25.5，ConfMix=12.6/33.5。表4 H 100× C2 AttriDet 核形/胞质空泡 F1=95.9/29.1，检测 mAP50–95=28.2。

LeukemiaAttri，2 台显微镜×2 相机配置×3 倍率。

多视图同源且转标，跨设备未必跨人。正文七属性，表4和仓库 YOLO 标签示例为六项，N 的名称也须核对。表2 的检测器 DINO 与 DINOv2 不同。

https://papers.miccai.org/miccai-2024/020-Paper4180.html

## HemBLIP: A Vision-Language Model for Interpretable Leukemia Cell Morphology Analysis

换到另一批显微图后，模型描述的细胞核形状和胞质特征还对吗？

外部采集下核形描述的准确率下降，解析误差也会影响指标。

表2，内测/外测，HemBLIP Full描述中核形准确率=77.38%/7.91%，染色质纹理=52.72%/32.41%，MedGEMMA Base核形=56.62%/65.68%。表3，HemBLIP Full冻结表示的细胞类别weighted F1=0.644/0.363，单细胞白血病亚型weighted F1=0.834/0.474。

WBCAtt、LeukemiaAttri，另测Blood Cell Atlas、Kaggle公开集合和LeukemiaAttri低成本显微镜子集

【原文】507张外测图来自多个来源，含LeukemiaAttri低成本设备子集。【核查】未说明与训练集同患者、同视野排重情况，异源与同源重拍混合。表2仅列常被提及的属性，核形结果兼受生成和解析影响，不能直接归因于视觉表征。

https://arxiv.org/abs/2601.03915

## WBC-CLIP: A multimodal vision-language framework for morphology aware white blood cell analysis

用一个来源的白细胞形态标注训练后，能否靠文字提示识别另一来源的细胞属性？

源端 WBCAtt 与目标 LeukemiaAttri 的可比属性和采集子集有限。

表2，WBCAtt按文中定义的平均宏F1（%），ViT tiny=65.19，ResNet50=69.92。表3，LeukemiaAttri五项平均宏F1（%），ViT tiny=52.72，ViT small=51.94，ViT base=38.18，ResNet50=35.08，BioMedCLIP=24.95，MedGemma=8.56。ViT tiny细胞大小/核形/染色质密度/胞质空泡/胞质嗜碱性分别为59.24/46.27/73.61/44.16/40.36。

WBCAtt（源，10298张单细胞图像）、LeukemiaAttri（目标，仅高价高倍显微镜子集）

【原文】仅外测高价高倍设备子集，生成文本含遗漏。【核查】表2含细胞类别及11项属性，表3仅5个二选一任务，核形从6选变为2选，均值不可直接相减。式12用宏精确率与宏召回率的调和均值定义宏F1，须与逐类F1均值区分。未核实权重。

https://doi.org/10.1016/j.imavis.2026.106019

## A Curated and Re-annotated Peripheral Blood Cell Dataset Integrating Four Public Resources

公开血涂片里的漏标、模糊和框标注差异，怎样处理才能比较检测算法？

TXL-PBC 由 BCCD、BCDD、PBC 和 Raabin-WBC 派生，外测时须识别同源图像。

表 3，TXL-PBC 混合划分，YOLOv8s 总体 mAP50=0.978、mAP50-95=0.864，白细胞/红细胞/血小板 mAP50-95=0.899/0.918/0.774，YOLOv11s 总体 mAP50=0.984、mAP50-95=0.858

TXL-PBC 源自 BCCD 160 张、BCDD 100 张、PBC 500 张、Raabin-WBC 500 张，合计 1,260 张、18,143 个框

【核查】表 1 排除 172 张红细胞严重重叠的 BCCD 图。混合划分没有证实未见来源的泛化，不能将整体用作四个母库的独立外测集。正文称 YOLOv8s 的 mAP50 最高，与表 3 数值不符。

https://doi.org/10.1038/s41597-025-05980-z

## Deep learning for diagnosis of acute promyelocytic leukemia via recognition of genomically imprinted morphologic features

让模型利用整名患者的细胞来区分急性早幼粒细胞白血病与其他急性髓系白血病。

DeepAPL 的发现与验证队列按时间划分，病人级聚合与细胞比例对照分别报告。

图2b viii、x 全细胞 MIL 病人级 ROC AUC，发现=0.912，验证=0.861。图2b x 验证早幼粒比例对照=0.611。

Johns Hopkins DeepAPL，34 名 APL、72 名其他 AML，发现/验证 82/24。

作者指出 2018 年前入组者全为 APL，存在染色年代混杂。原文验证是同院跨时间，24 名验证患者的精度有限。

https://doi.org/10.1038/s41698-021-00179-y

## Computational analysis of peripheral blood smears detects disease-associated cytomorphologies

白细胞核形和红细胞形态在一位患者体内的变化幅度，能否帮助识别疾病和遗传亚型？

Haemorasis 汇总同一患者的核形态与细胞形态分布，研究疾病和遗传亚型的相关性。

【原文 Table 3】质控后 MLL=352、CUH1=54、CUH2=63 张。【原文 Fig. 3a 相关正文，指向补图 S7a】MLL 形态矩结合血常规预测 MDS 遗传亚型的五折 AUC=89.7%。【Fig. 7c–d】外测值只见图，不估读点值。

MLL、CUH1、CUH2。MLL 全片见 BioImage Archive S-BIAD440，形态分析输入见 Figshare 10.6084/m9.figshare.19372292。

【原文】低对比和高颗粒度时核分割受限。疾病模型由 MLL 训练并在 CUH2 外测，但白细胞检测器曾在 CUH1 训练。【核查】未确认 CUH2 原始全片完整公开，不能把全流程称为从未接触剑桥中心。

https://doi.org/10.1038/s41467-023-39676-y

## AI-based hematological malignancy prediction from peripheral blood smears in a large diagnostic laboratory cohort

能否把每个病人的几百张外周血细胞图汇总，用于多种血液疾病的初步区分？

cAItomorph 提供患者级评测资料和外部队列比较，原始训练队列的可获得性有限。

【原文 Fig. 1c、1h 及 Results】内部八类 Accuracy=0.72，恶性二分类 AUC=0.97。【Fig. 2d、补图 3a 对应正文】AML-Hehr 急性白血病敏感度=0.94，恶性二分类 AUROC=0.99。【Fig. 2e 对应正文】APL-AML 急性白血病敏感度=0.76，恶性检出敏感度=1.0。

MLL 2021–2022，内部测试 cAItomorph 10.82296/hmgu-nefeli.9bv4e-3ag16，外部 AML-Hehr、APL-AML。

【原文】单中心回顾性开发，公开的是 409 人内部测试集，原 1,634 人训练集未随文发布。【核查】AML-Hehr 同属 MLL，且 DinoBloom 预训练涉及 AML-Hehr。APL-AML 只含 AML，无法估计恶性筛查特异度。不能据此推断八类跨中心性能。

https://doi.org/10.1038/s41375-026-02934-1

## Pathology Foundation Models are Scanner Sensitive: Benchmark and Mitigation with Contrastive ScanGen Loss

测同一块组织换扫描仪后，整张切片的预测能变化多少。

同一肺组织标本的重复扫描支持区分设备内与设备间变化。

表2 H-Optimus-0 特征，DS-MIL 的 EGFR AUC 0.834→0.828，扫描仪变异系数 0.265→0.214。表1 Phikon 的 AUC 0.738→0.768。

CPTAC、TCGA 非小细胞肺癌，多扫描仪 323 份标本。

多扫描仪集合参加了辅助训练和验证。表2 部分聚合器一致性提高而 AUC 下降，接近零的预测也会令变异系数不稳。

https://doi.org/10.1007/978-3-032-07845-2_5

## Synergizing Deep Learning and Biological Heuristics for Extreme Long-Tail White Blood Cell Classification

WBCBench 标签训练，图像嵌入另训有监督投影头，私榜测试。

原赛同院 13 类，Swin 五折按标签分层，代码未见按患者分折。

表2 宏 F1 0.66585→0.71528→0.77139，内部五折 0.7355±0.0237 不含语义分支。

原赛同院 13 类，Swin 五折按标签分层，代码未见按患者分折。

种子配置 1，阈值和参数文件如何选定未尽知。未做独立跨库。

https://arxiv.org/pdf/2603.16249

## DeepHeme, a high-performance, generalizable deep ensemble for bone marrow morphometry and hematologic diagnosis

UCSF 正常骨髓 23 类专家裁图训练、验证和早停，MSK 标签只用作评价。

UCSF 40 人开发、10 人留出。MSK 正常 10 人 2,694 图，混合 655 人 11,076 图含前者，另加 645 片。

正式版图2B–C 平均 F1 从 UCSF 0.92 到 MSK 正常 0.89、混合 0.84。UCSF 独立训练单模型 0.89。

UCSF 40 人开发、10 人留出。MSK 正常 10 人 2,694 图，混合 655 人 11,076 图含前者，另加 645 片。

快照和折数均非随机种子数，无同协议 FM 比较。预印本结果未套用到正式版。

https://www.science.org/doi/10.1126/scitranslmed.adq2162

## A high-resolution large-scale dataset of pathological and normal white blood cells

九类手工中心裁图，不输出位置。包含髓母、淋巴母、杆状与分叶核中性粒细胞、有核红细胞等。

78 人、81 张血片、12,986 个视野、16,027 张裁图。图级随机训练测试 40/60，患者独立性未知。

Technical Validation 报本库准确率 94.49%，人工审查 530 个错分样本。

78 人、81 张血片、12,986 个视野、16,027 张裁图。图级随机训练测试 40/60，患者独立性未知。

无跨库实验。增强副本与患者的跨划分关系未核清。

https://www.nature.com/articles/s41597-023-02378-7

## A large dataset of white blood cells containing cell locations and types, along with segmented nuclei and cytoplasm

大视野框、双人分类标注与精选轮廓。训练集拟合后分别测 Test-A/B。

73 张片，1145 个分割样本中 218 个嗜碱粒仅标整细胞。大图、框、单细胞、分割子集多种单位，处理了重复但仍可能残留。

表8–9 VGG16 准确率 98.09% 与 66%，传统法 94.65% 与 90%，不能算同标签落差。

73 张片，1145 个分割样本中 218 个嗜碱粒仅标整细胞。大图、框、单细胞、分割子集多种单位，处理了重复但仍可能残留。

Test-B 小类缺失且失衡。目标不是另一个独立数据库。

https://www.nature.com/articles/s41598-021-04426-x.pdf

## Test-Time Augmentation for Cross-Domain Leukocyte Classification via OOD Filtering and Self-Ensembling

按图分层 60/20/20，源训练五类，目标测试。

Raabin 1145 子集、PBC、AML、LDWBC，未验证患者分组。

表1 PBC→Raabin ViT 67.6，表3 反向 VGG19 58.0，均为增强后加权 F1 百分数。

Raabin 1145 子集、PBC、AML、LDWBC，未验证患者分组。

近邻数初试数据及早停来源不够明确，不认证严格盲测。

https://pmc.ncbi.nlm.nih.gov/articles/PMC12470409/pdf/

## Improving the generalizability of white blood cell classification with few-shot domain adaptation

双源 Barcelona、Munich 2019，另八库使用 0–100 标注及三折调参。

六输出，目标部分只有子集，LISC 和 Tianjin 用标注裁图。

原表5 准确率无微调 0.59，头 0.71，不转色微调 0.84，完整 0.89。

六输出，目标部分只有子集，LISC 和 Tianjin 用标注裁图。

域外初选数据不明，BCCD 总数与筛选后不一致。不能混入源端锁模榜。

https://pmc.ncbi.nlm.nih.gov/articles/PMC11648780/pdf/

## A large expert-annotated single-cell peripheral blood dataset for hematological disease diagnostics

专家标注单细胞数据说明，无跨库任务训练要求。

41906 采集，去重后 41621，18 类，Metafer，单中心。

背景将文献16 DinoBloom 列为此前使用者，故不能按发表先后推未见。

41906 采集，去重后 41621，18 类，Metafer，单中心。

没有逐图预训练索引。

https://www.nature.com/articles/s41597-025-06223-x

## Exhaustive white blood cell extraction and profiling across whole-slide images of blood and bone marrow smears

统一单类中心检测，单源训练和阈值校正，同折权重直接用于另外两域。另以 DinoBloom-S 建源类原型或增加目标标注。

B-ALL 10 人共 40 个骨髓及外周区域，Höfener 骨髓 226 区域，de Almeida 外周 AC1 158 图块。检测按患者或采集组五折。分类另用 Matek BMC 和 Höfener，BMC 部分进入 DinoBloom 预训练。

表 1 的跨域平均区域宏 F1 为 NCA 0.79、Faster 0.65、Blob 0.51。B-ALL→AC1 为 0.90、0.63、0.27。图 3B 两个分类目标宏 F1 为 0.48/0.37，每簇 20 枚目标标注后均 0.67。

B-ALL 10 人共 40 个骨髓及外周区域，Höfener 骨髓 226 区域，de Almeida 外周 AC1 158 图块。检测按患者或采集组五折。分类另用 Matek BMC 和 Höfener，BMC 部分进入 DinoBloom 预训练。

预印本，只在标注区域验证。未提供纯外周到纯外周跨库方向。B-ALL 受限，声明正式发表后才发布系统权重。

https://www.medrxiv.org/content/10.64898/2026.10.23.26366335v1.full.pdf

## Multicentric data challenge for artificial intelligence-based classification of leukocytes: results from the CytologIA consortium

正常和异常细胞共 23 类，定位加分型。赛后用 AML-Matek 12 类外测，完整冻结规则未知。

论文报 20 中心、46,479 训练图和 22,689 测试图。数据门户写 19 中心，冠军仓称推理 20,751 图。患者和中心隔离未明。

冠军私榜 0.9371。赛后 12 类平均 F1 为 0.632，作者校正为 0.96，但权重与计算方法未披露。无同条件 FM 消融。

论文报 20 中心、46,479 训练图和 22,689 测试图。数据门户写 19 中心，冠军仓称推理 20,751 图。患者和中心隔离未明。

公开报告能核方案及权重入口，服务端评分脚本与外测版本未核。前三队不足以推断全部队伍。

https://pmc.ncbi.nlm.nih.gov/articles/PMC13433935/

## TransNet–SAM2: A Transformer–Foundation Model Framework for Prompt-Free Segmentation of White Blood Cells in Microscopic Blood Smear Images

§3.11称Dicle独训到Raabin直测，ALL-IDB另测原始细胞

Dicle 4张全片重叠裁14,720块，作者称按患者分，Raabin 11,200块，ALL-IDB 100图

表5、8、9，主方法Dice为0.95、0.91、0.89，StarDist为0.91、0.87、0.84

Dicle 4张全片重叠裁14,720块，作者称按患者分，Raabin 11,200块，ALL-IDB 100图

设备与Raabin原论文不符，§3.8对照用真值框，外测提示及目标选模未完全核实

https://www.mdpi.com/2075-4418/16/11/1737

## Detection-Guided ROI-Constrained Diffusion for Weakly Supervised White Blood Cell Segmentation: A Retrospective Internal and External Dataset Evaluation

Dicle开发并锁定检测、分割、阈值及增强，Raabin只测试

Dicle与TransNet–SAM2同源，记录级10,305/2,208/2,208，重复组不跨分区，Raabin 11,200条

表5及§3.7内外端到端Dice 0.6705和0.0411，外部有效ROI 2071条，条件Dice 0.3760

Dicle与TransNet–SAM2同源，记录级10,305/2,208/2,208，重复组不跨分区，Raabin 11,200条

目标亚类、掩膜出处、条件与全体具体聚合分母未对齐，未评阴性场景

https://pmc.ncbi.nlm.nih.gov/articles/PMC13566365/

## RedTell: an AI tool for interpretable analysis of red blood cell morphology

健康未染色明场训练，对外部染色涂片不重训

187图8222细胞，随机150/37三次，外测模型以全部187图训练

图2用50张训练，平均AP50为0.98、AP75为0.95，图4三外库无全面真值

187图8222细胞，随机150/37三次，外测模型以全部187图训练

外部结果定性，原始三次划分和全程上游接触未知

https://pmc.ncbi.nlm.nih.gov/articles/PMC10250619/

## SegPC-2021: A challenge & dataset on segmentation of Multiple Myeloma plasma cells from microscopic images

ISBI 2021多发性骨髓瘤骨髓涂片浆细胞核、胞质分标

两套设备775图，终测277图，同库

验证41队提交，终测16队提交，最高mIoU 0.9389

两套设备775图，终测277图，同库

未读到主办论文完整方法，以参赛论文和独立评测审计补核

https://doi.org/10.1016/j.media.2022.102677

## Stain-Standardized Deep Learning Framework for Robust Leukocyte Segmentation Across Heterogeneous Cytological Datasets

作者称LMU开发后对五库固定推理，通道设计另查看LISC

LMU 75/15/10，CellaVision引Acevedo 17,092图，另有JTSC、LISC、ALL-IDB2、BASE CYTO

表8 Dice百分数LMU 97.53、JTSC 97.90、BASE CYTO 96.09、Acevedo 97.47、ALL-IDB2 98.73、LISC 97.48

LMU 75/15/10，CellaVision引Acevedo 17,092图，另有JTSC、LISC、ALL-IDB2、BASE CYTO

掩膜来源及汇总不清，ALL-IDB2 Jaccard正文与表不一致，BASE CYTO非公开

https://www.mdpi.com/2078-2489/17/3/262

## Advancing instance segmentation and WBC classification in peripheral blood smear through domain adaptation: A study on PBC and the novel RV-PBS datasets

Xception在八个共有类对比单库、混合监督、无监督域适应

PBC的HSV和分水岭裁图，RV-PBS本库分割提取CRV-PBS，分类约80/20，视野分割80/10/10

表5 C-PBC到CRV-PBS分类F1为7.45%，反向28.29%，表6适应后77.11%和93.37%

PBC的HSV和分水岭裁图，RV-PBS本库分割提取CRV-PBS，分类约80/20，视野分割80/10/10

F1聚合未知，表6逆向行标重复据正文释读，未给对应跨库掩膜AP

https://jimut123.github.io/publications/RV_PBS/rv_pbs_paper.pdf

## CoNIC Challenge: Pushing the frontiers of nuclear detection, segmentation, classification and counting

H&E 结肠组织核分型实例分割及组成计数。

五中心训练，单外中心预提交，终测 13 中心，切块取中央计数。

IoU 严格大于 0.5，未配真值和预测均计。

五中心训练，单外中心预提交，终测 13 中心，切块取中央计数。

不代表血片整细胞或仅真值匹配的 IoU。

https://doi.org/10.1016/j.media.2023.103047

## Domain generalization across tumor types, laboratories, and species — Insights from the 2022 edition of the Mitosis Domain Generalization Challenge

H&E 有丝分裂象检测，Track 1 限赛方训练数据，Track 2 另准公开数据。预赛与决赛域分开，容器一次盲测

训练六域405例含一个无标签域，另有四域20例预赛，十域100例决赛。部分同机构或瘤种

表2 TIA .764、TCS .757、多源域对抗 .714、旧单域 .513，协议和种子不同于独立跨库训练试验

训练六域405例含一个无标签域，另有四域20例预赛，十域100例决赛。部分同机构或瘤种

训练策略同时变化，比赛留域，不能单独分离染色、数据量和预训练影响

https://doi.org/10.1016/j.media.2024.103155

## A Multi-Organ Nucleus Segmentation Challenge

同挑战训练30图，盲测14图，按图均值AJI

H&E组织，七器官训练与七器官测试中两种新器官。每患者切片取一个千像素方块

表III首位0.691，21队用U-Net变体，17队用分水岭

H&E组织，七器官训练与七器官测试中两种新器官。每患者切片取一个千像素方块

方案表不系统报告初始化，不能仅凭年代判定FM阴性。跨器官不能换成跨库

https://pmc.ncbi.nlm.nih.gov/articles/PMC10439521/

## OCELOT 2023: Cell detection from cell–tissue interaction challenge

细胞点标签联合组织区域，验证榜可用，禁止额外训练集，公开预训练可披露后使用。

TCGA 六器官按 WSI 随机分组，患者级重叠 unknown，非跨库。

表 4 按 3 μm 半径两类平均 F1，Li 72.44 [69.04,75.23]，Millward 72.21 [69.13,74.84]。

TCGA 六器官按 WSI 随机分组，患者级重叠 unknown，非跨库。

前五不代表全部参赛者，也没有测这些队的独立外库性能。

https://arxiv.org/abs/2509.09153

## Impact of tissue staining and scanner variation on the performance of pathology foundation models: a study of sarcomas and their mimics

14 类软组织肿瘤与类似病变；来源 C1 训练，比较仅 C1 和再加入 C4 有标签样本。

C1 分 835/279/280 片，C4 据表 1 分 121/813 片。C3 重扫对象部分取自 C1/C2。

图 1、3，六种病理 FM 均优于 ResNet50，但在多机构染色测试上都下降，加 121 张 C4 标注后图块 FM 回升。

C1 分 835/279/280 片，C4 据表 1 分 121/813 片。C3 重扫对象部分取自 C1/C2。

C4 正文有训练/测试措辞冲突，患者独立性及上游接触未知。不能将 1,243 张 C2 图当作同数独立病例。

https://pmc.ncbi.nlm.nih.gov/articles/PMC12932120/

## SugarCrepe: Fixing Hackable Benchmarks for Vision-Language Compositionality

只看文本可能猜对错句，夸大组合训练收益

COCO 上训练或微调。比较 ARO+CREPE 与重新生成筛选的题集

表5 B/32 微调无/有替换难例，旧题77.06/94.51，新题84.76/88.27%，未见配对 CI

COCO 上训练或微调。比较 ARO+CREPE 与重新生成筛选的题集

改变题目非同一对象干预。专轨

https://proceedings.neurips.cc/paper_files/paper/2023/hash/63461de0b4cb760fc498e85b18a7fe81-Abstract-Datasets_and_Benchmarks.html

## Domain Generalization of Histopathology Foundation Models in Multicenter, Multi-Scanner Cohorts: A Comparative Benchmark

同倍率下换设备后不同任务的损失

SemiCOL 切片与 BEETLE 块，按切片五折及留来源，复扫标本分组排除

表 6 BEETLE 的 UNI2-h 混合与留扫描仪宏 F1 为 .859±.039 和 .714±.119，均值及折间标准差

SemiCOL 切片与 BEETLE 块，按切片五折及留来源，复扫标本分组排除

来源和病例组成耦合，混合五折与留设备折数不同

https://doi.org/10.3390/jimaging12080381

## A clinical benchmark of public self-supervised pathology foundation models

病理，评价。UNI、Prov-GigaPath、Virchow 系等

三个医疗中心，22 个切片级终点，区分诊断与标志物。 疾病检测中多种病理模型接近，生物标志物任务上的差异更大。

疾病检测中多种病理模型接近，生物标志物任务上的差异更大。

三个医疗中心，22 个切片级终点，区分诊断与标志物。

模型与数据并非独立控制，部分 MSKCC 评估样本与预训练的重叠无法排除。

https://doi.org/10.1038/s41467-025-58796-1

## Towards Effective Surgical Representation Learning with DINO Models

手术视频，基线。DINO v1、v2、v3 手术帧域内预训练

SurgeNetXL 约 470 万帧，分割含 CholecSeg8k 和 RAMIE-seg，另有手术阶段识别。 表 1 和表 2 分别列出不同预训练策略的手术场景分割和阶段识别结果。

表 1 和表 2 分别列出不同预训练策略的手术场景分割和阶段识别结果。

SurgeNetXL 约 470 万帧，分割含 CholecSeg8k 和 RAMIE-seg，另有手术阶段识别。

单帧表征与时序模型不同，不能把所有差异归入 DINO 版本。

https://proceedings.mlr.press/v315/jong26a.html

## Health system learning enables generalist neuroimaging models

放射影像，监督质量。同院内数据的 NeuroMAE、HLIP、PRIMA 与通用 DINOv3

156 个诊断任务，NeuroMAE 等为同来源比较，通用模型另列。 冻结编码器，用一致的检查级探针比较 156 项诊断任务。三维潜在表征预测相对同来源 NeuroMAE 宏 AUROC 高 1.55 点，相对 DINOv3 高 2.24 点。

冻结编码器，用一致的检查级探针比较 156 项诊断任务。三维潜在表征预测相对同来源 NeuroMAE 宏 AUROC 高 1.55 点，相对 DINOv3 高 2.24 点。

156 个诊断任务，NeuroMAE 等为同来源比较，通用模型另列。

输入维度、训练目标和架构可能同时改变，和 DINOv3 的差距还混入预训练来源。

https://doi.org/10.1038/s41591-026-04497-1

## Resolution and tissue context across eight pathology foundation models: A controlled field-of-view study

病理，尺度。8 个冻结病理编码器

同一中心、相同名义倍率，固定组织范围的重采样图与扩大视野的原生 224 × 224 图块配对比较。

与同中心固定物理视野相比，扩大视野后 16 组低倍检索比较的 mAP 均提高。简单多尺度融合未稳定超过最佳单尺度。

TCGA 71 位独立患者，每位选一张切片。8 个冻结编码器，40×、10×、2.5×，分类采用 20 次重复分层五折。

保留物理视野要重采样，部分编码器的预训练不含 2.5×。不能把全部变化归给组织上下文。

https://doi.org/10.1016/j.compbiomed.2026.112109

## A Large-Scale Peripheral Blood Cell Dataset for Automated Hematological Analysis

https://doi.org/10.1038/s41597-026-06761-y

## Virchow2: Scaling Self-Supervised Mixed Magnification Models in Pathology

https://arxiv.org/pdf/2408.00738

## One Tile, Multiple Instances: Rethinking MIL for Sparse Diagnostic Evidence

https://arxiv.org/abs/2610.04853

## Toward Generalizable Whole Brain Representations with High-Resolution Light-Sheet Data

【导读摘录】全脑光片数据量极大，模型在一个脑区或一种标记上表现好，未必能迁移。

【导读摘录】提供覆盖六类神经和免疫细胞标记的小鼠全脑影像、细胞标注和基准，检验定位与分类的泛化。

https://openaccess.thecvf.com/content/CVPR2026/html/Kim_Toward_Generalizable_Whole_Brain_Representations_with_High-Resolution_Light-Sheet_Data_CVPR_2026_paper.html

## PHOEBI: An Open-World Benchmark for Multi-Label Bacterial Identification in Phase-Contrast Microscopy

【导读摘录】多种细菌共存的视野很难用单标签描述，训练也不可能覆盖全部组合。

【导读摘录】将问题设为图像级多标签识别，留出未见组合测试开放环境泛化。并非逐细胞框检测。

https://neurips.cc/virtual/2026/poster/139754

## The DynaCell Evaluation Suite for Dynamic 3D Virtual Staining of Live Cells

【导读摘录】每帧结构都像真图，连成时间序列却可能出现闪烁或错误运动。

【导读摘录】配对无标记与荧光三维时间序列，用分层评测检验重建、空间结构和时序一致性。

https://neurips.cc/virtual/2026/poster/139363

## BrainEM: A Large-Scale and Diverse Benchmark for EM Neuron Segmentation in Connectomics

【导读摘录】同一采集来源内的高分可能掩盖跨实验、跨成像来源的分割退化。

【导读摘录】汇集多来源电镜数据，将同源测试与跨源测试分开，统一比较神经元分割方法。

https://neurips.cc/virtual/2026/poster/139121

## CORAL: A Benchmark for Structure-aware and Brain-wide Neuron Reconstruction in Light Microscopy

【导读摘录】局部纤维分割分数高，不能保证长距离神经突起能在整脑中接通。

【导读摘录】同时评估局部和全脑重建，用纤维结构指标检查连接质量，并研究局部追踪如何扩展至全脑。

https://neurips.cc/virtual/2026/poster/139515

## CHAMMI-75: Pre-training multi-channel models with heterogeneous microscopy images

【导读摘录】不同研究的通道数量和含义不一致，难以共同预训练并公平比较模型。

【导读摘录】汇集 75 项研究的异构多通道显微图像，评估能适配通道变化的形态表征。

https://proceedings.iclr.cc/paper_files/paper/2026/hash/83eb339ed42297658fa24b5cec939285-Abstract-Conference.html

## MorphoHELM: A Comprehensive Benchmark for Evaluating Representations for Microscopy-Based Morphology Assays

【导读摘录】研究使用不同细胞、任务和指标，无法判断哪种表征更能保留表型信息。

【导读摘录】把 Cell Painting 的特征提取方法放进共同的多任务评测框架，比较不同用途下的迁移能力。

https://neurips.cc/virtual/2026/poster/139503

## sMCC40M: A Context-Aware Dataset and Benchmark for Single-Cell Spatial Transcriptomics

【导读摘录】小规模或测点级配对很难判断形态模型能否迁移到新患者与新背景。

【导读摘录】建立大规模单细胞形态、分子读数和背景信息的配对基准，考察跨患者及条件泛化。

https://neurips.cc/virtual/2026/poster/153914

## spora: A Unified Multimodal Dataset for Spatial Proteomics

【导读摘录】多中心、多技术的复用成像分散，标记与数据接口不统一。

【导读摘录】整理跨队列的多重空间蛋白成像，用统一接口和基准支持模型预训练与比较。

https://neurips.cc/virtual/2026/poster/139800

## CAPSUL: A Comprehensive Human Protein Benchmark for Subcellular Localization

【导读摘录】缺少能把细粒度亚细胞位置和多种三维蛋白结构表示对应起来的统一评测集。

【导读摘录】建立带定位标注的人类蛋白结构基准，比较不同结构表示对区室判断的价值。

https://proceedings.iclr.cc/paper_files/paper/2026/hash/a99e171c485506d03c89e7202d01cddc-Abstract-Conference.html

## scCluBench: Comprehensive Benchmarking of Clustering Algorithms for Single-Cell RNA Sequencing

【导读摘录】各方法的数据、预处理和基线不统一，算法差异和数据处理差异难分。

【导读摘录】统一处理 36 个跨组织数据集，在共同条件下复现传统与深度聚类方法。

https://ojs.aaai.org/index.php/AAAI/article/view/37110

## scShapeBench: Discovering geometry from high dimensional scRNAseq data

【导读摘录】同样的聚类指标很难说明模型是否保留了连续分支、环等全局形状。

【导读摘录】将已知几何的合成数据与专家标注数据组合，比较自动形状识别方法。

https://neurips.cc/virtual/2026/poster/139214

## TraceSim: A Generative Simulator and Benchmark for Joint scRNA-seq and Lineage Tracing

【导读摘录】真实单细胞数据很少同时具有完整谱系和每个时刻的表达真值。

【导读摘录】联合模拟表达轨迹与谱系，控制命运偏向和测量噪声，检验早期命运预测与树重建。

https://neurips.cc/virtual/2026/poster/139529

## Chem-PerturBridge: a harmonized compendium of small molecule perturbation transcriptomic effects

【导读摘录】不同数据集的命名、对照和预处理差异让表达响应难以比较。

【导读摘录】统一标识与元数据，把多个来源的响应纳入共同资源，量化不同来源的一致程度。

https://neurips.cc/virtual/2026/poster/139372

## Position: Temporal Measurement Interval Determines Computational and Model Complexity in Single-Cell Perturbation Analysis

【导读摘录】间隔越长，恢复跨时间细胞配对越难，不同数据集的预测难度也未必可比。

【导读摘录】在明确假设下分析匹配可行性与模型复杂度的变化，提出用观测间隔刻画任务难度。

https://proceedings.mlr.press/v306/jafari26a.html

## Position: Virtual Cells Need Context, Not Just Scale

【导读摘录】大规模训练仍可能只覆盖狭窄的细胞背景，难以回答新生物情境下的问题。

【导读摘录】把上下文覆盖作为独立于参数量的关键变量，主张按生物背景的缺口设计数据与评测。

https://proceedings.mlr.press/v306/dibaeinia26a.html

## SC-Arena: A Natural Language Benchmark for Single-Cell Reasoning with Knowledge-Augmented Evaluation

【导读摘录】单一分类题无法检验模型能否用自然语言解释细胞属性和基因关系。

【导读摘录】用统一虚拟细胞表述构造多种问答任务，并把生物知识引入评分。

https://proceedings.iclr.cc/paper_files/paper/2026/hash/047c84ec50bd8ea29349b996fc64af4b-Abstract-Conference.html

## Zero-Shot Cross-Cell-Line Perturbation Prediction Needs Controls

【导读摘录】跨细胞系预测得分可能源自模型复现了目标细胞系的基线状态。

【导读摘录】严格留出细胞系，加入直接复制对照及平移对照等简单基线，检查超出基线的增益。

https://neurips.cc/virtual/2026/poster/139089

## PertReason: A Knowledge-Grounded Benchmark and Framework for Cell-State-Conditioned Mechanistic Reasoning of Perturbation Effects

【导读摘录】相同条件在不同细胞状态中可能有不同结果，通用解释难以判断是否符合当前状态。

【导读摘录】把细胞状态和知识证据一同纳入问题，联合评价结果预测及机制推理。

https://neurips.cc/virtual/2026/poster/139067

## Plausibility Is Not Prediction: Contrastive Evidence for LLM-Based Cellular Perturbation Reasoning

【导读摘录】能讲出合理故事并不保证能预测哪些基因会发生变化。

【导读摘录】把相关案例中的正反证据并列组织，按真实响应检验推理带来的预测增益。

https://neurips.cc/virtual/2026/poster/152410

## AssayBench: An Assay-Level Virtual Cell Benchmark for LLMs and Agents

【导读摘录】只衡量表达重建不能回答模型是否能预测整项表型测定的结果。

【导读摘录】将公开表型测定转化为排序任务，比较语言模型与智能体对整项测定结果的预测能力。

https://neurips.cc/virtual/2026/poster/139516

