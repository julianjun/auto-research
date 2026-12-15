# 可质疑清单（文献是地图，不是教条）

> 每条都是“前人默认成立、但可能没测过”的前提，或带条件的主张。探索时把它们当靶子做小实验，而不是当结论照搬。很多好 idea 来自发现前人的默认前提在新条件下不成立。

| 来源 | 默认前提（未检验） | 作者主张（条件与证据） | 已知反例 |
|---|---|---|---|
| DinoBloom: A Foundation Model for Generalizable Cell Embeddings in Hematology（MICCAI 2024） | 未检验的是，源库拟合的固定分类头在没有目标标签且患者、涂片和图像均独立的来源上，能否保留库内相对优势。来源可读性、相邻成熟阶段的错误及实际影响需要分开测。 | Acevedo 未参与自监督预训练。下游分类在这个库内做五折，仍然用了目标库的标注。 | — |
| Uni-Hema: Unified Model for Digital Hematopathology（CVPR 2026） | 【推断】共享图像特征能让不同标注任务彼此受益，任务提示不会让模型过度依赖病种或数据来源。 | — | — |
| RedDino: A foundation model for red blood cell analysis（MICCAI 2025） | 图块、裁剪和正则化的表现能否跨来源复现，收益来自细胞形态还是背景与尺度尚待区分。DSE 与预训练清单共引 [20]，具体图像是否独立未证实。 | Elsafty 用一个来源训练分类头，换其余来源测试。开发阶段用过来源 1 到 2 选配置。Chula 与 DSE 各自在库内做五折。 | — |
| Genetically Aligned Patient Representations Improve Hematological Diagnosis（MICCAI 2026） | 【推断】对患者细胞随机抽样后仍能保留分型信号，共享疾病亚型的患者间具有可对齐的遗传和形态特征。 | — | — |
| WBCAtt+: Fine-Grained Pixel-Level Morphological Annotations for White Blood Cell Images（Medical Image Analysis 2026） | 【推断】分区后得到的属性信息在成像条件变化时仍然有用。 | — | — |
| Integrating Clinical Knowledge into Concept Bottleneck Models（MICCAI 2024） | 【推断】将一组属性概率置零引起的输出变化能代表模型对该属性的依赖。 | — | — |
| Deep generative classification of blood cell morphology（Nature Machine Intelligence 2025） | 【推断】同样加噪后，不同类别导致的还原误差差异能反映形态证据，且不易被设备本身主导。 | — | — |
| An expert-level vision-language model for multitask diagnostic morphology in clinical labo（npj Digital Medicine 2026） | 【推断】给定各数据集的类别选项后，模型能把同一形态稳定对应到不同来源的标签。 | — | — |
| CellSAM: a foundation model for cell segmentation（Nature Methods 2025） | 【推断】新图像仍能可靠检出每个细胞的外接框，且一个框足够确定要分出的对象。 | — | — |
| Explainable AI identifies diagnostic cells of genetic AML subtypes（PLOS Digital Health 2023） | 【推断】经质控且可疑细胞较多的涂片上学到的分型线索，对临床难例仍有用。 | — | — |
| QG-MIL: A Gated Transformer Aggregator for Domain-Agnostic Multiple Instance Learning in M（MICCAI 2026） | 【推断】把注意力分给更多细胞有利于稳健预测，即使某些疾病的关键细胞非常少。 | — | — |
| Evaluating batch correction methods for image-based cell profiling（Nature Communications 2024） | 【推断】重复化合物产生的形态相似性可代表希望保留的生物信息。 | — | — |
| Avoiding Leakage Poisoning: Concept Interventions Under Distribution Shifts（ICML 2025） | 【推断】属性预测的不确定程度能反映样本特有信息是否值得保留。 | — | — |
| WILDS: A Benchmark of in-the-Wild Distribution Shifts（ICML 2021） | 【推断】选定的域划分与部署差异相符，域内参照能够回答相应的反事实问题。 | — | — |
| Synergizing Deep Learning and Biological Heuristics for Extreme Long-Tail White Blood Cell（2026 IEEE 23rd International Symposium on Biomedical Imaging (ISBI) 2026） | — | — | §3 称 Swin-T，训练与提交代码均指定 swin_small_patch4_window7_224.ms_in22k_ft_in1k。 |
| DeepHeme, a high-performance, generalizable deep ensemble for bone marrow morphometry and （Science Translational Medicine 2025） | — | — | 图2C 混合人群外测下降更多，嗜碱粒细胞尤甚。扫描仪、染色、疾病谱共同变化。 |
| A high-resolution large-scale dataset of pathological and normal white blood cells（Scientific Data 2023） | — | — | Data Records 原始细胞为 5,091，不能无解释地对应 F7 估计约 4,300。 |
| A large dataset of white blood cells containing cell locations and types, along with segme（Scientific Reports 2022） | — | — | 表7 Test-B 只有淋巴和中性粒双标，表3 嗜碱只给整细胞。 |
| Test-Time Augmentation for Cross-Domain Leukocyte Classification via OOD Filtering and Sel（Journal of Imaging 2025） | — | — | 表1 PBC→Raabin DenseNet-121 加权 F1 60.5 降至 58.6，表4 VGG19 有负例。 |
| Improving the generalizability of white blood cell classification with few-shot domain ada（Journal of Pathology Informatics 2024） | — | — | 附 C.1 的 LISC 和 BCCD 微调不转色更高。 |
| A large expert-annotated single-cell peripheral blood dataset for hematological disease di（Scientific Data 2025） | — | — | Methods 仍有同一细胞的不同焦距或裁图。 |
| Exhaustive white blood cell extraction and profiling across whole-slide images of blood an（medRxiv 预印本 2026） | — | — | 补表 1 的外周 AC1→骨髓 Höfener 由 Blob 以 0.80 领先，转到混合 B-ALL 则 Faster 以 0.70 领先。补表 4 的 Matek 每簇 1 枚不及仅源原型。 |
| Adaptive Stain Normalization for Cross-Domain Medical Histology（Medical Image Computing and Computer Assisted Intervention – MICCAI 2025 2025） | — | — | 表 1 的血细胞任务上 StainGAN 更高，Vahadane 比基线更低。无法确认 GAN 是否见过目标图像。 |
| Rapid multi-species malaria parasite detection using deep learning（npj Digital Medicine 2026） | — | — | 表 2 未检出大小模型显著差异，未证等效。表 3 不改模型时切换倍率明显恶化。 |
| Multicentric data challenge for artificial intelligence-based classification of leukocytes（npj Precision Oncology 2026） | — | — | 论文 Results 提及平衡准确率，三队同期报告说明赛分为 GIoU 与 F1 混合。DinoBloom 上游清单含 AML Matek。 |
| TransNet–SAM2: A Transformer–Foundation Model Framework for Prompt-Free Segmentation of Wh（Diagnostics 2026） | — | — | 表3列Raabin训练验证，§2.1.2按白细胞面积筛块，表8适用子集不明 |
| Detection-Guided ROI-Constrained Diffusion for Weakly Supervised White Blood Cell Segmenta（Journal of Clinical Medicine 2026） | — | — | 表6加入扩散的内部Dice差−0.0075，95%区间−0.0083至−0.0066，仅记录级 |
| RedTell: an AI tool for interpretable analysis of red blood cell morphology（Frontiers in Physiology 2023） | — | — | 图2D少量训练仍漏分，图4 MP-IDB黏连分离失败 |
| SegPC-2021: A challenge & dataset on segmentation of Multiple Myeloma plasma cells from mi（Medical Image Analysis 2023） | — | — | 摘要未说明跨中心留出或完整预训练来源 |
| NuClick: A deep learning framework for interactive segmentation of microscopic images（Medical Image Analysis 2020） | — | — | §4.1模拟骨髓拥挤，非真实骨髓，§4.3的DQ文字与表数有矛盾 |
| Stain-Standardized Deep Learning Framework for Robust Leukocyte Segmentation Across Hetero（Information 2026） | — | — | §2.2及§2.3.2分析LISC选通道，§2.3.1全层可训练与公开脚本冻结不一致 |
| Advancing instance segmentation and WBC classification in peripheral blood smear through d（Expert Systems with Applications 2024） | — | — | §5已知两库模型表现后用Xception，上游接触本库，不能认作全程未见 |
| One-Prompt to Segment All Medical Images（2024 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR) 2024） | — | — | 人工提示模板或逐图理想提示使用目标信息，自动模式也缺模板选择细节 |
| In Search of Lost Domain Generalization（ICLR 2021） | — | — | §3.1 目标域验证属 oracle，§4 留一源域选模并不总占优。 |
| DINOv2: Learning Robust Visual Features without Supervision（Transactions on Machine Learning Research 2024） | — | — | 附 A.3 的相对去重不是所有未来目标库的证明。 |
| Segment Anything（2023 IEEE/CVF International Conference on Computer Vision (ICCV) 2023） | — | — | 附 E.4 表7 由受监督 ViTDet-H 供框，SAM 掩膜 AP 未超过原检测系统。 |
| Single Domain Generalization Benchmark: Current State and Challenges（International Journal of Computer Vision 2026） | — | — | 指出按域外平均准确率选检查点会发生泄漏。 |
| CoNIC Challenge: Pushing the frontiers of nuclear detection, segmentation, classification （Medical Image Analysis 2024） | — | — | §2.1.2 指出 mPQ+ 与逐图 mPQ 不同。 |
| UniCAS: A foundation model for cervical cytology screening（Cell Reports Medicine 2026） | — | — | 方法写区域检测分割训练十万步，不可借整片无微调说明每个头。 |
| Robust Fine-Tuning of Zero-Shot Models（2022 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR) 2022） | — | — | 表1全量微调相对无源训练在R和A下降，optimal列不可当直接测试 |
| Learning Transferable Visual Models From Natural Language Supervision（ICML 2021） | — | — | §4仅9个集合未检出重叠，且近重复检测可能漏检 |
| Test-Time Prompt Tuning for Zero-Shot Generalization in Vision-Language Models（NeurIPS 2022） | — | — | 表1在Sketch上CoCoOp加TPT由48.75降至48.47 |
| CLIP the Gap: A Single Domain Generalization Approach for Object Detection（2023 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR) 2023） | — | — | 表6文本损失令夜晴由37.0降至36.0。§5提示依赖对偏移的先验 |
| Domain generalization across tumor types, laboratories, and species — Insights from the 20（Medical Image Analysis 2024） | — | — | §4.1 领先两队与多源基线逐图差异未达显著，不能视作等效 |
| KongNet: A multi-headed deep learning model for detection and classification of nuclei in （Medical Image Analysis 2026） | — | — | §4.6 多头消融主要在其他任务，未作本赛道固定数据仅换 FM 对照 |
| PASTA: Proportional Amplitude Spectrum Training Augmentation for Syn-to-Real Domain Genera（2023 IEEE/CVF International Conference on Computer Vision (ICCV) 2023） | — | — | 表2 R101检测单PASTA 55.2低于RandAug 57.2，组合59.9。图4目标检测灵敏度分析，增强参数首次选择来源未明。 |
| Stronger, Fewer, & Superior: Harnessing Vision Foundation Models for Domain Generalized Se（2024 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR) 2024） | — | — | 表2 CLIP全调均值51.1比冻结52.4低，MAE在BDD的Rein不及全调。表3高斯噪声6.2低于HGFormer的27.2。 |
| Rein++: Efficient Generalization and Adaptation for Semantic Segmentation With Vision Foun（IEEE Transactions on Pattern Analysis and Machine Intelligence 2026） | — | — | 表III以Cityscapes为源测ACDC、BDD、Mapillary时，EVA02-L全调平均69.0高于Rein-G的67.5。不能泛称适配器总是胜出。 |
| EDAPS: Enhanced Domain-Adaptive Panoptic Segmentation（2023 IEEE/CVF International Conference on Computer Vision (ICCV) 2023） | — | — | 表8全配方全景更优但实例mAP低于只加自训练与平均教师 |
| A Multi-Organ Nucleus Segmentation Challenge（IEEE Transactions on Medical Imaging 2020） | — | — | 作者对前五名事后集成，未作为独立盲测方案 |
| A foundation model for generalizable disease detection from retinal images（Nature 2023） | — | — | 图 2a、b 显示内外差距，正文的 IDRiD 两处均值和区间完全相同，补表未核。 |
| OCELOT 2023: Cell detection from cell–tissue interaction challenge（Medical Image Analysis 2025） | — | — | 表 4 常规 ImageNet SegFormer 队在平均 F1 只低 .23 点，不能归因或判等效。 |
| Impact of tissue staining and scanner variation on the performance of pathology foundation（The Journal of Pathology Clinical Research 2026） | — | — | 图 3 加入 C4 后部分模型 C1 下降；图 5 不同模型对设备变化反应不同。 |
| Measuring Robustness to Natural Distribution Shifts in Image Classification（NeurIPS 2020） | — | — | §4合成扰动稳健性难以保证自然偏移稳健性 |
| Is Large-scale Pretraining the Secret to Good Domain Generalization?（ICLR 2025） | — | — | §5低对齐子集MIRO加参数平均57.2、CLIPood 57.1，未做等效检验 |
| What Do We Learn from a Large-Scale Study of Pre-Trained Visual Representations in Sim and（ICRA 2024） | — | — | 图 4 实机训练与直接迁移仿真策略结果不同 |
| Masked Autoencoders Are Scalable Vision Learners（2022 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR) 2022） | — | — | P18 平均排序仍支持线性筛选，P10 冻结对应不占优 |
| What Do Self-Supervised Vision Transformers Learn?（ICLR 2023） | — | — | P10 冻结 DAVIS 最佳层下对比法可领先 MAE，P18 架构混杂 |
| Siamese Masked Autoencoders（NeurIPS 2023） | — | — | 表1 ViT-S/16 DINO 已达61.8，P04 新增历史的收益依任务变化 |
| Recurrent Video Masked Autoencoders（CVPR 2026） | — | — | 表2 VIP 小模型35.9低于 P03 的37.3，P08 蒸馏小模型39.4 |
| Emerging Properties in Self-Supervised Vision Transformers（ICCV 2021） | — | — | P06 局部检验，P10 对应任务可由 MoCo v3 领先 |
| Patch-Level Representation Learning for Self-Supervised Vision Transformers（2022 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR) 2022） | — | — | 补表1 UPerNet 160k 后 ADE 差距缩为0.9点，未独立控制头和步数 |
| iBOT: Image BERT Pre-Training with Online Tokenizer（ICLR 2022） | — | — | P01 像素也能微调成功，P08 表3检索不随局部项受益 |
| Teaching Matters: Investigating the Role of Supervision in Vision Transformers（2023 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR) 2023） | — | — | P05 在 DAVIS 最佳层仍为12，不能一律前移 |
| Unsupervised Learning of Visual Features by Contrasting Cluster Assignments（NeurIPS 2020） | — | — | 补表9 固定随机原型73.1%，学习73.9%，P12 长尾反转 |
| The Hidden Uniform Cluster Prior in Self-Supervised Learning（ICLR 2023） | — | — | 同下游换预训练源即反向，iNat18 预训后距离分类也变差 |
| Improving Self-supervised Learning with Automated Unsupervised Outlier Arbitration（NeurIPS 2021） | — | — | 表5 连最高权重的增强组也易与干净图分开，未验证语义真值 |
| Dense Contrastive Learning for Self-Supervised Visual Pre-Training（2021 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR) 2021） | — | — | 表5 随机也有56.0 AP，表4 稠密权重过大损害分类 |
| Scaling Laws for Data Filtering-- Data Curation cannot be Compute Agnostic（CVPR 2024） | — | — | 低预算仍宜严格过滤，P15 跨档结果未被同协议推翻 |
| Scaling Language-Free Visual Representation Learning（ICCV 2025） | — | — | 图4 视觉中心任务约2B后趋平，语言信息仍参与下游 |
| A Closer Look at Benchmarking Self-supervised Pre-training with Image Classification（International Journal of Computer Vision 2025） | — | — | P01 图9 单个同架构模型对仍可反转 |
| FastDINOv2: Frequency Based Curriculum Learning Improves Robustness and Training Speed（NeurIPS 2025） | — | — | 全尺寸仍33.5GB，干净准确率降低，IN100 表2与§4.2轮次不一致 |
| Vision Transformers Need Registers（ICLR 2024） | — | — | 同表 OpenCLIP 三列下降，P22 不另训可恢复大部 |
| Vision Transformers Don't Need Trained Registers（Advances in Neural Information Processing Systems 38 2025） | — | — | 表5 OpenCLIP 改变很小，P25 限定置零解释 |
| Vision Transformers Need More Than Registers（CVPR 2026） | — | — | 表2 缩小窗口提高 PiB 但分类损失，表9 选7可缓解 |
| Denoising Vision Transformers（Computer Vision – ECCV 2024 2024） | — | — | 表2 DeiT-III 深度 δ1 72.16→71.36。附表S2 只加位置均值也不升 |
| When and why vision-language models behave like bags-of-words, and what to do about it?（ICLR 2023） | — | — | P27 表5、P30 表2，换题与方向优势可缩小或反向 |
| Dense and Aligned Captions (DAC) Promote Compositional Reasoning in VL Models（Advances in Neural Information Processing Systems 36 2023） | — | — | P29 表1 原题优势在加同义句后显著缩小，交换类仍有效 |
| The Hard Positive Truth about Vision-Language Compositionality（Computer Vision – ECCV 2024 2024） | — | — | 表1 SWAP 中 DAC-LLM 仍强，补表7 普通 COCO 微调常规检索更好 |
| BREPS: Bounding-Box Robustness Evaluation of Promptable Segmentation（AAAI 2026） | — | — | 表3 更好的非紧框存在，SAM2.1 同样有方差 |
| Activation Quantization of Vision Encoders Needs Prefixing Registers（Computer Vision – ECCV 2026 2026） | — | — | 附表15 分开量化亦有效，表2 强八位底座未增益 |
| Fine-Tuning can Distort Pretrained Features and Underperform Out-of-Distribution（ICLR 2022） | — | — | 弱 MoCo-v1 在新子类 FT/LP 71/66，P38 表 4 反转 |
| Lipsum-FT: Robust Fine-Tuning of Zero-Shot Models Using Random Text Guidance（ICLR 2024） | — | — | 表 4b 不更新的零样本 B/16 偏移均值 59.3 高于三种头微调 |
| Proxy-FDA: Proxy-based Feature Distribution Alignment for Fine-tuning Vision Foundation Mo（ICML 2025） | — | — | 附表 5 只约束邻域时 DINOv2 已有 +0.68 点，额外生成作用小 |
| Harnessing Vision Foundation Models for High-Performance, Training-Free Open Vocabulary Se（2025 IEEE/CVF International Conference on Computer Vision (ICCV) 2025） | — | — | 表 5 VOC21 只给预测掩码 58.3，低于无精修 64.5 |
| Looking Beyond the Window: Global-Local Aligned CLIP for Training-free Open-Vocabulary Sem（CVPR 2026） | — | — | 表 1 允许库别调参 CASS 44.4，高于默认方案 44.0 |
| AM-RADIO: Agglomerative Vision Foundation Model Reduce All Domains Into One（2024 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR) 2024） | — | — | P43 图 2 检查零样本损失，P42 表 3 零样本未同步改善 |
| RADIOv2.5: Improved Baselines for Agglomerative Vision Foundation Models（CVPR 2025） | — | — | 表 1 B→C DocVQA 提升但 SAM COCO 75.49→74.19 |
| TIES-Merging: Resolving Interference When Merging Models（Advances in Neural Information Processing Systems 36 2023） | — | — | 表 3 WNLI 任务算术 59.2、本文 58.8 |
| TRACER: Persistent Regularization for Robust Multimodal Finetuning（ICML 2026） | — | — | P38 附录表 4b 的 LP 头排序不同，日程与头设置未完全对齐 |
| Faster Parameter-Efficient Tuning with Token Redundancy Reduction（2025 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR) 2025） | — | — | 表3 简单二分匹配得到近同速度，取消梯度阻断损失更大 |
| CROMA: Remote Sensing Representations with Contrastive Radar-Optical Masked Autoencoders（Advances in Neural Information Processing Systems 36 2023） | — | — | P48 表 A3 作物分割反转 |
| R3M: A Universal Visual Representation for Robot Manipulation（CoRL 2023） | — | — | P51 跨任务均值超越，P60 基于模型的强化学习有从头训反例 |
| Where are we in the search for an Artificial Visual Cortex for Embodied Intelligence?（Advances in Neural Information Processing Systems 36 2023） | — | — | 图 4 R3M 在三个任务组胜，P52 实机排序再变 |
| 3D-MVP: 3D Multiview Pretraining for Manipulation（2025 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR) 2025） | — | — | 表 2 用任务本身资料预训练已有 67.5%，无直接二维强基线 |
| SciVid: Cross-Domain Evaluation of Video Models in Scientific Applications（ICCV 2025） | — | — | 图 3 Digital Typhoon 乱序变化在噪声内，表 5 缩图在 STIR 强于 DINOv2-L |
| SubspaceAD: Training-Free Few-Shot Anomaly Detection via Subspace Modeling（CVPR 2026） | — | — | 补表 7 换 DINOv3-7B 在 672 单参照 VisA 未见优势 |
| Specialized Foundation Models Struggle to Beat Supervised Baselines（ICLR 2025） | — | — | 表 19 20% 时 DOFA-L 比监督流程高 74.26 对 71.49 |
| The Surprising Ineffectiveness of Pre-Trained Visual Representations for Model-Based Reinf（Advances in Neural Information Processing Systems 37 2024） | — | — | 图 4 VC-1 是跨环境仍较强的例外，P52 的少演示实机协议不同 |
| MuViT: Multi-Resolution Vision Transformers for Learning Across Scales in Microscopy（CVPR 2026） | — | — | 表 1 细尺度重建对错误坐标的敏感性较低，表 5 HIPT 无本集预训练 |
| Intervention-Aware Multiscale Representation Learning from Imaging Phenomics and Perturbat（CVPR 2026） | — | — | 表 3 RxRx3 ViT 直接药物对齐 AP .252 低于 DINO .300，而表 2 单样本迁移方向相反 |
| Making the Most of Text Semantics to Improve Biomedical Vision–Language Processing（ECCV 2022） | — | — | P78 表 6 对比度升而重合下降，未列局部加强版 |
| MemSAM: Taming Segment Anything Model for Echocardiography Video Segmentation（2024 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR) 2024） | — | — | P83 同名 CAMUS-Semi 改成只测两端，不直接作后续复现 |
| Semi-supervised Echocardiography Video Segmentation via Anchor Semantic Awareness and Cont（CVPR 2026） | — | — | 表 1 Full 为 94.36，未给所有对手同条件 Full 的结果 |
| SF-DINO: Spatial-Frequency Adapted Foundation Model for Multiple Myeloma Diagnosis（MICCAI 2026） | — | — | 表3 RMT F1 为94.71%，缺 P85 直接测试，§3.5 报差与表不合 |
| DINOv3（TMLR 2026） | — | — | 图9b 晚教师双尺度仍达54.9，正式补图20b 寄存器未提高该次 ADE |
| DataComp: In search of the next generation of multimodal datasets（NeurIPS (Datasets and Benchmarks Track) 2023） | — | — | P16 同中档池加大总采样后宽筛胜 |
| BiVLC: Extending Vision-Language Compositionality Evaluation with Text-to-Image Retrieval（NeurIPS Datasets and Benchmarks Track 2024） | — | — | 表5 能识别合成图仍难通过整组，不能排除其他捷径 |
| PANGAEA: Assessing Geospatial Foundation Models Capabilities through a Global and Inclusiv（IEEE Geoscience and Remote Sensing Magazine 2026） | — | — | 表 A3 简单监督 ViT 光学 38.53 接近 CROMA 光学 38.51，未检验等效 |
| AnomalyDINO: Boosting Patch-based Few-Shot Anomaly Detection with DINOv2（WACV 2025） | — | — | P56 附表 5、11 在另一判异规则复现方向敏感损害 |
| Lost in the Middle: How Language Models Use Long Contexts（Transactions of the Association for Computational Linguistics 2024） | — | — | 图 9 多文档问答未得到合成检索同幅增益 |
| When GeoFMs Meet VHR: Benchmarking Foundation Models on Very High Resolution Earth Observa（arXiv 2026） | — | — | 表 IX 10% NZ Cattle，专用 SkySense 仍有 75.6±0.7 |
| Learning representations for image-based profiling of perturbations（Nature Communications 2024） | — | — | P62 图 5 在 JUMP 传统特征上白化落后于基线 |
| Cell-DINO: Self-supervised image-based embeddings for cell fluorescent microscopy（PLOS Computational Biology 2025） | — | — | 表 4 未校正时 SubCell 6.18 高于 Cell-DINO 5.48。P64 限制跨任务推断 |
| Advancing morphological profiling with self-supervised learning through comparative insigh（Nature Methods 2026） | — | — | 图 2 生物相关性未普遍显著提升。表 1 经典特征超过 MAE-B/16 的两重复场景 |
| Segment Anything for Microscopy（Nature Methods 2025） | — | — | 图 6a 默认 SAM 交互质量优于光镜通用版，6c 行为反转 |
| Towards a general-purpose foundation model for computational pathology（Nature Medicine 2024） | — | — | P68 图 3 病理与通用组没有普遍显著差异 |
| Benchmarking foundation models as feature extractors for weakly supervised computational p（Nature Biomedical Engineering 2026） | — | — | 图 2g 在统一 MIL 下原始块更强，未测全部原生头 |
| A benchmark study of vision and pathology foundation models for computational pathology（Nature Communications 2026） | — | — | P67 单模型强不构成组间普遍优势 |
| PathScaleBench: A Multidimensional Benchmark of Cross-Scale Representation Behavior and Ma（Journal of Imaging Informatics in Medicine 2026） | — | — | Virchow2 全局 CKA 降低而换倍率分类改善 |
| Can a Natural Image-Based Foundation Model Outperform a Retina-Specific Model in Detecting（Ophthalmology Science 2026） | — | — | 图 11 卒中 DINOv2-B 的 ECE .024。正文引图 S6A，PAPILA 领先的是 L .625，RETFound .558。青光眼定义也不同 |
| Comparison of RETFound and a Supervised Convolutional Neural Network for Detection of Refe（Ophthalmology Science 2026） | — | — | 表 3 裁剪 VGG-19 敏感度 .453，接近全图 RETFound .460 |
| Shifting the retinal foundation models paradigm from slices to volumes for optical coheren（npj Digital Medicine 2026） | — | — | 表 3 HYMC 的 DINOv2 多片 .82 高于视频 .80。图 4 救回组 57% 中片可见 |
| Enhancing representation in radiography-reports foundation model: a granular alignment alg（Nature Communications 2024） | — | — | P77 表 5 局部版 1.142±.04 未列入该文表 6 |
| Segment anything in medical images（Nature Communications 2024） | — | — | P81 表 4 同尺寸同微调后的心超优势很小 |
| Prompting with the human-touch: evaluating model-sensitivity of foundation models for musc（arXiv 2026） | — | — | 表 4–5 三维 nnInteractive 组合提示 Dice 75.92%→75.59%，下降很小 |
| Foundation versus domain-specific models for left ventricular segmentation on cardiac ultr（npj Digital Medicine 2025） | — | — | 表 1 专用 EchoNet 内测 Dice .915 高于 SAM112 .911，输入视频不同 |
| Localizing Objects with Self-Supervised Transformers and no Labels（BMVC 2021） | — | — | P21 表3 更换特征来源后不稳定 |
| Zero-Ablation Overstates Register Content Dependence in DINO Vision Transformers（CVPR Workshops (HOW) 2026） | — | — | P22 在另一模型上移动神经元，非同一消融 |
| It Takes Two to Probe, Thousands to Retrieve: Putting Vision--Language Probes to the Retri（arXiv 2026） | — | — | 两库方向不同，Self 自选偏差比 Other 大 |
| Satellite Pretraining Is Not One Thing: A Matched-Pair Study of Generic and Earth-Observat（arXiv 2026） | — | — | 表 5 训练探针未对应复现 SatMAE 的近邻反转 |
| ImageNet, RadiologyNET, or RadImageNet? Evaluating Pretraining Across CT, MRI, and X-Ray C（Journal of Imaging 2026） | — | — | §4 头更换及未单独调学习率仍可解释 RadImageNet 失效 |
| SugarCrepe: Fixing Hackable Benchmarks for Vision-Language Compositionality（NeurIPS Datasets and Benchmarks Track 2023） | — | — | P30 表2 改成双向后普通微调逆转，P31 负例难度依候选 |
| Domain Generalization of Histopathology Foundation Models in Multicenter, Multi-Scanner Co（Journal of Imaging 2026） | — | — | 表 5 在整片任务近饱和，不能称域偏移必然大幅损害 |
| What Should Not Be Contrastive in Contrastive Learning（ICLR 2021） | — | — | 表 5 加入纹理相关特征后 IN-C-100 的准确率反向下降。表 4 的 LooC++ 在 IN-C-100 上未超过 MoCo++。 |
| Towards robust foundation models for digital pathology（Nature Communications 2026） | — | — | 完全相关属于人为压力测试，区间横跨模型，无实际医院误诊率含义。 |
| THUNDER: Tile-level Histopathology image UNDERstanding benchmark（NeurIPS Datasets and Benchmarks Track 2025） | — | — | 校准依赖下游头，图块上的结论不直接推广到整张切片。 |
| A clinical benchmark of public self-supervised pathology foundation models（Nature Communications 2025） | — | — | 模型与数据并非独立控制，部分 MSKCC 评估样本与预训练的重叠无法排除。 |
| Understanding pre-training data effects in retinal foundation models using two large fundu（Nature Communications 2026） | — | — | 来源、设备、人群结构与疾病谱同时不同，年龄亚组差值只对应指定评估。 |
| Knowledge-guided adaptation of pathology foundation models effectively improves cross-doma（Nature Communications 2025） | — | — | 核心对照为 CONCH 与 ABMIL，不能据此认定为 DINO 特有问题。 |
| AdvDINO: Domain-Adversarial Self-Supervised Representation Learning for Spatial Proteomics（MIDL 2026） | — | — | 切片与患者身份可能相关。表 1 的均值与标准差不足以证明单独的生存获益。 |
| A foundation model for clinical-grade computational pathology and rare cancers detection（Nature Medicine 2024） | — | — | 区分 Virchow 与 Virchow2 的训练配方，标本级评价不能替代细胞级指标。 |
| A whole-slide foundation model for digital pathology from real-world data（Nature 2024） | — | — | 图块编码器单独评估和使用完整整片模型的结果不可直接互换。 |
| Towards Effective Surgical Representation Learning with DINO Models（MIDL 2026） | — | — | 单帧表征与时序模型不同，不能把所有差异归入 DINO 版本。 |
| Curia: A Multi-Modal Foundation Model for Radiology（arXiv 2025） | — | — | 仅核实 arXiv 版本，同一成像检查可包含多张二维图，不能将图像量换算为病例数。 |
| Health system learning enables generalist neuroimaging models（Nature Medicine 2026） | — | — | 输入维度、训练目标和架构可能同时改变，和 DINOv3 的差距还混入预训练来源。 |
| Resolution and tissue context across eight pathology foundation models: A controlled field（Computers in Biology and Medicine 2027） | — | — | 重采样及预训练倍率范围仍可能影响结果。报告按 2026 年收录，正式卷期为 2027 年 1 月。 |
| Incentivizing DINOv3 Adaptation for Medical Vision Tasks via Feature Disentanglement（MIDL 2026） | — | — | 特征正交本身不证明统计独立，表 2 中各评价指标的变化并不一致。 |
| PathVQ: Reforming Computational Pathology Foundation Model for Whole Slide Image Analysis （NeurIPS 2025） | — | — | 还改变了信息重组和训练过程，不能把全部 AUC 增益归给保留局部特征。 |
| MINT: Molecularly Informed Training with Spatial Transcriptomics Supervision for Pathology（MICCAI 2026） | — | — | 表 3 的七任务均值与表 2 的九任务均值口径不同，使用配对转录组。 |
| Benchmarking Foundation Models for Early Multi-retinopathy Detection at National Scale: Pe（MICCAI 2026） | — | — | 固定召回率不等于共用阈值，RETFound-DINO 和 RETFound 也是不同模型。 |
| Curia-2: Scaling Self-Supervised Learning for Radiology Foundation Models（MICCAI 2026） | — | — | 34.6 点是 256 配置失稳后的恢复，同为 512 的 Curia-B 和 Curia-2-B 是 84.8 和 85.1。 |
| SkySense V2: A Unified Foundation Model for Multi-modal Remote Sensing（ICCV 2025） | — | — | 整套模型还更新了主干、提示和混合专家。 |
| HASD: Hierarchical Adaption for Pathology Slide-Level Domain-Shift（MICCAI 2025） | — | — | 使用了目标域特征，属于域适应。 |
| Single GPU Task Adaptation of Pathology Foundation Models for Whole Slide Image Analysis（NeurIPS 2025） | — | — | 聚合方式和采样也影响结果。 |
| Unsupervised Foundation Model-Agnostic Slide-Level Representation Learning（CVPR 2025） | — | — | 比较位于整片聚合层，多编码器推理增加计算。 |
| Training state-of-the-art pathology foundation models with orders of magnitude less data（MICCAI 2025） | — | — | 高分辨率版增加了训练步数，测试分辨率也改变。 |
| LaGuadia: Language-Guided Adaptive Distillation from Pathology Foundation Models（MICCAI 2026） | — | — | 单队列消融，引入了文本信息。 |
| Harnessing Adversarial Distillation to Customise Debiased, Disease-Specific Pathology Foun（MICCAI 2026） | — | — | 外部任务表现不足以单独证明站点偏差已消除。 |
| Benchmarking Pathology Foundation Models for Spatial Domain Understanding（MICCAI 2026） | — | — | 空间连续性还受聚类和平滑影响。 |
| Rotation-Agnostic Image Representation Learning for Digital Pathology（CVPR 2024） | — | — | 网络、裁剪、增强同时改变。 |
| Randomized-MLP Regularization Improves Domain Adaptation and Interpretability in DINOv2（NeurIPS 2025） | — | — | RETFound 原版采用 MAE，随机化适配在 DINOv2 上进行，局部能预测整图标签并不等于局部信息消失。 |
| Revisiting Masked Image Modeling with Standardized Color Space for Domain Generalized Fund（MICCAI 2025） | — | — | 包含重建和下游流程差异，各域排序不一致。 |
| RetFiner: A Vision-Language Refinement Scheme for Retinal Foundation Models（MICCAI 2025） | — | — | 额外文本是训练信息，结果针对线性探测。 |
| UrFound: Towards Universal Retinal Foundation Models via Knowledge-Guided Masked Modeling（MICCAI 2024） | — | — | 数据和知识监督共同变化。 |
| SelaVPR++: Towards Seamless Adaptation of Foundation Models for Efficient Place Recognitio（TPAMI 2026） | — | — | 表中时间不含图像编码，按 2026 年卷期记载。 |
| Efficient Visual Place Recognition Through Multimodal Semantic Knowledge Integration（ICCV 2025） | — | — | 教师、训练数据与描述符维度都影响结果。 |
| Concerto: Joint 2D-3D Self-Supervised Learning Emerges Spatial Representations（NeurIPS 2025） | — | — | 拼接本身已有收益，联合学习相对拼接的增量为 1.41 点。 |
| PointCSP: Cross-Sample Semantic Propagation and Stability Preservation in Self-Supervised （CVPR 2026） | — | — | 同一场景的视图一致性不能保证跨场景对应。 |
| Depth Anything V2（NeurIPS 2024） | — | — | 完整版本还改变教师规模与数据来源。 |
| EndoMamba: An Efficient Foundation Model for Endoscopic Videos via Hierarchical Pre-traini（MICCAI 2025） | — | — | 速度依赖硬件及输入，架构与数据同时变化。 |
| SegDINO: Introducing Multi-Scale Structure into DINO for Efficient Medical Image Segmentat（MICCAI 2026） | — | — | 跨库同时改变模态与器官，不能单独归因于目标大小。 |
| DINO-3DRA: Leveraging 2D Foundation Model Semantics for 3D Cerebral Aneurysm Segmentation（MICCAI 2026） | — | — | 该表和摘要中的跨队列数据口径不同。 |
| DINO-Med3D: Bridging Dimension and Domain Gaps in Volumetric Segmentation via Progressive （MICCAI 2026） | — | — | 不同器官、层厚和视野下切片数的作用不同。 |
| MM-DINOv2: Adapting Foundation Models for Multi-Modal Medical Image Analysis（MICCAI 2025） | — | — | 完整模态和缺模态结果分列，随机缺失不等于真实医院的缺失机制。 |
| Brain-Specialized Self-supervised Learning: Neuroanatomy-Aware Spatial Priors for 3D Brain（MICCAI 2026） | — | — | 不同任务并非一致获益。 |
| Resolution-Conditioned Representation Learning for Unified Brain MRI Modeling（MICCAI 2026） | — | — | 层厚与来源可能相关。 |
| Dino U-Net: Exploiting High-Fidelity Dense Features from Foundation Models for Medical Ima（MICCAI 2026） | — | — | 分割指标不能单独定位信息损失的环节。 |
| Glasses: Adapter-Enhanced DINOv3 with Boundary-Aware Multi-Scale Representations for Medic（MICCAI 2026） | — | — | Dice 与 HD 分列，原表未写 HD95。 |
| DINO-Reg: Efficient Multimodal Image Registration With Distilled Features（IEEE TMI 2025） | — | — | 时间只针对特征提取，蒸馏另需训练。 |
| Structure-aware Semantic Discrepancy and Consistency for 3D Medical Image Self-supervised （ICCV 2025） | — | — | 器官层面的分析不能替代病灶级结果。 |
| VoCo: A Simple-yet-Effective Volume Contrastive Learning Framework for 3D Medical Image An（CVPR 2024） | — | — | 依赖相对的位置关系。 |
| Geometric Visual Similarity Learning in 3D Medical Image Self-Supervised Pre-Training（CVPR 2023） | — | — | 几何和强度差异可能同时影响匹配。 |
| Anatomical Invariance Modeling and Semantic Alignment for Self-supervised Learning in 3D M（ICCV 2023） | — | — | 器官对应不能证明所有细微差异都被保留。 |
| Representing Part-Whole Hierarchies in Foundation Models by Learning Localizability, Compo（CVPR 2024） | — | — | 与本批 049 共享方法路线，不作独立复评。 |
| Autodidactic dense anatomical models（MedIA 2026） | — | — | 与本批 048 为相关出版记录，未分解版本增量。 |
| AFiRe: Anatomy-Driven Self-Supervised Learning for Fine-Grained Representation in Radiogra（AAAI 2025） | — | — | 依赖成像几何和解剖位置相似性。 |
| VasoMIM: Vascular Anatomy-Aware Masked Image Modeling for Vessel Segmentation（AAAI 2026） | — | — | 依赖前景选择，不能直接推广到任意结构。 |
| Mitigating Spurious Invariance in Contrastive Learning: A Probabilistic Self-Supervised Le（IEEE TMI 2026） | — | — | 对比学习的结果不构成特定 DINO 权重的缺陷证据。 |
| Bridging the Objective Gap: A Unified Pre-Training Framework for Few-Shot Medical Image Se（IJCAI 2026） | — | — | 证据针对原型匹配流程。 |
| Anatomy-Anchored Self-Supervision: Distilling Vision Foundation Models for Invariant Ultra（MICCAI 2026） | — | — | 区域生成器用过图像与掩膜对。 |
| Register and [CLS] tokens induce a decoupling of local and global features in large ViTs（NeurIPS 2025） | — | — | 注意力图外观不足以说明局部信息的用途。 |
| SINDER: Repairing the Singular Defects of DINOv2（ECCV 2024） | — | 表 2，DINOv2-giant 上 CAUSE 无监督分割，VOC2012 不加和加 CRF 时 mIoU 分别提高 7.1 和 6.3 点。 | 需要微调，作者报告 V100 约 6 小时。不能外推到小骨干和血细胞。 |
| INSID3: Training-Free In-Context Segmentation with DINOv3（CVPR 2026） | — | — | 对伪影训练来源的解释仍属假说。 |
| DenseDINO: Boosting Dense Self-Supervised Learning with Token-Based Point-Level Consistenc（IJCAI 2023） | — | 表 1，300 轮 ViT-S/16 的 DINO* 和 DenseDINO 分类为 70.4、69.7，分割为 56.1、63.3。表 2 固定两张 224 和四张 96 视图，后四张从全局改为局部，DINO 分类 56.1 到 58.8，分割 42.6 到 39.7。 | 表 2 正文把 58.8 写成 58，按表列数值。裁剪尺度变化不等同于单独开关局部损失。 |
| Near, far: Patch-ordering enhances vision foundation models' scene understanding（ICLR 2025） | — | 表 2，ViT-B/14 的 DINOv2R 与 NeCo 在 COCO-Things 为 84.8 对 86.4，COCO-Stuff 为 59.3 对 64.1，Pascal VOC 为 80.2 对 84.4，ADE20K 为 43.0 对 46.5。均为线性分割 mIoU。 | 早期预印本和正式版摘要数字不同。额外训练会更新骨干。约 19 GPU 小时是作者硬件下的开销。 |
| Learning Sparse Visual Representations via Spatial-Semantic Factorization（ICML 2026） | — | — | 结果依赖容量和读出协议。 |
| Are Object-Centric Representations Better at Compositional Generalization?（ICML 2026） | — | — | 场景难度和数据量改变结论。 |
| Simplifying DINO via Coding Rate Regularization（ICML 2025） | — | 表 3，ViT-B/16 的 ADE20K 冻结线性 mIoU 从 32.5 到 36.9。表 2 的 COCO 检测 AP 从 1.8 到 2.5，为 DINO 和 SimDINO。 | 图 4 的 COCO 训练稳定性比较也用 DINO 与 SimDINO。目标整体替换不单独检验 KoLeo。 |
| You Don’t Need Domain-Specific Data Augmentations When Scaling Self-Supervised Learning（NeurIPS 2024） | — | 表 1 的 ViT-L/14 在 ImageNet-22k 用无缩放裁剪加掩码，ImageNet-1k 线性准确率 84.0%，ADE20K mIoU 43.5。 | 引言中的至少 10 分援引旧工作。Shared 与删除全部增强不同，不能推出血细胞短训的方向。 |
| Franca: Nested Matryoshka Clustering for Scalable Visual Representation Learning（CVPR 2026） | — | — | 原始 DINOv2 未针对直接截断训练。 |
| Improving 2D Feature Representations by 3D-Aware Fine-Tuning（ECCV 2024） | — | — | 几何信息与配准质量影响结果。 |
| DINO-Tracker: Taming DINO for Self-Supervised Point Tracking in a Single Video（ECCV 2024） | — | — | 有测试时优化成本。 |
| Dinomaly: The Less Is More Philosophy in Multi-Class Unsupervised Anomaly Detection（CVPR 2025） | — | — | 主要检验下游重建流程。 |
| Fine-Grained DINO Tuning with Dual Supervision for Face Forgery Detection（AAAI 2026） | — | — | 引入额外操作类型标签。 |
| A Likelihood Ratio-Based Approach to Segmenting Unknown Objects（IJCV 2025） | — | — | 离群监督来源会影响横向比较。 |
| Evolved Hierarchical Masking for Self-Supervised Learning（TPAMI 2025） | — | — | 优化日程和掩码集合都影响结果。 |
| SkySense: A Multi-Modal Remote Sensing Foundation Model Towards Universal Interpretation f（CVPR 2024） | — | — | 同属 DINO 技术路线不能推出使用某个 Meta 检查点。 |
| Optimal Transport Aggregation for Visual Place Recognition（CVPR 2024） | — | — | 描述符维度与检索协议影响比较。 |
| Sonata: Self-Supervised Learning of Reliable Point Representations（CVPR 2025） | — | — | 原生点云训练，不能等同于直接迁移图像权重。 |
| Depth Anything: Unleashing the Power of Large-Scale Unlabeled Data（CVPR 2024） | — | — | 使用 DINOv2 作骨干，与纯自监督模型分开。 |
| Foundation Model for Endoscopy Video Analysis via Large-scale Self-supervised Pre-train（MICCAI 2023） | — | — | 属于视频自蒸馏，未确认加载 DINOv2 权重。 |
| General Methods Make Great Domain-specific Foundation Models: A Case-study on Fetal Ultras（MICCAI 2025） | — | — | 整套配方的成绩不能分解单个增强或正则贡献。 |
| DINO Adapted to X-Ray (DAX): Foundation Models for Intraoperative X-Ray Imaging（MICCAI 2025） | — | — | 不能直接外推到胸片或其他采集系统。 |
| Understanding Geometric Representations in Self-Supervised Vision Transformers via Subspac（ECCV 2026） | — | — | 峰值层编号限于特定模型和任务。 |
| Learning Accurate Segmentation Purely from Self-Supervision（ECCV 2026） | — | — | 前景显著性不等于小目标检出。 |
| Towards Foundation Models for 3D Scene Understanding: Instance-Aware Self-Supervised Learn（CVPR 2026） | — | — | 解码器和聚类也影响实例分割。 |
| Into the Rabbit Hull: From Task-Relevant Concepts in DINO to Minkowski Geometry（ICLR 2026） | — | — | 概念激活相关性不能单独证明因果。 |
| The Extra Tokens Matter: Disentangled Representation Learning with Vision Transformers（ICML 2026） | — | — | 解耦指标与任务表现应分开解释。 |
| ExPLoRA: Parameter-Efficient Extended Pre-Training to Adapt Vision Transformers under Doma（ICML 2025） | — | — | 可训练参数量不等于总计算开销。 |
| Towards Seamless Adaptation of Pre-trained Models for Visual Place Recognition（ICLR 2024） | — | — | 有监督适配，另有重排开销。 |
| CrIBo: Self-Supervised Learning via Cross-Image Object-Level Bootstrapping（ICLR 2024） | 未验证能否迁移到血涂片。 | 表 2，COCO 预训练 300 轮 ViT-S/16 的 Pascal VOC 线性分割 mIoU，复现 DINO 为 43.9，CrIBo 为 61.0。 | 多物体自然场景的对象匹配有收益，不能据此认定血涂片的对象能被可靠分开。 |
| Current Pathology Foundation Models are unrobust to Medical Center Differences（arXiv 2025） | 未验证能否迁移到血涂片。 | 表 2，Phikon-v2 的中心识别准确率 0.993、癌种识别准确率 0.830，UNI 为 0.956 和 0.713。 | 近邻同类与同中心计数比依赖抽样与基率。两个任务的准确率差无法衡量来源对下游错误的因果贡献。 |
| Learning from Noisy Labels for Long-tailed Data via Optimal Transport（arXiv 2024） | 未验证能否迁移到血涂片。 | 合成长尾 CIFAR，失衡比 100、噪声率 0.5，表 1 最优准确率相对 SFA 在 CIFAR-10 为 81.70 对 75.17，CIFAR-100 为 43.36 对 39.73。 | 不能由合成类别噪声推定医生的缺标机制，也不能把小损失与干净标签等同。 |
| SatDINO: A Deep Dive into Self-Supervised Pretraining for Remote Sensing（arXiv 2025） | 未验证能否迁移到血涂片。 | 表 2，UC Merced 多尺度平均近邻准确率，SatDINO8 为 94.82%，Scale-MAE 为 84.58%。 | §3 的辅助目标从图像预测地面采样距离，推理无需外部距离元数据。没有在血涂片上评测。 |
| Soft Equivariance Regularization for Invariant Self-Supervised Learning（ICLR 2026） | 未验证能否迁移到血涂片。 | 表 2，同为双视图，DINO 与加 SER 的 ImageNet-1k 线性 Top-1 为 67.37% 和 67.63%，ImageNet-Sketch 为 17.13% 和 18.07%。 | 显式几何变换和真实染色变化的语义不同。该研究不构成光度不变性对血细胞有害的证据。 |
| Benchmarking Self-Supervised Learning on Diverse Pathology Datasets（CVPR 2023） | 未验证能否迁移到血涂片。 | 作者按 200 个 ImageNet 等效轮次比较多种自监督方法，线性读出和微调的优胜者不一致。 | 骨干和训练配置有别，等效轮次不保证计算量相同。病理结果仅用来界定类比。 |
| SparseDet: Improving Sparsely Annotated Object Detection with Pseudo-positive Mining（ICCV 2023） | 未验证能否迁移到血涂片。 | 作者把候选区域分成已标、潜在未标和背景，比较五种稀疏划分。摘要给出三档平均增益 2.6、3.9 和 9.6 mAP。 | 人工删框与医生按目标选择性标注存在区别，具体涨幅须注明缺标协议。 |
