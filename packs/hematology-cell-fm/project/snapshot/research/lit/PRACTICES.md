# 惯例与反例

只呈现已保留的提取。书目核验不保证内容正确，引用前核查原表与协议。

## Synergizing Deep Learning and Biological Heuristics for Extreme Long-Tail White Blood Cell Classification

- 来源 WR-027 · 领域版图 · full-text+code · §2–3、算法1、表1–2。train_swin.py、generate_embedding.py、submit.py。
- 惯例 为区分罕见类追加表征与形态核验，表2 逐步比较。
- 反例与边界 §3 称 Swin-T，训练与提交代码均指定 swin_small_patch4_window7_224.ms_in22k_ft_in1k。
- 可比性 [F3] 医学图文预训练特征在集内分类的分步增量。
https://arxiv.org/pdf/2603.16249

## DeepHeme, a high-performance, generalizable deep ensemble for bone marrow morphometry and hematologic diagnosis

- 来源 WR-027 · 相同约束 · full-text · 刊印全文 https://www.researchgate.net/publication/392611802_DeepHeme_a_high-performance_generalizable_deep_ensemble_for_bone_marrow_morphometry_and_hematologic_diagnosis 图2–3、结果及方法 Image library annotation、Snapshot ensemble、Neural network structure, training, and testing。旧版 https://pmc.ncbi.nlm.nih.gov/articles/PMC9979993/ 表2及图3b。
- 惯例 作者为降低集成训练成本采用快照，图3 比较三种投票和多个骨干。
- 反例与边界 图2C 混合人群外测下降更多，嗜碱粒细胞尤甚。扫描仪、染色、疾病谱共同变化。
- 可比性 [F6] 固定模型骨髓跨医院直测，正常队列被混合队列完整包含。
https://www.science.org/doi/10.1126/scitranslmed.adq2162

## A high-resolution large-scale dataset of pathological and normal white blood cells

- 来源 WR-027 · 领域版图 · full-text · 原文 Methods、Data Records、Technical Validation、图3、Code availability，数据 https://doi.org/10.6084/m9.figshare.c.6612970.v1 。
- 惯例 以技术验证核查标签。分类器虽称 detector，但输出九类。
- 反例与边界 Data Records 原始细胞为 5,091，不能无解释地对应 F7 估计约 4,300。
- 可比性 [F13] 核查 F7 的外部数据来源、标签与样本数。
https://www.nature.com/articles/s41597-023-02378-7

## A large dataset of white blood cells containing cell locations and types, along with segmented nuclei and cytoplasm

- 来源 WR-027 · 领域版图 · full-text · 表3、7–9，图6、9，Data cleaning 及 Ground truths
- 惯例 分别测相似及不同成像条件，检验深网和特征基线。
- 反例与边界 表7 Test-B 只有淋巴和中性粒双标，表3 嗜碱只给整细胞。
- 可比性 [C5] Raabin 标注、分区、换设备反例。
https://www.nature.com/articles/s41598-021-04426-x.pdf

## Test-Time Augmentation for Cross-Domain Leukocyte Classification via OOD Filtering and Self-Ensembling

- 来源 WR-027 · 相同约束 · full-text · §§3–4、算法1、表1–4
- 惯例 标准推理、普通增强和过滤增强直接对照。
- 反例与边界 表1 PBC→Raabin DenseNet-121 加权 F1 60.5 降至 58.6，表4 VGG19 有负例。
- 可比性 [C8] 推理时单图增强与目标批适应的界线，双向外测。
https://pmc.ncbi.nlm.nih.gov/articles/PMC12470409/pdf/

## Improving the generalizability of white blood cell classification with few-shot domain adaptation

- 来源 WR-027 · 相同约束 · full-text · 图1、表1–5、附表 C.1、Training strategy
- 惯例 模拟新中心少量标注，表5 和附 C.1 拆分头、整网、转色。
- 反例与边界 附 C.1 的 LISC 和 BCCD 微调不转色更高。
- 可比性 [C9] 目标监督、转色消融和分类版 BCCD。
https://pmc.ncbi.nlm.nih.gov/articles/PMC11648780/pdf/

## A large expert-annotated single-cell peripheral blood dataset for hematological disease diagnostics

- 来源 WR-027 · 领域版图 · full-text · 背景、图1、Methods、Data Records、参考16
- 惯例 供数方列出早期用途，可交叉验证 C4 的匿名库。
- 反例与边界 Methods 仍有同一细胞的不同焦距或裁图。
- 可比性 [C11] MLL23 和 DinoBloom 匿名库的源头证据。
https://www.nature.com/articles/s41597-025-06223-x

## Exhaustive white blood cell extraction and profiling across whole-slide images of blood and bone marrow smears

- 来源 WR-027 · 相同约束 · full-text · v1，2026-10-26，表 1、图 3B、方法第 14–17 页、补表 1–4、补图 4、数据与代码声明。
- 惯例 以点减轻标注工作量，直接对照框转中心与传统斑点法。8 像素一对一匹配，漏检计 FN，逐区域算 F1。
- 反例与边界 补表 1 的外周 AC1→骨髓 Höfener 由 Blob 以 0.80 领先，转到混合 B-ALL 则 Faster 以 0.70 领先。补表 4 的 Matek 每簇 1 枚不及仅源原型。
- 可比性 [D1] 六个有向跨库白细胞点定位，含外周、骨髓及混合域，另有冻结特征的骨髓分类。
https://www.medrxiv.org/content/10.64898/2026.10.23.26366335v1.full.pdf

## Adaptive Stain Normalization for Cross-Domain Medical Histology

- 来源 WR-027 · 相同约束 · full-text+code · 第 7–8 页表 1；官方仓 README、train.py 的 train_model 与 test.py 的 inference 和 main。
- 惯例 作者为缓解染色差异，比较固定模板方法、GAN、可学习标准化与无处理。
- 反例与边界 表 1 的血细胞任务上 StainGAN 更高，Vahadane 比基线更低。无法确认 GAN 是否见过目标图像。
- 可比性 [D4] BCCD 到 BCDD 框测试，可比较作者所报标准化结果，严格协议待核。
https://papers.miccai.org/miccai-2025/paper/4658_paper.pdf

## Rapid multi-species malaria parasite detection using deep learning

- 来源 WR-027 · 领域版图 · full-text · 2026-09-30，表 1–3、7，图 2，Methods 中物镜、聚类及白细胞辅助训练。
- 惯例 为兼顾计算和成像倍率，比较小模型与大模型以及尺度增强。
- 反例与边界 表 2 未检出大小模型显著差异，未证等效。表 3 不改模型时切换倍率明显恶化。
- 可比性 [D8] 红细胞框与计数区别、同视野重拍及 DINOv2 在划分而非部署的用法。
https://www.nature.com/articles/s41746-026-03307-9

## Multicentric data challenge for artificial intelligence-based classification of leukocytes: results from the CytologIA consortium

- 来源 WR-027 · 领域版图 · full-text · 2026-05-15，Results、表 1–2、Methods、Discussion、文献 8。另核官方与前三队 README 及 Health Data Hub 2025-06-04 报告第 255、260–262、269、280–289 页。
- 惯例 作者以两阶段细分相似形态，冠军按内部四折表现调集成。第三名明确使用测试表中每图的真实目标数。
- 反例与边界 论文 Results 提及平衡准确率，三队同期报告说明赛分为 GIoU 与 F1 混合。DinoBloom 上游清单含 AML Matek。
- 可比性 [D9] 获奖团队采用分母、真值数量辅助的局部图分型检测、冠军外部分类。
https://pmc.ncbi.nlm.nih.gov/articles/PMC13433935/

## TransNet–SAM2: A Transformer–Foundation Model Framework for Prompt-Free Segmentation of White Blood Cells in Microscopic Blood Smear Images

- 来源 WR-027 · 相同约束 · full-text · §§2.1–2.3、3.1、3.11、3.13，图2，表3、5、6、8、9
- 惯例 沿用Dice、IoU，表6依次加模块，未只换预训练权重
- 反例与边界 表3列Raabin训练验证，§2.1.2按白细胞面积筛块，表8适用子集不明
- 可比性 [S3] 无人工提示的白细胞二值分割和外测FM线索
https://www.mdpi.com/2075-4418/16/11/1737

## Detection-Guided ROI-Constrained Diffusion for Weakly Supervised White Blood Cell Segmentation: A Retrospective Internal and External Dataset Evaluation

- 来源 WR-027 · 相同约束 · full-text · §§2.2–2.5、2.9–2.10、3.4–3.8，表2、5、6，图4
- 惯例 表5分局部和端到端，表6配对bootstrap
- 反例与边界 表6加入扩散的内部Dice差−0.0075，95%区间−0.0083至−0.0066，仅记录级
- 可比性 [S4] 检测失败对固定外测的影响
https://pmc.ncbi.nlm.nih.gov/articles/PMC13566365/

## RedTell: an AI tool for interpretable analysis of red blood cell morphology

- 来源 WR-027 · 领域版图 · full-text+code · Datasets、Cell segmentation、图2–4，redtell.py、segmentation/segmentation_utils.py、predict.py、train.py、engine.py
- 惯例 按实例分离再算形态特征，直接测试标注数变化
- 反例与边界 图2D少量训练仍漏分，图4 MP-IDB黏连分离失败
- 可比性 [S6] 红细胞实例AP与未重训的定性外测
https://pmc.ncbi.nlm.nih.gov/articles/PMC10250619/

## SegPC-2021: A challenge & dataset on segmentation of Multiple Myeloma plasma cells from microscopic images

- 来源 WR-027 · 领域版图 · abstract-only · Abstract、Highlights
- 惯例 前五采用深度学习，非跨库协议
- 反例与边界 摘要未说明跨中心留出或完整预训练来源
- 可比性 [S7] 骨髓浆细胞比赛，提交分母与终测最佳
https://doi.org/10.1016/j.media.2022.102677

## NuClick: A deep learning framework for interactive segmentation of microscopic images

- 来源 WR-027 · 领域版图 · full-text · §§3、4.1–4.5，表3、8，官方README
- 惯例 表8扰动中心点检验交互敏感性，表3对照多个交互方法
- 反例与边界 §4.1模拟骨髓拥挤，非真实骨髓，§4.3的DQ文字与表数有矛盾
- 可比性 [S10] 白细胞实例真值中心提示的旧基准
https://wrap.warwick.ac.uk/id/eprint/139218/1/WRAP-nuclick-Rajpoot-2020.pdf

## Stain-Standardized Deep Learning Framework for Robust Leukocyte Segmentation Across Heterogeneous Cytological Datasets

- 来源 WR-027 · 相同约束 · full-text+code · §§2.1–2.3，表1、7–8，image_colorization.py、image_colorization_transformer.py、leukocyte_segmentation_module.py、inference脚本
- 惯例 验证准确率选模，表8同时去着色和比较U-Net，表7异协议不排名
- 反例与边界 §2.2及§2.3.2分析LISC选通道，§2.3.1全层可训练与公开脚本冻结不一致
- 可比性 [S13] 常规监督预训练的多目标固定语义分割，核查辅助域信息
https://www.mdpi.com/2078-2489/17/3/262

## Advancing instance segmentation and WBC classification in peripheral blood smear through domain adaptation: A study on PBC and the novel RV-PBS datasets

- 来源 WR-027 · 相同约束 · full-text · §§3–5、表5–6、图14–16、22，仓库README
- 惯例 表5直接比较方向，表6再用目标图适应
- 反例与边界 §5已知两库模型表现后用Xception，上游接触本库，不能认作全程未见
- 可比性 [S14] 八类跨库裁图分类及适应，用于排除误记为跨库分割
https://jimut123.github.io/publications/RV_PBS/rv_pbs_paper.pdf

## One-Prompt to Segment All Medical Images

- 来源 WR-027 · 相同约束 · full-text · §§4.1–4.5，图3–4、7–8，表1，官方README
- 惯例 §4.1–4.5分测用户提示、模拟提示、模板质量和自动模式
- 反例与边界 人工提示模板或逐图理想提示使用目标信息，自动模式也缺模板选择细节
- 可比性 [S15] WBC是留出的新任务，人工模板与自动网格须拆开
https://openaccess.thecvf.com/content/CVPR2024/papers/Wu_One-Prompt_to_Segment_All_Medical_Images_CVPR_2024_paper.pdf

## In Search of Lost Domain Generalization

- 来源 WR-027 · 通用证据 · full-text · §3.1、结果表和 README Model selection criteria
- 惯例 模型选择是算法的一部分，系统更换三种选择规则。
- 反例与边界 §3.1 目标域验证属 oracle，§4 留一源域选模并不总占优。
- 可比性 [G1] 区分模型训练与选择时的目标信息。
https://iclr.cc/virtual/2021/poster/2998

## DINOv2: Learning Robust Visual Features without Supervision

- 来源 WR-027 · 通用证据 · full-text · §3、附 A.3、B.3、表18
- 惯例 冻结减少编码器变化，附录仍做线性分类器网格选择。
- 反例与边界 附 A.3 的相对去重不是所有未来目标库的证明。
- 可比性 [G2] 冻结特征、监督线性头与预训练去重范围。
https://arxiv.org/pdf/2304.07193

## Segment Anything

- 来源 WR-027 · 通用证据 · full-text · 正文 §6.1、图7、补充 E.1 与 E.4 表7
- 惯例 区分真值内部点、模型排序与 oracle 选掩膜。
- 反例与边界 附 E.4 表7 由受监督 ViTDet-H 供框，SAM 掩膜 AP 未超过原检测系统。
- 可比性 [G3] 提示者及真值接触界定。
https://openaccess.thecvf.com/content/ICCV2023/papers/Kirillov_Segment_Anything_ICCV_2023_paper.pdf

## Single Domain Generalization Benchmark: Current State and Challenges

- 来源 WR-027 · 通用证据 · full-text · §4.1–4.3、§5.1
- 惯例 §4.2 直接定义域外绝对分和源减目标。
- 反例与边界 指出按域外平均准确率选检查点会发生泄漏。
- 可比性 [G4] 单源选模、落差和外测分开。
https://link.springer.com/article/10.1007/s11263-026-02985-y

## CoNIC Challenge: Pushing the frontiers of nuclear detection, segmentation, classification and counting

- 来源 WR-027 · 近邻领域 · full-text · 图1、§§2.1.1–2.1.2、评测流程
- 惯例 原文与逐图 PQ 对比，避免稀有类缺席时的定义问题。
- 反例与边界 §2.1.2 指出 mPQ+ 与逐图 mPQ 不同。
- 可比性 [N1] 核实例的一一匹配、按类聚合与中心划分。
https://doi.org/10.1016/j.media.2023.103047

## UniCAS: A foundation model for cervical cytology screening

- 来源 WR-027 · 近邻领域 · full-text · Generalizing to external datasets、图6、方法检测和分割
- 惯例 多层级评价同一表征。
- 反例与边界 方法写区域检测分割训练十万步，不可借整片无微调说明每个头。
- 可比性 [N2] 非血细胞学外部扫描及分层评估。
https://pmc.ncbi.nlm.nih.gov/articles/PMC12866161/

## Robust Fine-Tuning of Zero-Shot Models

- 来源 WR-028 · 相同约束 · full-text+code · 表1，§4，附录D.2，src/wise_ft.py
- 惯例 用零样本权重保持预训练能力，表1直接比较
- 反例与边界 表1全量微调相对无源训练在R和A下降，optimal列不可当直接测试
- 可比性 同CLIP权重下微调或插值
https://arxiv.org/abs/2109.01903

## Learning Transferable Visual Models From Natural Language Supervision

- 来源 WR-028 · 通用证据 · full-text · §2–4，数据重叠分析
- 惯例 用提示构建分类器，§4估计重叠敏感性
- 反例与边界 §4仅9个集合未检出重叠，且近重复检测可能漏检
- 可比性 CLIP来源、无源任务训练与污染核查
https://proceedings.mlr.press/v139/radford21a/radford21a.pdf

## Test-Time Prompt Tuning for Zero-Shot Generalization in Vision-Language Models

- 来源 WR-028 · 相同约束 · full-text · §3–4，表1–2
- 惯例 改善无需额外标记时的预测，原表有未更新对照
- 反例与边界 表1在Sketch上CoCoOp加TPT由48.75降至48.47
- 可比性 单图自适应仍更新参数
https://proceedings.neurips.cc/paper_files/paper/2022/hash/5bf2b802e24106064dc547ae9283bb0c-Abstract-Conference.html

## CLIP the Gap: A Single Domain Generalization Approach for Object Detection

- 来源 WR-028 · 领域版图 · full-text+code · §§3–5、表1、6–7，补充表A.2，train.py 中 build_hooks、do_test
- 惯例 承袭 Single-DGOD mAP50 和训练域选模，表6拆分初始化、分类损失、池化和增强
- 反例与边界 表6文本损失令夜晴由37.0降至36.0。§5提示依赖对偏移的先验
- 可比性 检测任务换初始化与固定 CLIP 加增强，辨别外测收益和落差
https://openaccess.thecvf.com/content/CVPR2023/papers/Vidit_CLIP_the_Gap_A_Single_Domain_Generalization_Approach_for_Object_CVPR_2023_paper.pdf

## Domain generalization across tumor types, laboratories, and species — Insights from the 2022 edition of the Mitosis Domain Generalization Challenge

- 来源 WR-028 · 领域版图 · full-text · §§2.1、2.4–2.6、3、4.1，表1–2、图7、Data availability
- 惯例 采用汇总 TP、FP、FN 的 F1，同时评 AP 和附加免疫组化参照，病例 bootstrap
- 反例与边界 §4.1 领先两队与多源基线逐图差异未达显著，不能视作等效
- 可比性 同届九队全清单，病例重采样区间和多域强基线
https://doi.org/10.1016/j.media.2024.103155

## KongNet: A multi-headed deep learning model for detection and classification of nuclei in histopathology images

- 来源 WR-028 · 领域版图 · full-text+code · §§3.1.5、3.4、3.6、4.5，表7，inference_MIDOG.py 入口及权重清单
- 惯例 中心热图峰值与去重，独立外测，省去额外掩膜制作。赛方记录三模型及测试时增强
- 反例与边界 §4.6 多头消融主要在其他任务，未作本赛道固定数据仅换 FM 对照
- 可比性 核实 MIDOG 2025 检测冠军的非 FM 权重及源选择
https://doi.org/10.1016/j.media.2026.104233

## PASTA: Proportional Amplitude Spectrum Training Augmentation for Syn-to-Real Domain Generalization

- 来源 WR-028 · 相同约束 · full-text · §4–5，表1–6及8、图4，附录A.1表1，仓库Experiments
- 惯例 附表1列学习率、检查点和监督ImageNet初始化。分类另换同一ViT-B/16的DINO自监督初始化。
- 反例与边界 表2 R101检测单PASTA 55.2低于RandAug 57.2，组合59.9。图4目标检测灵敏度分析，增强参数首次选择来源未明。
- 可比性 常规增强与自监督预训练的组合证据，分类结果不能替代密集预测。
https://openaccess.thecvf.com/content/ICCV2023/papers/Chattopadhyay_PASTA_Proportional_Amplitude_Spectrum_Training_Augmentation_for_Syn-to-Real_Domain_Generalization_ICCV_2023_paper.pdf

## Stronger, Fewer, & Superior: Harnessing Vision Foundation Models for Domain Generalized Semantic Segmentation

- 来源 WR-028 · 相同约束 · full-text+code · §4.1–4.3，表1–9、图4，README与configs/dinov2_citys2acdc/rein_dinov2_mask2former_512x512_bs1x4.py的train_cfg及default_hooks
- 惯例 表2比较冻结、全调、Rein。§4.3图4和表9按外测消融选长度100和秩16。
- 反例与边界 表2 CLIP全调均值51.1比冻结52.4低，MAE在BDD的Rein不及全调。表3高斯噪声6.2低于HGFormer的27.2。
- 可比性 固定骨干分别改变训练方式，同时核非FM骨干，外测参与超参数选择。
https://openaccess.thecvf.com/content/CVPR2024/papers/Wei_Stronger_Fewer__Superior_Harnessing_Vision_Foundation_Models_for_Domain_CVPR_2024_paper.pdf

## Rein++: Efficient Generalization and Adaptation for Semantic Segmentation With Vision Foundation Models

- 来源 WR-028 · 相同约束 · full-text · 公开稿§V、§VI-A3/A10–11/B，表II–IV及VIII–XI。PubMed 41950134核期刊，仓库2026-10-30公告
- 惯例 表III比较冻结、全调、Rein-G。表IX–XI拆开适应及SAM版本。§VI-A10–11仍有按性能选择超参。
- 反例与边界 表III以Cityscapes为源测ACDC、BDD、Mapillary时，EVA02-L全调平均69.0高于Rein-G的67.5。不能泛称适配器总是胜出。
- 可比性 S3团队新增无监督适应分支，可以在同一研究内区分使用无标签目标训练的增量。非独立复验。
https://arxiv.org/abs/2508.01667

## EDAPS: Enhanced Domain-Adaptive Panoptic Segmentation

- 来源 WR-028 · 相同约束 · full-text · §4，表1、6、8
- 惯例 表8同网依次增加训练组件，三种子
- 反例与边界 表8全配方全景更优但实例mAP低于只加自训练与平均教师
- 可比性 全景模型中单独报告的实例mAP和语义mIoU
https://openaccess.thecvf.com/content/ICCV2023/papers/Saha_EDAPS_Enhanced_Domain-Adaptive_Panoptic_Segmentation_ICCV_2023_paper.pdf

## A Multi-Organ Nucleus Segmentation Challenge

- 来源 WR-028 · 领域版图 · full-text · Dataset and Competition Rules，表II–III，Summary of Segmentation Techniques
- 惯例 以分实例的AJI惩罚合并、拆分与背景误检
- 反例与边界 作者对前五名事后集成，未作为独立盲测方案
- 可比性 2018年病理实例分割队伍分母与旧称generalized nucleus segmentation
https://pmc.ncbi.nlm.nih.gov/articles/PMC10439521/

## A foundation model for generalizable disease detection from retinal images

- 来源 WR-028 · 近邻领域 · full-text · Results 眼病诊断，图 2，Methods 的 Image preprocessing、Adaptation to downstream tasks、Evaluation and statistical analysis。
- 惯例 作者直接比较 ImageNet 监督、ImageNet 自监督、仅视网膜自监督与两阶段预训练。
- 反例与边界 图 2a、b 显示内外差距，正文的 IDRiD 两处均值和区间完全相同，补表未核。
- 可比性 眼底自监督预训练后单源微调的直接外测，不能和冻结二分类跨文相减。
https://www.nature.com/articles/s41586-023-06555-x

## OCELOT 2023: Cell detection from cell–tissue interaction challenge

- 来源 WR-028 · 近邻领域 · full-text · §§2.2–2.4、3.1–3.5，表 3–4。
- 惯例 表 3 逐队列权重及策略，前五中一个 SAM，三个 ImageNet，一个 N/A。
- 反例与边界 表 4 常规 ImageNet SegFormer 队在平均 F1 只低 .23 点，不能归因或判等效。
- 可比性 点检测的可核参赛样本，不能充当跨库框检测。
https://arxiv.org/abs/2509.09153

## Impact of tissue staining and scanner variation on the performance of pathology foundation models: a study of sarcomas and their mimics

- 来源 WR-028 · 近邻领域 · full-text · 表 1，图 1–5，统计和队列说明，Results。
- 惯例 作者用同标本控制扫描条件，测试染色和训练数据多样性。
- 反例与边界 图 3 加入 C4 后部分模型 C1 下降；图 5 不同模型对设备变化反应不同。
- 可比性 同片重扫、跨机构染色、目标标签混训三个条件能分开看。
https://pmc.ncbi.nlm.nih.gov/articles/PMC12932120/

## Measuring Robustness to Natural Distribution Shifts in Image Classification

- 来源 WR-028 · 通用证据 · full-text · §2–4，图1–3
- 惯例 控制起点，另报告外测绝对变化
- 反例与边界 §4合成扰动稳健性难以保证自然偏移稳健性
- 可比性 有效稳健性的旧称与基线
https://proceedings.neurips.cc/paper_files/paper/2020/hash/d8330f857a17c53d217014ee776bfd50-Abstract.html

## Is Large-scale Pretraining the Secret to Good Domain Generalization?

- 来源 WR-028 · 通用证据 · full-text · §3–5，ICLR版表1及附录C
- 惯例 沿用源训练基线与正则方法，依据原实现推荐超参
- 反例与边界 §5低对齐子集MIRO加参数平均57.2、CLIPood 57.1，未做等效检验
- 可比性 区分测试样本与预训练的对齐程度和真实泄漏
https://iclr.cc/virtual/2025/poster/27866

## What Do We Learn from a Large-Scale Study of Pre-Trained Visual Representations in Sim and Real Environments?

- 来源 WR-035 · 相同约束 · full-text · WR-035 P52，网页端正文选读，公开稿 §III–IV、表 I、图 3–4，以 2024 IEEE ICRA 论文集目录核题名及作者，IEEE 落地页验证受限。另核 IEEE ICRA 会议录在 Crossref 的 DOI 元数据
- 惯例 直接比较旧基准、对齐仿真和硬件成功率
- 反例与边界 图 4 实机训练与直接迁移仿真策略结果不同
- 可比性 P52 D P51 多名作者共同延伸，直接测 P50 与 P51
https://doi.org/10.1109/icra57147.2024.10610218

## Masked Autoencoders Are Scalable Vision Learners

- 来源 WR-035 · 相同约束 · full-text+code · WR-035 P01，网页端记录。选读§4、图5/9、表1–3、脚注2，main 的 models_mae.py 中 forward_encoder 与 forward_decoder
- 惯例 直接检验占位符、离散目标及线性评测
- 反例与边界 P18 平均排序仍支持线性筛选，P10 冻结对应不占优
- 可比性 P01 A/B 掩码基线，直接对照 MoCo v3、BEiT，P03 借思想
https://openaccess.thecvf.com/content/CVPR2022/html/He_Masked_Autoencoders_Are_Scalable_Vision_Learners_CVPR_2022_paper.html

## What Do Self-Supervised Vision Transformers Learn?

- 来源 WR-035 · 通用证据 · full-text · WR-035 P02，网页端记录。选读 OpenReview 正式 PDF 图1–7、10–12、附表A.1及参考文献
- 惯例 直接检查分类、稠密表现和中间层，部分沿用已发结果
- 反例与边界 P10 冻结 DAVIS 最佳层下对比法可领先 MAE，P18 架构混杂
- 可比性 P02 A/B 独立分析多种自监督目标，未见承接 P06
https://iclr.cc/virtual/2023/poster/11292

## Siamese Masked Autoencoders

- 来源 WR-035 · 近邻领域 · full-text · WR-035 P03，网页端记录。选读§4.1–4.3、表1–3、图6
- 惯例 检验对称遮挡及联帧编码，使用队列和空间邻域
- 反例与边界 表1 ViT-S/16 DINO 已达61.8，P04 新增历史的收益依任务变化
- 可比性 P03 A/D 沿用 P01 重建思想，P04 直接复刻单源帧条件
https://proceedings.neurips.cc/paper_files/paper/2023/hash/7ffb9f1b57628932518505b532301603-Abstract-Conference.html

## Recurrent Video Masked Autoencoders

- 来源 WR-035 · 近邻领域 · full-text · WR-035 P04，网页端记录。选读CVPR §4、表2–3、图4，arXiv v1 附表4及读出协议
- 惯例 表3a复刻一源帧，表3b同层数和参数比自注意力
- 反例与边界 表2 VIP 小模型35.9低于 P03 的37.3，P08 蒸馏小模型39.4
- 可比性 P04 A/D 外部团队沿 P03 复刻，新增多源帧
https://openaccess.thecvf.com/content/CVPR2026/html/Zoran_Recurrent_Video_Masked_Autoencoders_CVPR_2026_paper.html

## Emerging Properties in Self-Supervised Vision Transformers

- 来源 WR-035 · 领域版图 · full-text · WR-035 P05，网页端记录。选读图1–2、§4–5、表2/5/7
- 惯例 与 SwAV、BYOL、MoCo 等配方比较并移除动量等成分
- 反例与边界 P06 局部检验，P10 对应任务可由 MoCo v3 领先
- 可比性 P05 A/B 直接比较 P11，成为 P06、P07 的目标起点
https://openaccess.thecvf.com/content/ICCV2021/html/Caron_Emerging_Properties_in_Self-Supervised_Vision_Transformers_ICCV_2021_paper.html

## Patch-Level Representation Learning for Self-Supervised Vision Transformers

- 来源 WR-035 · 领域版图 · full-text+code · WR-035 P06，网页端记录。选读图1、表1–4/6、补充A–E，官方 README 的预训练命令及权重表
- 惯例 比较全图候选、平均池化及零权重
- 反例与边界 补表1 UPerNet 160k 后 ADE 差距缩为0.9点，未独立控制头和步数
- 可比性 P06 A/B 将 P05 整图目标扩展到邻域，外部重训
https://openaccess.thecvf.com/content/CVPR2022/html/Yun_Patch-Level_Representation_Learning_for_Self-Supervised_Vision_Transformers_CVPR_2022_paper.html

## iBOT: Image BERT Pre-Training with Online Tokenizer

- 来源 WR-035 · 领域版图 · full-text · WR-035 P07，网页端记录。选读图2–3、表1、页8–9及附表10，题名按官方仓库文本去装饰图符
- 惯例 直接检验离线教师和去整图项
- 反例与边界 P01 像素也能微调成功，P08 表3检索不随局部项受益
- 可比性 P07 A 沿用 P05 自蒸馏，P08 直接吸收局部损失
https://iclr.cc/virtual/2022/poster/6156

## Teaching Matters: Investigating the Role of Supervision in Vision Transformers

- 来源 WR-035 · 通用证据 · full-text · WR-035 P10，网页端记录。选读§4–6、表1、图9–10、补表4–5
- 惯例 直接对照最后层和遍历层峰值
- 反例与边界 P05 在 DAVIS 最佳层仍为12，不能一律前移
- 可比性 P10 A/B 独立逐层复评 P01、P05 等，无需新底座
https://openaccess.thecvf.com/content/CVPR2023/html/Walmer_Teaching_Matters_Investigating_the_Role_of_Supervision_in_Vision_Transformers_CVPR_2023_paper.html

## Unsupervised Learning of Visual Features by Contrasting Cluster Assignments

- 来源 WR-035 · 领域版图 · full-text+code · WR-035 P11，网页端记录。选读§3–5、图3、表3、附C表8–9，main_swav.py 的 train 和 distributed_sinkhorn
- 惯例 同增强尝试对齐 SimCLR、DeepCluster-v2，检验有无多裁剪
- 反例与边界 补表9 固定随机原型73.1%，学习73.9%，P12 长尾反转
- 可比性 P11 A 在线聚类起点，P12、P13 各自改约束和权重
https://proceedings.neurips.cc/paper/2020/hash/70feb62b69f16e0238f741fab228fec2-Abstract.html

## The Hidden Uniform Cluster Prior in Self-Supervised Learning

- 来源 WR-035 · 通用证据 · full-text · WR-035 P12，网页端记录。选读命题4、§5图3和表3、附D.2、J表5，临近叙述误写表6
- 惯例 命题4 说明约束聚类联系，附录 J 改分配边际
- 反例与边界 同下游换预训练源即反向，iNat18 预训后距离分类也变差
- 可比性 P12 A 与 P11 有共作者，直接重训 SwAV，另有 PMSN
https://iclr.cc/virtual/2023/poster/11302

## Improving Self-supervised Learning with Automated Unsupervised Outlier Arbitration

- 来源 WR-035 · 领域版图 · full-text · WR-035 P13，网页端记录。选读图1、§4表1–6及第9页训练时间
- 惯例 重跑同批量同视图基线，对比加权与其他损失
- 反例与边界 表5 连最高权重的增强组也易与干净图分开，未验证语义真值
- 可比性 P13 A 外部按 P11 代码复现，扩到 MoCo v2、BYOL
https://proceedings.neurips.cc/paper/2021/hash/e8855b3528cb03d1def9803220bd3cb9-Abstract.html

## Dense Contrastive Learning for Self-Supervised Visual Pre-Training

- 来源 WR-035 · 近邻领域 · full-text · WR-035 P14，网页端记录。选读§3.1–3.4、表1、3–5、8
- 惯例 调强 COCO 基线学习率，两方法同机计时，换随机匹配
- 反例与边界 表5 随机也有56.0 AP，表4 稠密权重过大损害分类
- 可比性 P14 A/B 基于 MoCo v2 配方重训，P06 拿公开权重对照
https://openaccess.thecvf.com/content/CVPR2021/html/Wang_Dense_Contrastive_Learning_for_Self-Supervised_Visual_Pre-Training_CVPR_2021_paper.html

## Scaling Laws for Data Filtering-- Data Curation cannot be Compute Agnostic

- 来源 WR-035 · 相同约束 · full-text · WR-035 P16，网页端记录。选读§3–4、图2–5及附图8、11
- 惯例 直接重跑 LAION 规则与全池，另比较 T-MARS
- 反例与边界 低预算仍宜严格过滤，P15 跨档结果未被同协议推翻
- 可比性 P16 A 外部复用 P15 medium 池，改变采样总量
https://openaccess.thecvf.com/content/CVPR2024/html/Goyal_Scaling_Laws_for_Data_Filtering--_Data_Curation_cannot_be_Compute_CVPR_2024_paper.html

## Scaling Language-Free Visual Representation Learning

- 来源 WR-035 · 相同约束 · full-text · WR-035 P17，网页端记录。选读§2–4、图3–4、7、表1–2
- 惯例 固定7B看曝光次数，另变分辨率和过滤
- 反例与边界 图4 视觉中心任务约2B后趋平，语言信息仍参与下游
- 可比性 P17 A/C 同机构扩展 P08 思想，P09 引其规模讨论
https://openaccess.thecvf.com/content/ICCV2025/html/Fan_Scaling_Language-Free_Visual_Representation_Learning_ICCV_2025_paper.html

## A Closer Look at Benchmarking Self-supervised Pre-training with Image Classification

- 来源 WR-035 · 通用证据 · full-text · WR-035 P18，网页端记录。选读§3、§4图2、5及代码可用性声明
- 惯例 直接检验代理指标，另比同方法 RN50 与 ViT-B/16
- 反例与边界 P01 图9 单个同架构模型对仍可反转
- 可比性 P18 A/B 外部统计复评 P01、P05 等
https://link.springer.com/article/10.1007/s11263-025-02402-w

## FastDINOv2: Frequency Based Curriculum Learning Improves Robustness and Training Speed

- 来源 WR-035 · 相同约束 · full-text · WR-035 P19，网页端记录。选读表1–2、6–7、§4与 checklist 误差条答复
- 惯例 同200轮基线计时，分阶段给单卡峰值
- 反例与边界 全尺寸仍33.5GB，干净准确率降低，IN100 表2与§4.2轮次不一致
- 可比性 P19 A 外部按 P08 配方复训小规模模型
https://proceedings.neurips.cc/paper_files/paper/2025/hash/30ef7106aa507365d26fa42c5b7143c3-Abstract-Conference.html

## Vision Transformers Need Registers

- 来源 WR-035 · 领域版图 · full-text+code · WR-035 P21，网页端记录。正文选读 §2–3，图3–8，表1–3，附录图12–15、表5。dinov2/models/vision_transformer.py 225–250。WR-043 核图 3–4。
- 惯例 查层、训练时刻与任务，再看非异常对照
- 反例与边界 同表 OpenCLIP 三列下降，P22 不另训可恢复大部
- 可比性 P21 A B 与 P08 有作者重叠，借 P20 流程实测干预
https://proceedings.iclr.cc/paper_files/paper/2024/hash/0b408293619f725fd30162af057e531a-Abstract-Conference.html

## Vision Transformers Don't Need Trained Registers

- 来源 WR-035 · 相同约束 · full-text+code · WR-035 P22，网页端记录。选读 §3–5、算法1–2、表2–5、13、图30–31。shared/hook_fn.py 13–25 和 utils.py 120–123
- 惯例 同底座原始和编辑直接对照，另训寄存器为不同权重
- 反例与边界 表5 OpenCLIP 改变很小，P25 限定置零解释
- 可比性 P22 B C 外部团队直接干预 P21 所述现象，复用公开权重
https://proceedings.neurips.cc/paper_files/paper/2025/hash/51bae6441380c4c4cab87f430be89ac2-Abstract-Conference.html

## Vision Transformers Need More Than Registers

- 来源 WR-035 · 通用证据 · full-text+code · WR-035 P23，网页端记录。选读 §4–6、表1–3、7–9、图3–4。visualization/evaluate_patch_hit.py 18–68、README 聚合示例
- 惯例 表1 直接列无和有寄存器，不是 P22 干预复跑
- 反例与边界 表2 缩小窗口提高 PiB 但分类损失，表9 选7可缓解
- 可比性 P23 A B 独立追问 P21 的充分性，另建框内命中评价
https://openaccess.thecvf.com/content/CVPR2026/html/Shi_Vision_Transformers_Need_More_Than_Registers_CVPR_2026_paper.html

## Denoising Vision Transformers

- 来源 WR-035 · 近邻领域 · full-text · WR-035 P24，网页端记录。选读 图2–3、§5 表1–6，补充 A/B、表S1–S3、图S8。WR-043 本地核对。ECCV 正文选读，图 1，表 2–4。
- 惯例 用位置嵌入输入和另训无位置模型作对照
- 反例与边界 表2 DeiT-III 深度 δ1 72.16→71.36。附表S2 只加位置均值也不升
- 可比性 P24 B C 与 P21 平行，表2、4 实测有和无寄存器底座
https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/11504_ECCV_2024_paper.php

## When and why vision-language models behave like bags-of-words, and what to do about it?

- 来源 WR-035 · 领域版图 · full-text · WR-035 P26，网页端记录。选读 §2–4、图1–3、附表3，按正式 PDF 首页
- 惯例 同时做普通微调以拆出数据适应
- 反例与边界 P27 表5、P30 表2，换题与方向优势可缩小或反向
- 可比性 P26 B C 使用 P34，P27、P29 与 P30 检验其评测与更新
https://iclr.cc/virtual/2023/poster/10875

## Dense and Aligned Captions (DAC) Promote Compositional Reasoning in VL Models

- 来源 WR-035 · 近邻领域 · full-text · WR-035 P28，网页端记录。选读 §3.7、表1、2、4–5
- 惯例 与 CLIP 和 NegClip 等比较，表4分项消融
- 反例与边界 P29 表1 原题优势在加同义句后显著缩小，交换类仍有效
- 可比性 P28 B C 复用 P34，P29 的直接复评对象
https://proceedings.nips.cc/paper_files/paper/2023/hash/efe406d6d2674d176cdcd958ce605d17-Abstract-Conference.html

## The Hard Positive Truth about Vision-Language Compositionality

- 来源 WR-035 · 相同约束 · full-text · WR-035 P29，网页端记录。选读 §2–4、图2、表1–3，补充表4–7
- 惯例 直接重算旧指标与加题指标，另测标准零样本与检索
- 反例与边界 表1 SWAP 中 DAC-LLM 仍强，补表7 普通 COCO 微调常规检索更好
- 可比性 P29 B C 与 P27 部分同作者，重评 P26、P28
https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/2149_ECCV_2024_paper.php

## BREPS: Bounding-Box Robustness Evaluation of Promptable Segmentation

- 来源 WR-035 · 相同约束 · full-text+code · WR-035 P33，网页端记录。选读 §3–4 表1–3、图3、5，evaluate_model_user.py 第338、444、564行。AAAI卷40第10期 Computer Vision VII
- 惯例 同对象多用户与传统理想提示直接比较
- 反例与边界 表3 更好的非紧框存在，SAM2.1 同样有方差
- 可比性 P33 B F 外部团队直接测 P32 和更新系列对画框者的敏感性
https://ojs.aaai.org/index.php/AAAI/article/view/37757

## Activation Quantization of Vision Encoders Needs Prefixing Registers

- 来源 WR-035 · 近邻领域 · full-text · WR-035 P36，网页端记录。ECCV 录用清单与正式章。选读作者 v5 §3–4 图3 表2、6、8，附表13–15、17
- 惯例 逐层量化看分类，另做单独数值范围对照
- 反例与边界 附表15 分开量化亦有效，表2 强八位底座未增益
- 可比性 P36 B、C 引用 P21、P22，独立检验低精度代价
https://link.springer.com/chapter/10.1007/978-3-032-37520-9_2

## Fine-Tuning can Distort Pretrained Features and Underperform Out-of-Distribution

- 来源 WR-035 · 相同约束 · full-text · WR-035 P37，网页端记录。选读 §3–4、附 B.2、表 4，另核官方 README 的 Living-17 启动与汇总示例
- 惯例 微调具备更强拟合能力，直接测训练域外代价
- 反例与边界 弱 MoCo-v1 在新子类 FT/LP 71/66，P38 表 4 反转
- 可比性 P37 C 起点，直接比较同一预训练权重的更新方式，P38 外部复评
https://iclr.cc/virtual/2022/poster/5945

## Lipsum-FT: Robust Fine-Tuning of Zero-Shot Models Using Random Text Guidance

- 来源 WR-035 · 通用证据 · full-text · WR-035 P38，网页端记录。选读 §4.1、式 7–8、表 1 和 11、附录 B.1 表 4 与图 11–12，另对 OpenReview 版
- 惯例 重测微调前后欧氏位移及相同日程的 LP-FT
- 反例与边界 表 4b 不更新的零样本 B/16 偏移均值 59.3 高于三种头微调
- 可比性 P38 C 独立检验 P37 位移解释和分类头初始化
https://proceedings.iclr.cc/paper_files/paper/2024/hash/5a6e712ca15732a17039f428a4816809-Abstract-Conference.html

## Proxy-FDA: Proxy-based Feature Distribution Alignment for Fine-tuning Vision Foundation Models without Forgetting

- 来源 WR-035 · 相同约束 · full-text · WR-035 P39，网页端记录。选读 §3–4、表 1、图 3、附表 5，PMLR 原文及正式镜像
- 惯例 同表测全量微调、LP-FT 和点对点约束
- 反例与边界 附表 5 只约束邻域时 DINOv2 已有 +0.68 点，额外生成作用小
- 可比性 P39 C 直接比 P37 的策略，以其他任务可重新读出性测遗忘
https://proceedings.mlr.press/v267/huang25ac.html

## Harnessing Vision Foundation Models for High-Performance, Training-Free Open Vocabulary Segmentation

- 来源 WR-035 · 近邻领域 · full-text · WR-035 P40，网页端记录。选读表 1、3–5 与实现设置，CVF 正式论文 PDF
- 惯例 实测 ProxyCLIP 分辨率扫描及 MaskCLIP 上同相关性对照
- 反例与边界 表 5 VOC21 只给预测掩码 58.3，低于无精修 64.5
- 可比性 P40 C 直接复用 CLIP、DINO、SAM，P41 平行复查相邻问题
https://openaccess.thecvf.com/content/ICCV2025/papers/Shi_Harnessing_Vision_Foundation_Models_for_High-Performance_Training-Free_Open_Vocabulary_Segmentation_ICCV_2025_paper.pdf

## Looking Beyond the Window: Global-Local Aligned CLIP for Training-free Open-Vocabulary Semantic Segmentation

- 来源 WR-035 · 近邻领域 · full-text · WR-035 P41，网页端记录。选读 §4.2、§5.1、表 1–2、局限，CVF 正式论文 PDF
- 惯例 直接比较窗内注意力与扩展方案
- 反例与边界 表 1 允许库别调参 CASS 44.4，高于默认方案 44.0
- 可比性 P41 C 与 P40 共享 ProxyCLIP 起点，未核到直接重跑 P40
https://openaccess.thecvf.com/content/CVPR2026/html/Lee_Looking_Beyond_the_Window_Global-Local_Aligned_CLIP_for_Training-free_Open-Vocabulary_CVPR_2026_paper.html

## AM-RADIO: Agglomerative Vision Foundation Model Reduce All Domains Into One

- 来源 WR-035 · 领域版图 · full-text · WR-035 P42，网页端记录。选读 §4、表 1、3、7、图 4，CVF 正式论文 PDF
- 惯例 表 3 分开局部教师，图 4 检查分辨率
- 反例与边界 P43 图 2 检查零样本损失，P42 表 3 零样本未同步改善
- 可比性 P42 C 以 CLIP、DINOv2、SAM 为教师，P43 同团队追问
https://openaccess.thecvf.com/content/CVPR2024/papers/Ranzinger_AM-RADIO_Agglomerative_Vision_Foundation_Model_Reduce_All_Domains_Into_One_CVPR_2024_paper.pdf

## RADIOv2.5: Improved Baselines for Agglomerative Vision Foundation Models

- 来源 WR-035 · 相同约束 · full-text · WR-035 P43，网页端记录。选读 §2.2、§3–4、图 2–5、表 1–2，CVF 正式论文 PDF
- 惯例 以 ViT-L 重建 ViT-H 原配方，检验切图替代
- 反例与边界 表 1 B→C DocVQA 提升但 SAM COCO 75.49→74.19
- 可比性 P43 C P42 同团队重建旧配方，另比较引入 SigLIP 的组合
https://openaccess.thecvf.com/content/CVPR2025/html/Heinrich_RADIOv2.5_Improved_Baselines_for_Agglomerative_Vision_Foundation_Models_CVPR_2025_paper.html

## TIES-Merging: Resolving Interference When Merging Models

- 来源 WR-035 · 通用证据 · full-text · WR-035 P44，网页端记录。选读方法及表 1、3，视觉全调与同任务多检查点
- 惯例 比较直接平均、任务算术、联合训练，另在语言同任务试集成
- 反例与边界 表 3 WNLI 任务算术 59.2、本文 58.8
- 可比性 P44 C 以共享 CLIP 底座独立微调后的参数为输入，权重合并路线
https://proceedings.neurips.cc/paper_files/paper/2023/hash/1644c9af28ab7916874f6fd6228a9bcf-Abstract-Conference.html

## TRACER: Persistent Regularization for Robust Multimodal Finetuning

- 来源 WR-035 · 通用证据 · full-text · WR-035 P45，网页端记录。PMLR 题录，公开稿选读 §5.2 表 1–4、附 E.3
- 惯例 直接比微调、LP-FT、静态蒸馏与多种约束
- 反例与边界 P38 附录表 4b 的 LP 头排序不同，日程与头设置未完全对齐
- 可比性 P45 C 独立表列 P37 与 P38，并对比静态与动态教师
https://proceedings.mlr.press/v306/asadollahzadeh26a.html

## Faster Parameter-Efficient Tuning with Token Redundancy Reduction

- 来源 WR-035 · 相同约束 · full-text · WR-035 P46，网页端记录。选读 §4–5 表1–4 及补表6
- 惯例 直接比较线性、全调和多种适配器
- 反例与边界 表3 简单二分匹配得到近同速度，取消梯度阻断损失更大
- 可比性 P46 C 平行复用研究，直接测可调量与实际耗时，与 P36 的部署开销互补
https://openaccess.thecvf.com/content/CVPR2025/papers/Kim_Faster_Parameter-Efficient_Tuning_with_Token_Redundancy_Reduction_CVPR_2025_paper.pdf

## CROMA: Remote Sensing Representations with Contrastive Radar-Optical Masked Autoencoders

- 来源 WR-035 · 领域版图 · full-text+code · WR-035 P47，网页端记录。选读 §4 表 3–4、附录，main 的 use_croma.py 中 PretrainedCROMA 的 modality 和 forward 返回，以及 pretrain_croma.py 两路重建和 logits 计算
- 惯例 与仅光学输入和上一代专用模型比较
- 反例与边界 P48 表 A3 作物分割反转
- 可比性 P47 D 直接测 SatMAE，P48 外部评测其光学、雷达与联合输出
https://proceedings.neurips.cc/paper_files/paper/2023/hash/11822e84689e631615199db3b75cd0e4-Abstract-Conference.html

## R3M: A Universal Visual Representation for Robot Manipulation

- 来源 WR-035 · 领域版图 · full-text · WR-035 P50，网页端记录。选读行为克隆协议、图 4–5、表 1–2，CoRL 2022 届按 PMLR 205 正式出版 2023 记年
- 惯例 与同视频源 MoCo 比，对每个策略周期评估取优
- 反例与边界 P51 跨任务均值超越，P60 基于模型的强化学习有从头训反例
- 可比性 P50 D P51、P52、P60 直接评测的前代视觉权重
https://proceedings.mlr.press/v205/nair23a.html

## Where are we in the search for an Artificial Visual Cortex for Embodied Intelligence?

- 来源 WR-035 · 领域版图 · full-text · WR-035 P51，网页端记录。选读 §4–6、表 2–4、图 4、附录训练说明
- 惯例 在同一基准比现成编码器、从头训练、不同数据组合
- 反例与边界 图 4 R3M 在三个任务组胜，P52 实机排序再变
- 可比性 P51 D 直接比 P50，P52 作者有重合，P60 外部检验
https://proceedings.neurips.cc/paper_files/paper/2023/hash/022ca1bed6b574b962c48a2856eb207b-Abstract.html

## 3D-MVP: 3D Multiview Pretraining for Manipulation

- 来源 WR-035 · 近邻领域 · full-text · WR-035 P53，网页端记录。选读 §4、表 1–2，CVF 正式论文 PDF
- 惯例 同架构去预训练及只换预训练资料
- 反例与边界 表 2 用任务本身资料预训练已有 67.5%，无直接二维强基线
- 可比性 P53 D 沿用 RVT 网络，多视角预训练，并行路线
https://openaccess.thecvf.com/content/CVPR2025/papers/Qian_3D-MVP_3D_Multiview_Pretraining_for_Manipulation_CVPR_2025_paper.pdf

## SciVid: Cross-Domain Evaluation of Video Models in Scientific Applications

- 来源 WR-035 · 近邻领域 · full-text · WR-035 P54，网页端记录。选读 §3–5、图 3、表 1、2、5，CVF 正式论文 PDF
- 惯例 保留同一任务监督与缩图对照
- 反例与边界 图 3 Digital Typhoon 乱序变化在噪声内，表 5 缩图在 STIR 强于 DINOv2-L
- 可比性 P54 D 外部测 VideoMAE、V-JEPA、图像编码器和简单缩图
https://openaccess.thecvf.com/content/ICCV2025/html/Hasson_SciVid_Cross-Domain_Evaluation_of_Video_Models_in_Scientific_Applications_ICCV_2025_paper.html

## SubspaceAD: Training-Free Few-Shot Anomaly Detection via Subspace Modeling

- 来源 WR-035 · 通用证据 · full-text · WR-035 P56，网页端记录。选读 §3–4、表 1–3、附录 A、B、D、G 表 5、7、10、11，CVF 正式论文及补充 PDF
- 惯例 表 1 对 P55，补表单独强制旋转原本豁免的晶体管
- 反例与边界 补表 7 换 DINOv3-7B 在 672 单参照 VisA 未见优势
- 可比性 P56 D P55 的外部参照与同向异常复核
https://openaccess.thecvf.com/content/CVPR2026/html/Lendering_SubspaceAD_Training-Free_Few-Shot_Anomaly_Detection_via_Subspace_Modeling_CVPR_2026_paper.html

## Specialized Foundation Models Struggle to Beat Supervised Baselines

- 来源 WR-035 · 通用证据 · full-text · WR-035 P59，网页端记录。选读 §4.2、§5、表 2、18、19
- 惯例 传统 CNN 直接用与优化后结论不同
- 反例与边界 表 19 20% 时 DOFA-L 比监督流程高 74.26 对 71.49
- 可比性 P59 D 直接重测 P47、SatMAE、DOFA 等并提高监督基线调参力度
https://proceedings.iclr.cc/paper_files/paper/2025/hash/ffa1301939cc707d6e986e6c4124340b-Abstract-Conference.html

## The Surprising Ineffectiveness of Pre-Trained Visual Representations for Model-Based Reinforcement Learning

- 来源 WR-035 · 通用证据 · full-text · WR-035 P60，网页端记录。选读图 1–4、实验协议与附录 A.1，NeurIPS 正式 PDF
- 惯例 直接比冻结策略，DMC 上限于特定算法和采样量
- 反例与边界 图 4 VC-1 是跨环境仍较强的例外，P52 的少演示实机协议不同
- 可比性 P60 D 独立测 P50、P51 与通用权重，改变为基于模型的强化学习
https://proceedings.neurips.cc/paper_files/paper/2024/hash/39b1126cdba0a37986fa14f568471ae8-Abstract-Conference.html

## MuViT: Multi-Resolution Vision Transformers for Learning Across Scales in Microscopy

- 来源 WR-035 · 近邻领域 · full-text+code · WR-035 P71，网页端记录。CVF 主会正文选读 §4、表 1–5，代码库 README 的 bbox 和 compute_features()
- 惯例 保持双输入故意改错坐标，另比较同头单尺度
- 反例与边界 表 1 细尺度重建对错误坐标的敏感性较低，表 5 HIPT 无本集预训练
- 可比性 P71 E 与 P69 平行，沿用 MAE 训练思想，直接干预跨尺度坐标
https://openaccess.thecvf.com/content/CVPR2026/html/Mantes_MuViT_Multi-Resolution_Vision_Transformers_for_Learning_Across_Scales_in_Microscopy_CVPR_2026_paper.html

## Intervention-Aware Multiscale Representation Learning from Imaging Phenomics and Perturbation Transcriptomics

- 来源 WR-035 · 领域版图 · full-text · WR-035 P72，网页端记录。CVF 正文选读 §4.1–4.5、图 3、表 2–4。首页脚注链接的 README 指向 ICCV 2025 另文
- 惯例 400 轮，验证 kNN 选模，比较直接对齐和教师是否经适配
- 反例与边界 表 3 RxRx3 ViT 直接药物对齐 AP .252 低于 DINO .300，而表 2 单样本迁移方向相反
- 可比性 P72 E 与 P64 平行，比较 DINO、MAE 及引入额外监督的路线
https://openaccess.thecvf.com/content/CVPR2026/html/Chen_Intervention-Aware_Multiscale_Representation_Learning_from_Imaging_Phenomics_and_Perturbation_Transcriptomics_CVPR_2026_paper.html

## Making the Most of Text Semantics to Improve Biomedical Vision–Language Processing

- 来源 WR-035 · 领域版图 · full-text · WR-035 P77，网页端记录。ECVA 正式正文选读 §2.2、§3、§4 数据与表 4–5。仓库首页仅核入口
- 惯例 即使全局训练也能由短语与局部特征相似度定位
- 反例与边界 P78 表 6 对比度升而重合下降，未列局部加强版
- 可比性 P77 F BioViL 发布并创建 MS-CXR，P78 比较其全局版
https://www.ecva.net/papers/eccv_2022/papers_ECCV/html/1557_ECCV_2022_paper.php

## MemSAM: Taming Segment Anything Model for Echocardiography Video Segmentation

- 来源 WR-035 · 近邻领域 · full-text+code · WR-035 P82，网页端记录。CVF 正文选读 §3、§4.1–4.4、表 3。test_video.py 的 point_numbers、EchoVideoDataset、get_eval
- 惯例 去点、去记忆、去记忆增强分别测试
- 反例与边界 P83 同名 CAMUS-Semi 改成只测两端，不直接作后续复现
- 可比性 P82 F 采用 SAMUS 组件并测 P79，P83 有共同作者
https://ieeexplore.ieee.org/abstract/document/10656025

## Semi-supervised Echocardiography Video Segmentation via Anchor Semantic Awareness and Continuous Pseudo-label Reforging

- 来源 WR-035 · 近邻领域 · full-text · WR-035 P83，网页端记录。CVF 论文选读 §4.1–4.4、表 1、3、6
- 惯例 与 MemSAM 等直接比，消融伪标签步骤
- 反例与边界 表 1 Full 为 94.36，未给所有对手同条件 Full 的结果
- 可比性 P83 F 与 P82 共享 Wu、Qin，直接比较且改协议，非权重继承
https://openaccess.thecvf.com/content/CVPR2026/html/Fang_Semi-supervised_Echocardiography_Video_Segmentation_via_Anchor_Semantic_Awareness_and_Continuous_CVPR_2026_paper.html

## SF-DINO: Spatial-Frequency Adapted Foundation Model for Multiple Myeloma Diagnosis

- 来源 WR-035 · 近邻领域 · full-text+code · WR-035 P86，网页端记录。选读会议PDF第2、4、6–9页及公开答辩。train_5fold.py 255–292，model/SFDINO.py 86–93，model/dinov3/models/vision_transformer.py 346–367
- 惯例 表1 比六种含 DINOv3，表2组件消融，表3 无 P85
- 反例与边界 表3 RMT F1 为94.71%，缺 P85 直接测试，§3.5 报差与表不合
- 可比性 P86 E P85 为背景引文7，直接采用 P09
https://papers.miccai.org/miccai-2026/0950-Paper0787.html

## DINOv3

- 来源 WR-035 · 领域版图 · full-text · WR-035 P09，网页端正文选读，2025-08-13 v1 §3–5图5–11及2026期刊补件§B图20、§C.5图21及训练配置，送审稿图10b与表3。TMLR 目录 2026-05 核对 https://jmlr.org/tmlr/papers/ （OpenReview 2NlGyqNjns）
- 惯例 直接追轨迹、切换教师时点及分辨率、短跑比较寄存器
- 反例与边界 图9b 晚教师双尺度仍达54.9，正式补图20b 寄存器未提高该次 ADE
- 可比性 P09 A/B/C 继承 P08 的目标，重训再用本轮早期检查点作教师
https://jmlr.org/tmlr/papers/

## DataComp: In search of the next generation of multimodal datasets

- 来源 WR-035 · 相同约束 · full-text · WR-035 P15，网页端正文选读，正式特殊轨道详情页、§3–5、表2–3、图2
- 惯例 直接比较不筛、CLIP 分数及交集，另设外部数据路
- 反例与边界 P16 同中档池加大总采样后宽筛胜
- 可比性 P15 A/C 评测设计，P16 复用数据池
https://proceedings.neurips.cc/paper_files/paper/2023/hash/56332d41d55ad7ad8024aac625881be7-Abstract-Datasets_and_Benchmarks.html

## BiVLC: Extending Vision-Language Compositionality Evaluation with Text-to-Image Retrieval

- 来源 WR-035 · 近邻领域 · full-text · WR-035 P30，网页端正文选读， §4–6 表1–5、附录数据与代码说明
- 惯例 复测已发布模型并加入普通 COCO 微调对照
- 反例与边界 表5 能识别合成图仍难通过整组，不能排除其他捷径
- 可比性 P30 B C 外部复评 P26、P27，另考文字找图
https://proceedings.neurips.cc/paper_files/paper/2024/hash/b8b93c48f5bfa385d071342089d70422-Abstract-Datasets_and_Benchmarks_Track.html

## PANGAEA: Assessing Geospatial Foundation Models Capabilities through a Global and Inclusive Benchmark

- 来源 WR-035 · 相同约束 · full-text · WR-035 P48，网页端正文选读， 2024 公开稿 §4、附表 A3–A5，核官方仓库 README 题录与 2.0 修复项
- 惯例 同一底座测只用一种输入和多输入
- 反例与边界 表 A3 简单监督 ViT 光学 38.53 接近 CROMA 光学 38.51，未检验等效
- 可比性 P48 D 外部团队直接测 P47 及 DOFA、Prithvi 等，沿用公开稿附录定位
https://doi.org/10.1109/mgrs.2025.3628194

## AnomalyDINO: Boosting Patch-based Few-Shot Anomaly Detection with DINOv2

- 来源 WR-035 · 相同约束 · full-text · WR-035 P55，网页端正文选读， §3–4、表 2–3、补表 6 及补图 11、13
- 惯例 直接比较统一预处理与按类选旋转，含同图示例
- 反例与边界 P56 附表 5、11 在另一判异规则复现方向敏感损害
- 可比性 P55 D P56 直接参照，检查正常库改变如何改变异常定义
https://openaccess.thecvf.com/content/WACV2025/html/Damm_AnomalyDINO_Boosting_Patch-Based_Few-Shot_Anomaly_Detection_with_DINOv2_WACV_2025_paper.html

## Lost in the Middle: How Language Models Use Long Contexts

- 来源 WR-035 · 近邻领域 · full-text · WR-035 P57，网页端正文选读， §2–4，表 1、图 7、9，ACL 正式 PDF
- 惯例 长输入可接收不保证中间证据可用，直接比较无文档
- 反例与边界 图 9 多文档问答未得到合成检索同幅增益
- 可比性 P57 D 与 P40 类比，改变输入组织检验已有证据的可用性
https://aclanthology.org/2024.tacl-1.9/

## When GeoFMs Meet VHR: Benchmarking Foundation Models on Very High Resolution Earth Observation Imagery

- 来源 WR-035 · 相同约束 · full-text · WR-035 P58，网页端正文选读， §VI–VIII，表 VII–X。仅核预印本，正式版本待核
- 惯例 同初始化续训前后、三个解码种子另加三个续训种子
- 反例与边界 表 IX 10% NZ Cattle，专用 SkySense 仍有 75.6±0.7
- 可比性 P58 D 独立测新通用和专用权重，直接续训 DINOv3-L
https://arxiv.org/abs/2611.08003

## Learning representations for image-based profiling of perturbations

- 来源 WR-035 · 通用证据 · full-text · WR-035 P61，网页端正文选读。正文选读图 2、6、表 1、批次校正及代码可用性段，补图 5 依正文
- 惯例 直接对比两种切分及前后处理
- 反例与边界 P62 图 5 在 JUMP 传统特征上白化落后于基线
- 可比性 P61 E 先导诊断，P63 直接测试其 CP-CNN
https://doi.org/10.1038/s41467-024-45999-1

## Cell-DINO: Self-supervised image-based embeddings for cell fluorescent microscopy

- 来源 WR-035 · 领域版图 · full-text+code · WR-035 P63，网页端正文选读，图 7、表 3–4、Cell Painting evaluation protocol。作者 README_CELL_DINO.md 的 HPAone 训练与线性评测命令
- 惯例 同一表征保留或去掉校正，测 MoA 分类
- 反例与边界 表 4 未校正时 SubCell 6.18 高于 Cell-DINO 5.48。P64 限制跨任务推断
- 可比性 P63 E 复用自蒸馏配方，直接比较 P61 与 OpenPhenom、SubCell
https://doi.org/10.1371/journal.pcbi.1013828

## Advancing morphological profiling with self-supervised learning through comparative insights into representation learning of cellular perturbations

- 来源 WR-035 · 相同约束 · full-text · WR-035 P64，网页端正文选读，图 1–4、表 1、Methods 的 Experimental settings 与 PNSB、NSCB 段。补充消融只据正文
- 惯例 比较经典特征、掩码、自蒸馏和混合目标，额外使用负对照、板及批次统计
- 反例与边界 图 2 生物相关性未普遍显著提升。表 1 经典特征超过 MAE-B/16 的两重复场景
- 可比性 P64 E 不同团队在 JUMP 上直接测自监督和经典特征，平行于 P63
https://doi.org/10.1038/s41592-026-03270-z

## Segment Anything for Microscopy

- 来源 WR-035 · 近邻领域 · full-text · WR-035 P65，网页端正文选读，图 2、3、6，User studies。勘误 10.1038/s41592-025-02745-9 涉及作者与单位
- 惯例 同时比默认、通用、专用和人工工作流
- 反例与边界 图 6a 默认 SAM 交互质量优于光镜通用版，6c 行为反转
- 可比性 P65 E 显微任务微调 SAM，直接评测 CellPose 和 TrackMate
https://doi.org/10.1038/s41592-024-02580-4

## Towards a general-purpose foundation model for computational pathology

- 来源 WR-035 · 领域版图 · full-text+code · WR-035 P66，网页端正文选读， PMC11403354 图2图注、数据污染段对补表23、31–32的说明及 Methods 的 NSCLC 划分，另查早期稿。uni/get_encoder/get_encoder.py 的 UNI、UNI2-h 权重分支
- 惯例 明确检查其他底座上游使用 TCGA 的情形
- 反例与边界 P68 图 3 病理与通用组没有普遍显著差异
- 可比性 P66 E UNI 发布，P67、P68、P69 直接评估
https://doi.org/10.1038/s41591-024-02857-3

## Benchmarking foundation models as feature extractors for weakly supervised computational pathology

- 来源 WR-035 · 相同约束 · full-text · WR-035 P67，网页端正文选读，图 2、Results 对扩展图 3 的报告、Datasets、Image processing、Statistical analysis。2025 年在线，2026 年成卷
- 惯例 统一流程，另取整片编码器处理后的块，检验接口
- 反例与边界 图 2g 在统一 MIL 下原始块更强，未测全部原生头
- 可比性 P67 E 独立评测 P66 及多种专用编码器和整片编码器
https://doi.org/10.1038/s41551-025-01516-3

## A benchmark study of vision and pathology foundation models for computational pathology

- 来源 WR-035 · 通用证据 · full-text · WR-035 P68，网页端正文选读，表 1–4、图 3、Methods 评估、代码声明
- 惯例 明确区分模型组统计和单任务排名
- 反例与边界 P67 单模型强不构成组间普遍优势
- 可比性 P68 E 复测 P66 等与自然图模型，为 P67 的异协议边界
https://doi.org/10.1038/s41467-026-76004-6

## PathScaleBench: A Multidimensional Benchmark of Cross-Scale Representation Behavior and Magnification-Shift Robustness in Pathology Foundation Models

- 来源 WR-035 · 近邻领域 · full-text+code · WR-035 P69，网页端正文选读，图 8、Mixed-Magnification、Limitations。README 的 Important terminology 和 manifests/sampling 路径
- 惯例 同一留出片构成正常和压力测试，另排除两种明确接触 TCGA 的权重
- 反例与边界 Virchow2 全局 CKA 降低而换倍率分类改善
- 可比性 P69 E 第三方冻结包括 UNI、Phikon、Virchow 和 Virchow2 的八个编码器
https://doi.org/10.1007/s10278-026-02354-8

## Can a Natural Image-Based Foundation Model Outperform a Retina-Specific Model in Detecting Ocular and Systemic Diseases?

- 来源 WR-035 · 相同约束 · full-text · WR-035 P74，网页端正文选读，图 2、7、10、11，Fine-Tuning、统计与讨论。2025-08-27 上线，2026-01 卷期
- 惯例 仿前作适配流程，未证明两边逐任务等调参
- 反例与边界 图 11 卒中 DINOv2-B 的 ECE .024。正文引图 S6A，PAPILA 领先的是 L .625，RETFound .558。青光眼定义也不同
- 可比性 P74 F 与 P73 有共同作者、任务和数据，对照更新的自然图权重
https://doi.org/10.1016/j.xops.2025.100923

## Comparison of RETFound and a Supervised Convolutional Neural Network for Detection of Referable Glaucoma from Fundus Photographs

- 来源 WR-035 · 通用证据 · full-text · WR-035 P75，网页端正文选读，方法、图 2、表 2–3、局限。2025-11-12 在线，2026-02 卷期，合并题名不同的 medRxiv 版本。Crossref 正式卷期为 2026 年 2 月
- 惯例 训练患者标签赋给双眼，测试眼级分级。比较 ROC 固定工作点
- 反例与边界 表 3 裁剪 VGG-19 敏感度 .453，接近全图 RETFound .460
- 可比性 P75 F 独立微调 P73 彩照版及 VGG-19，检验预处理
https://doi.org/10.1016/j.xops.2025.101008

## Shifting the retinal foundation models paradigm from slices to volumes for optical coherence tomography

- 来源 WR-035 · 近邻领域 · full-text+code · WR-035 P76，网页端正文选读，图 4、表 2–4、统计段、实施段。README 的 --aggregate 和 --num_frames
- 惯例 用错误组核对病灶与中片距离，变输入片数
- 反例与边界 表 3 HYMC 的 DINOv2 多片 .82 高于视频 .80。图 4 救回组 57% 中片可见
- 可比性 P76 F 独立对比 P73 OCT、VisionFM、DINOv2 和 V-JEPA
https://doi.org/10.1038/s41746-026-02496-7

## Enhancing representation in radiography-reports foundation model: a granular alignment algorithm using masked contrastive learning

- 来源 WR-035 · 通用证据 · full-text+code · WR-035 P78，网页端正文选读，表 6–7、Datasets、Implementation details。Phrase Grounding.py 的相似度映射和 iou、cnr 输出
- 惯例 先比外部模型，再看同系统消融
- 反例与边界 P77 表 5 局部版 1.142±.04 未列入该文表 6
- 可比性 P78 F 与 P77 同测 MS-CXR，未见权重继承
https://doi.org/10.1038/s41467-024-51749-0

## Segment anything in medical images

- 来源 WR-035 · 领域版图 · full-text · WR-035 P79，网页端正文选读，图 3–4 和 Methods 训练、分组及专用模型比较
- 惯例 与 SAM、按模态训练的 U-Net 和 DeepLabV3+ 比
- 反例与边界 P81 表 4 同尺寸同微调后的心超优势很小
- 可比性 P79 F 基于 SAM 的医学适配，P81 与 P82 直接比较
https://doi.org/10.1038/s41467-024-44824-z

## Prompting with the human-touch: evaluating model-sensitivity of foundation models for musculoskeletal CT segmentation

- 来源 WR-035 · 相同约束 · full-text · WR-035 P80，网页端正文选读。2026-03-11 预印本正文选读 §3.1–4.4、表 4–5，附表 18 只核正文转述。仅核预印本，正式版本待核
- 惯例 固定预选起始片，测非迭代提示
- 反例与边界 表 4–5 三维 nnInteractive 组合提示 Dice 75.92%→75.59%，下降很小
- 可比性 P80 F 以真实提示复查医学分割评估习惯，非 P79 同一权重的人工对照
https://arxiv.org/abs/2603.10541

## Foundation versus domain-specific models for left ventricular segmentation on cardiac ultrasound

- 来源 WR-035 · 相同约束 · full-text+code · WR-035 P81，网页端正文选读，表 1、4，图 3，人机实验与微调段。仓库 README 对 get_bboxes_from_mask 的说明
- 惯例 区分真值框、人工框及无需框的其他模型
- 反例与边界 表 1 专用 EchoNet 内测 Dice .915 高于 SAM112 .911，输入视频不同
- 可比性 P81 F 独立微调 SAM、MedSAM，并测交互工作量
https://doi.org/10.1038/s41746-025-01730-y

## Localizing Objects with Self-Supervised Transformers and no Labels

- 来源 WR-035 · 近邻领域 · full-text · WR-035 P20，网页端正文选读。正文选读 §3–4 表1–2，另读作者长版表6
- 惯例 直接比较基于注意力的 DINO-seg
- 反例与边界 P21 表3 更换特征来源后不稳定
- 可比性 P20 B 冻结 P05，提供 P21、P22 复查的定位流程
https://www.bmva-archive.org.uk/bmvc/2021/assets/papers/1339.pdf

## Zero-Ablation Overstates Register Content Dependence in DINO Vision Transformers

- 来源 WR-035 · 通用证据 · full-text · WR-035 P25，网页端正文选读， https://arxiv.org/html/2604.14433v1 §3 表1–4、6、9，对应正式 HOW 补表2、5。url 直指官方补充
- 惯例 随机四个普通块置零作负对照
- 反例与边界 P22 在另一模型上移动神经元，非同一消融
- 可比性 P25 B 独立追问 P21/P22，对已带寄存器的 P09 测内容依赖
https://openaccess.thecvf.com/content/CVPR2026W/HOW/html/Parodi_Zero-Ablation_Overstates_Register_Content_Dependence_in_DINO_Vision_Transformers_CVPRW_2026_paper.html

## It Takes Two to Probe, Thousands to Retrieve: Putting Vision--Language Probes to the Retrieval Test

- 来源 WR-035 · 通用证据 · full-text · WR-035 P31，网页端正文选读， 2026-10-29 版 表1–5，重点表3、裁判分析。仅核预印本，正式版本待核
- 惯例 直接比较标准错例和经判断的高排名错例
- 反例与边界 两库方向不同，Self 自选偏差比 Other 大
- 可比性 P31 B C 独立把 P27 及 SVO 查询置于真实竞争者中，含 SigLIP2
https://arxiv.org/abs/2610.40124

## Satellite Pretraining Is Not One Thing: A Matched-Pair Study of Generic and Earth-Observation Foundation Models for Scene Classification

- 来源 WR-035 · 通用证据 · full-text · WR-035 P49，网页端正文选读， §3、表 2–6、§5.1。仅核预印本，正式版本待核
- 惯例 直接测 SatMAE、Scale-MAE、DINOv3-SAT 等
- 反例与边界 表 5 训练探针未对应复现 SatMAE 的近邻反转
- 可比性 P49 D 独立比较匹配架构的卫星专用与通用权重
https://arxiv.org/abs/2611.13849

## ImageNet, RadiologyNET, or RadImageNet? Evaluating Pretraining Across CT, MRI, and X-Ray Classification

- 来源 WR-035 · 通用证据 · full-text · WR-035 P84，网页端正文选读， §2.1–3.2、讨论与局限，表格值按结果段
- 惯例 十次配对种子，统一优化器和 ImageNet 标准化
- 反例与边界 §4 头更换及未单独调学习率仍可解释 RadImageNet 失效
- 可比性 P84 F 独立测试 RadImageNet 训练资源衍生的分类权重
https://doi.org/10.3390/jimaging12100501

## SugarCrepe: Fixing Hackable Benchmarks for Vision-Language Compositionality

- 来源 WR-035 · 相同约束 · full-text · WR-035 P27，网页端正文选读， §5.2 表5–6、附表8及10
- 惯例 原规则下加强同类难例有极高测试表现
- 反例与边界 P30 表2 改成双向后普通微调逆转，P31 负例难度依候选
- 可比性 P27 B 直接复测 P26 已释出权重及自训变体，P29 有共同作者
https://proceedings.neurips.cc/paper_files/paper/2023/hash/63461de0b4cb760fc498e85b18a7fe81-Abstract-Datasets_and_Benchmarks.html

## Domain Generalization of Histopathology Foundation Models in Multicenter, Multi-Scanner Cohorts: A Comparative Benchmark

- 来源 WR-035 · 相同约束 · full-text · WR-035 P70，网页端正文选读， §2.2.3–5、§3.1、表 5–6、局限
- 惯例 比较来源混合、留中心、留扫描仪，未作染色标准化
- 反例与边界 表 5 在整片任务近饱和，不能称域偏移必然大幅损害
- 可比性 P70 E 独立留中心、留扫描仪复测专用权重
https://doi.org/10.3390/jimaging12080381

## What Should Not Be Contrastive in Contrastive Learning

- 来源 None · 通用证据 · full-text · 本地正文选读。ICLR 官方海报条目 2809，arXiv 2008.05659v2 第 3–4 节、图 2、表 1、4–5 与表 5 后的消融讨论，未核代码。
- 惯例 表 5 在同一 LooC++ 下比较不同特征组合，表 4 另列同样采用多头的 MoCo++。
- 反例与边界 表 5 加入纹理相关特征后 IN-C-100 的准确率反向下降。表 4 的 LooC++ 在 IN-C-100 上未超过 MoCo++。
- 可比性 待核
https://iclr.cc/virtual/2021/poster/2809

## Towards robust foundation models for digital pathology

- 来源 WR-036 · 相同约束 · full-text · WR-036 #003，报告第 6、19 页。本地核对正文选段，图 3、4，补充说明 7
- 惯例 PathoROB 在控制训练集混杂强度后测量冻结表征的预测表现，并分解技术干扰。
- 反例与边界 完全相关属于人为压力测试，区间横跨模型，无实际医院误诊率含义。
- 可比性 直接调节医院与标签的相关性，报告固定表征后对分类的损害。
https://doi.org/10.1038/s41467-026-73923-2

## THUNDER: Tile-level Histopathology image UNDERstanding benchmark

- 来源 WR-036 · 相同约束 · full-text · WR-036 #010，报告第 20 页。本地核对正文选段，图 5、6，补充表 S6
- 惯例 THUNDER 以图块为单位对照多种病理编码器和读出头，分别报告判别能力、校准误差与不变性。
- 反例与边界 校准依赖下游头，图块上的结论不直接推广到整张切片。
- 可比性 正式基准专轨，在同一框架中同时记录判别、校准及增强一致性。
https://proceedings.neurips.cc/paper_files/paper/2025/hash/e3a2bd22ef74970b2fff74a16f806237-Abstract-Datasets_and_Benchmarks_Track.html

## A clinical benchmark of public self-supervised pathology foundation models

- 来源 WR-036 · 相同约束 · full-text · WR-036 #011，报告第 21 页。本地核对正文选段，结果中的疾病检测、标志物分组与讨论
- 惯例 统一评估公开自监督病理编码器在疾病检测和生物标志物预测中的表现。
- 反例与边界 模型与数据并非独立控制，部分 MSKCC 评估样本与预训练的重叠无法排除。
- 可比性 保留临床终点及预训练接触分析，和现有病理基准有重叠。
https://doi.org/10.1038/s41467-025-58796-1

## Understanding pre-training data effects in retinal foundation models using two large fundus cohorts

- 来源 WR-036 · 相同约束 · full-text · WR-036 #020，报告第 22 页。本地核对正文选段，图 3–4、补充数据 6、讨论
- 惯例 在医院与社区眼底队列分开预训练 MAE 和 DINOv2，按任务、年龄及协议报告表现。
- 反例与边界 来源、设备、人群结构与疾病谱同时不同，年龄亚组差值只对应指定评估。
- 可比性 相同自监督模型家族跨来源对照，给出分人群方向相反的结果。
https://doi.org/10.1038/s41467-026-70077-z

## Knowledge-guided adaptation of pathology foundation models effectively improves cross-domain generalization and demographic fairness

- 来源 WR-036 · 相同约束 · full-text · WR-036 #025，报告第 23 页。本地核对正文选段，图 2，站点保留交叉验证
- 惯例 FLEX 用视觉和文本知识引导任务相关信息瓶颈，考察站点和人口学因素。
- 反例与边界 核心对照为 CONCH 与 ABMIL，不能据此认定为 DINO 特有问题。
- 可比性 既有按站点留出的对照，也有领域知识辅助的适配及公平性评估。
https://doi.org/10.1038/s41467-025-66300-y

## AdvDINO: Domain-Adversarial Self-Supervised Representation Learning for Spatial Proteomics.

- 来源 WR-036 · 近邻领域 · full-text · WR-036 #055，报告第 29 页。本地核对正文选段，数据集说明、表 1 及跨队列分析
- 惯例 AdvDINO 在 DINOv2 中引入梯度反转，抑制切片来源信息，分别检查表型聚类、迁移和弱监督预后。
- 反例与边界 切片与患者身份可能相关。表 1 的均值与标准差不足以证明单独的生存获益。
- 可比性 直接研究显微表征、切片批次与表型保留，有外部队列和下游对照。
https://proceedings.mlr.press/v315/su26a.html

## A foundation model for clinical-grade computational pathology and rare cancers detection

- 来源 WR-036 · 领域版图 · full-text · WR-036 #082，报告第 35 页。本地核对正文选段，摘要、预训练数据及泛癌检测结果
- 惯例 Virchow 以大规模临床切片进行自监督预训练，评估泛癌检测、标志物和细胞识别。
- 反例与边界 区分 Virchow 与 Virchow2 的训练配方，标本级评价不能替代细胞级指标。
- 可比性 后续病理 DINO 研究的重要前作，有常见与罕见癌种的独立评价。
https://doi.org/10.1038/s41591-024-03141-0

## A whole-slide foundation model for digital pathology from real-world data

- 来源 WR-036 · 领域版图 · full-text · WR-036 #083，报告第 35 页。本地核对正文选段，摘要与双阶段预训练方法
- 惯例 Prov-GigaPath 在 DINOv2 图块学习后用 LongNet 进行长序列整片建模。
- 反例与边界 图块编码器单独评估和使用完整整片模型的结果不可直接互换。
- 可比性 整片模型原始出处，能追踪图块与切片两级学习及后续基准的差异。
https://doi.org/10.1038/s41586-024-07441-w

## Towards Effective Surgical Representation Learning with DINO Models

- 来源 WR-036 · 近邻领域 · full-text · WR-036 #093，报告第 37 页。本地核对正文选段，摘要及表 1–2
- 惯例 SurgeNetDINO 使用手术图像预训练，比较三代 DINO、不同主干及初始化。
- 反例与边界 单帧表征与时序模型不同，不能把所有差异归入 DINO 版本。
- 可比性 只保留同一领域对三代 DINO 的比较和评测协议。
https://proceedings.mlr.press/v315/jong26a.html

## Curia: A Multi-Modal Foundation Model for Radiology

- 来源 WR-036 · 领域版图 · full-text · WR-036 #094，报告第 37 页。本地核对正文选段，预印本图 1 与训练方法
- 惯例 原始 Curia 使用 DINOv2 在放射影像上预训练，CT 和 MRI 按二维图像计数。
- 反例与边界 仅核实 arXiv 版本，同一成像检查可包含多张二维图，不能将图像量换算为病例数。
- 可比性 保留 Curia-2 追溯所需的前作配方和版本，仅按预印本收录。
https://arxiv.org/abs/2509.06830

## Health system learning enables generalist neuroimaging models

- 来源 WR-036 · 相同约束 · full-text · WR-036 #097，报告第 38 页。本地核对正文选段，图 2、扩展数据图 3
- 惯例 在一致的检查级读出下比较三维潜在表征预测、体素重建及通用视觉编码器。
- 反例与边界 输入维度、训练目标和架构可能同时改变，和 DINOv3 的差距还混入预训练来源。
- 可比性 保留同源预训练对手、冻结探针和对照范围，略去三维临床系统细节。
https://doi.org/10.1038/s41591-026-04497-1

## Resolution and tissue context across eight pathology foundation models: A controlled field-of-view study

- 来源 WR-036 · 相同约束 · abstract-only · WR-036 #099，报告第 38 页。核对 Europe PMC 摘要，PMID 43118756，电子出版为 2026 年 12 月 1 日，Crossref 卷 220 记为 2027 年 1 月。
- 惯例 在同一组织中心点，比较保持物理视野和扩大视野的图块检索。
- 反例与边界 重采样及预训练倍率范围仍可能影响结果。报告按 2026 年收录，正式卷期为 2027 年 1 月。
- 可比性 保留配对控制物理视野与采样密度的证据及版本日期。
https://doi.org/10.1016/j.compbiomed.2026.112109

## Incentivizing DINOv3 Adaptation for Medical Vision Tasks via Feature Disentanglement

- 来源 WR-036 · 近邻领域 · full-text · WR-036 #056，报告第 30 页。本地核对正文选段，图 1、表 1–2
- 惯例 DINOv3-FD 用两个适配分支分离任务相关与无关特征，比较正交损失和分布正则。
- 反例与边界 特征正交本身不证明统计独立，表 2 中各评价指标的变化并不一致。
- 可比性 保留双路特征分解和正交损失消融。
https://proceedings.mlr.press/v315/he26a.html

## PathVQ: Reforming Computational Pathology Foundation Model for Whole Slide Image Analysis via Vector Quantization

- 来源 WR-036 · 领域版图 · full-text · WR-036 #001，报告第 4、19 页。本地核对正文选段，图 1、4，表 1
- 惯例 向量量化图块内部的局部 token，再卷积重组并做多实例聚合。
- 反例与边界 还改变了信息重组和训练过程，不能把全部 AUC 增益归给保留局部特征。
- 可比性 病理方向的PathVQ，向量量化图块内部的局部 token，再卷积重组并做多实例聚合。
https://proceedings.neurips.cc/paper_files/paper/2025/hash/59f278de1619bdb6b53fd04e8e0976e0-Abstract-Conference.html

## MINT: Molecularly Informed Training with Spatial Transcriptomics Supervision for Pathology Foundation Models

- 来源 WR-036 · 领域版图 · full-text · WR-036 #002，报告第 5、19 页。本地核对正文选段，表 1–3，重点看表 3
- 惯例 比较直接监督 CLS、蒸馏及单独分子 token 的等维融合。
- 反例与边界 表 3 的七任务均值与表 2 的九任务均值口径不同，使用配对转录组。
- 可比性 病理方向的MINT，比较直接监督 CLS、蒸馏及单独分子 token 的等维融合。
https://papers.miccai.org/miccai-2026/0658-Paper5167.html

## Benchmarking Foundation Models for Early Multi-retinopathy Detection at National Scale: Performance, Generalization, and Bias

- 来源 WR-036 · 相同约束 · full-text · WR-036 #004，报告第 12、19 页。本地核对正文选段，表 1–3，AMD 行
- 惯例 同时报告曲线下面积、固定召回率下的特异度和地域迁移。
- 反例与边界 固定召回率不等于共用阈值，RETFound-DINO 和 RETFound 也是不同模型。
- 可比性 眼底方向的OphFM-bench，同时报告曲线下面积、固定召回率下的特异度和地域迁移。
https://papers.miccai.org/miccai-2026/0094-Paper4580.html

## Curia-2: Scaling Self-Supervised Learning for Radiology Foundation Models

- 来源 WR-036 · 领域版图 · full-text · WR-036 #005，报告第 7、19 页。本地核对正文选段，图 1、2，表 2
- 惯例 分步改变背景裁剪、KoLeo 与 SigReg，比较损失及不同分辨率的稳定性。
- 反例与边界 34.6 点是 256 配置失稳后的恢复，同为 512 的 Curia-B 和 Curia-2-B 是 84.8 和 85.1。
- 可比性 放射影像方向的Curia-2，分步改变背景裁剪、KoLeo 与 SigReg，比较损失及不同分辨率的稳定性。
https://papers.miccai.org/miccai-2026/0234-Paper6594.html

## SkySense V2: A Unified Foundation Model for Multi-modal Remote Sensing

- 来源 WR-036 · 近邻领域 · full-text · WR-036 #006，报告第 10、20 页。本地核对正文选段，图 2、7、9，§4.4
- 惯例 共享语义查询聚合不同视图的对应区域。
- 反例与边界 整套模型还更新了主干、提示和混合专家。
- 可比性 遥感方向的SkySense V2，共享语义查询聚合不同视图的对应区域。
https://openaccess.thecvf.com/content/ICCV2025/html/Zhang_SkySense_V2_A_Unified_Foundation_Model_for_Multi-modal_Remote_Sensing_ICCV_2025_paper.html

## HASD: Hierarchical Adaption for Pathology Slide-Level Domain-Shift

- 来源 WR-036 · 相同约束 · full-text · WR-036 #007，报告第 6、20 页。本地核对正文选段，表 1、2，图 2
- 惯例 从图块、切片到标签分布进行分层适配。
- 反例与边界 使用了目标域特征，属于域适应。
- 可比性 病理方向的HASD，从图块、切片到标签分布进行分层适配。
https://papers.miccai.org/miccai-2025/0402-Paper1963.html

## Single GPU Task Adaptation of Pathology Foundation Models for Whole Slide Image Analysis

- 来源 WR-036 · 领域版图 · full-text · WR-036 #008，报告第 20 页。本地核对正文选段，表 1、2，附录图 5 的训练稳定性对照
- 惯例 分开计算聚合器和图块编码器的梯度。
- 反例与边界 聚合方式和采样也影响结果。
- 可比性 病理方向的TAPFM，分开计算聚合器和图块编码器的梯度。
https://proceedings.neurips.cc/paper_files/paper/2025/hash/10a3b1c30b8cceb507b9e8ddcc9a1a6a-Abstract-Conference.html

## Unsupervised Foundation Model-Agnostic Slide-Level Representation Learning

- 来源 WR-036 · 领域版图 · full-text · WR-036 #009，报告第 20 页。本地核对正文选段，§4.5–4.6
- 惯例 以同张切片的不同倍率和编码器构造特征视图。
- 反例与边界 比较位于整片聚合层，多编码器推理增加计算。
- 可比性 病理方向的COBRA，以同张切片的不同倍率和编码器构造特征视图。
https://openaccess.thecvf.com/content/CVPR2025/html/Lenz_Unsupervised_Foundation_Model-Agnostic_Slide-Level_Representation_Learning_CVPR_2025_paper.html

## Training state-of-the-art pathology foundation models with orders of magnitude less data

- 来源 WR-036 · 相同约束 · full-text · WR-036 #012，报告第 8、21 页。本地核对正文选段，表 2、3，消融实验
- 惯例 对照数据过滤、正则和高分辨率后训练。
- 反例与边界 高分辨率版增加了训练步数，测试分辨率也改变。
- 可比性 病理方向的Midnight，对照数据过滤、正则和高分辨率后训练。
https://papers.miccai.org/miccai-2025/0947-Paper4651.html

## LaGuadia: Language-Guided Adaptive Distillation from Pathology Foundation Models

- 来源 WR-036 · 领域版图 · full-text · WR-036 #013，报告第 21 页。本地核对正文选段，表 4
- 惯例 根据临床关键词调整多教师蒸馏权重。
- 反例与边界 单队列消融，引入了文本信息。
- 可比性 病理方向的LaGuadia，根据临床关键词调整多教师蒸馏权重。
https://papers.miccai.org/miccai-2026/0542-Paper6364.html

## Harnessing Adversarial Distillation to Customise Debiased, Disease-Specific Pathology Foundation Models for Breast Cancer

- 来源 WR-036 · 近邻领域 · abstract-only · WR-036 #014，报告第 21 页。书目与摘要，主会摘要与公开评议
- 惯例 用干扰属性预测模型辅助对抗蒸馏。
- 反例与边界 外部任务表现不足以单独证明站点偏差已消除。
- 可比性 病理方向的SmartStu，用干扰属性预测模型辅助对抗蒸馏。
https://papers.miccai.org/miccai-2026/0447-Paper0753.html

## Benchmarking Pathology Foundation Models for Spatial Domain Understanding

- 来源 WR-036 · 相同约束 · abstract-only · WR-036 #015，报告第 21 页。书目与摘要，主会摘要与公开评议
- 惯例 将编码器与空间分区算法组合比较。
- 反例与边界 空间连续性还受聚类和平滑影响。
- 可比性 病理方向的SpaPath-Bench，将编码器与空间分区算法组合比较。
https://papers.miccai.org/miccai-2026/0095-Paper2389.html

## Rotation-Agnostic Image Representation Learning for Digital Pathology

- 来源 WR-036 · 领域版图 · full-text · WR-036 #016，报告第 22 页。本地核对正文选段，图 1，表 3–5，局限
- 惯例 结合 HistoRotate 和轻量 DINO 做病理图块检索与分类。
- 反例与边界 网络、裁剪、增强同时改变。
- 可比性 病理方向的PathDino，结合 HistoRotate 和轻量 DINO 做病理图块检索与分类。
https://openaccess.thecvf.com/content/CVPR2024/html/Alfasly_Rotation-Agnostic_Image_Representation_Learning_for_Digital_Pathology_CVPR_2024_paper.html

## Randomized-MLP Regularization Improves Domain Adaptation and Interpretability in DINOv2

- 来源 WR-036 · 相同约束 · full-text · WR-036 #017，报告第 11、22 页。本地核对正文选段，表 2、4a、4c，图 4
- 惯例 用图像标签可预测性检查低信息区 token，另评估随机化 MLP 适配。
- 反例与边界 RETFound 原版采用 MAE，随机化适配在 DINOv2 上进行，局部能预测整图标签并不等于局部信息消失。
- 可比性 眼底方向的RMLP，用图像标签可预测性检查低信息区 token，另评估随机化 MLP 适配。
https://proceedings.neurips.cc/paper_files/paper/2025/hash/01498f17142547dadb60999c39bd0a09-Abstract-Conference.html

## Revisiting Masked Image Modeling with Standardized Color Space for Domain Generalized Fundus Photography Classification

- 来源 WR-036 · 相同约束 · full-text · WR-036 #018，报告第 22 页。本地核对正文选段，图 1，表 1–3
- 惯例 在标准色空间重建并联合双视图学习。
- 反例与边界 包含重建和下游流程差异，各域排序不一致。
- 可比性 眼底方向的标准色空间 MIM，在标准色空间重建并联合双视图学习。
https://papers.miccai.org/miccai-2025/0784-Paper4143.html

## RetFiner: A Vision-Language Refinement Scheme for Retinal Foundation Models

- 来源 WR-036 · 领域版图 · abstract-only · WR-036 #019，报告第 22 页。书目与摘要，主会摘要，七项分类任务
- 惯例 以文本为辅助监督细化已有模型。
- 反例与边界 额外文本是训练信息，结果针对线性探测。
- 可比性 眼底方向的RetFiner，以文本为辅助监督细化已有模型。
https://papers.miccai.org/miccai-2025/0775-Paper0660.html

## UrFound: Towards Universal Retinal Foundation Models via Knowledge-Guided Masked Modeling

- 来源 WR-036 · 领域版图 · abstract-only · WR-036 #022，报告第 23 页。书目与摘要，主会摘要与作者回复
- 惯例 用专家知识引导跨模态掩码预训练。
- 反例与边界 数据和知识监督共同变化。
- 可比性 眼底方向的UrFound，用专家知识引导跨模态掩码预训练。
https://papers.miccai.org/miccai-2024/825-Paper1942.html

## SelaVPR++: Towards Seamless Adaptation of Foundation Models for Efficient Place Recognition

- 来源 WR-036 · 相同约束 · full-text · WR-036 #026，报告第 14、24 页。本地核对正文选段（预印本，另核正式出版信息），表 IV、XII、XIII
- 惯例 旁路多尺度适配，二值初筛后用浮点描述符重排。
- 反例与边界 表中时间不含图像编码，按 2026 年卷期记载。
- 可比性 地点识别方向的SelaVPR++，旁路多尺度适配，二值初筛后用浮点描述符重排。
https://doi.org/10.1109/tpami.2025.3629287

## Efficient Visual Place Recognition Through Multimodal Semantic Knowledge Integration

- 来源 WR-036 · 相同约束 · full-text · WR-036 #027，报告第 24 页。本地核对正文选段，图 1 与表 3、5，比较检索维度、延迟和组件
- 惯例 在位置描述符中整合图文语义并比较不同压缩维度。
- 反例与边界 教师、训练数据与描述符维度都影响结果。
- 可比性 地点识别方向的SemVPR，在位置描述符中整合图文语义并比较不同压缩维度。
https://openaccess.thecvf.com/content/ICCV2025/html/Zhang_Efficient_Visual_Place_Recognition_Through_Multimodal_Semantic_Knowledge_Integration_ICCV_2025_paper.html

## Concerto: Joint 2D-3D Self-Supervised Learning Emerges Spatial Representations

- 来源 WR-036 · 相同约束 · full-text · WR-036 #028，报告第 13、24 页。本地核对正文选段，图 1，表 1，§2
- 惯例 比较二维、三维、特征拼接与联合预训练。
- 反例与边界 拼接本身已有收益，联合学习相对拼接的增量为 1.41 点。
- 可比性 三维点云方向的Concerto，比较二维、三维、特征拼接与联合预训练。
https://proceedings.neurips.cc/paper_files/paper/2025/hash/649a31f2cb31a73b92c68b15bbf44442-Abstract-Conference.html

## PointCSP: Cross-Sample Semantic Propagation and Stability Preservation in Self-Supervised Point Cloud Learning

- 来源 WR-036 · 近邻领域 · full-text · WR-036 #030，报告第 24 页。网页端正文选读，图 1，点云分割比较
- 惯例 跨样本传播语义并约束更新稳定性。
- 反例与边界 同一场景的视图一致性不能保证跨场景对应。
- 可比性 三维点云方向的PointCSP，跨样本传播语义并约束更新稳定性。
https://openaccess.thecvf.com/content/CVPR2026/html/Yu_PointCSP_Cross-Sample_Semantic_Propagation_and_Stability_Preservation_in_Self-Supervised_Point_CVPR_2026_paper.html

## Depth Anything V2

- 来源 WR-036 · 相同约束 · full-text · WR-036 #031，报告第 9、25 页。本地核对正文选段，图 3–4，表 6，附录 B.5 表 12
- 惯例 对比真实标签和教师监督，另测透明及反光表面。
- 反例与边界 完整版本还改变教师规模与数据来源。
- 可比性 单目深度方向的Depth Anything V2，对比真实标签和教师监督，另测透明及反光表面。
https://proceedings.neurips.cc/paper_files/paper/2024/hash/26cfdcd8fe6fd75cc53e92963a656c58-Abstract-Conference.html

## EndoMamba: An Efficient Foundation Model for Endoscopic Videos via Hierarchical Pre-training

- 来源 WR-036 · 相同约束 · full-text · WR-036 #033，报告第 14、25 页。本地核对正文选段，图 3，表 5
- 惯例 采用分层时序预训练和状态空间架构。
- 反例与边界 速度依赖硬件及输入，架构与数据同时变化。
- 可比性 内镜方向的EndoMamba，采用分层时序预训练和状态空间架构。
https://papers.miccai.org/miccai-2025/0293-Paper2130.html

## SegDINO: Introducing Multi-Scale Structure into DINO for Efficient Medical Image Segmentation

- 来源 WR-036 · 近邻领域 · full-text · WR-036 #034，报告第 15、25 页。本地核对正文选段，表 2，§3.4
- 惯例 将层间特征显式变成多尺度表示，单列解码器消融。
- 反例与边界 跨库同时改变模态与器官，不能单独归因于目标大小。
- 可比性 医学分割方向的SegDINO，将层间特征显式变成多尺度表示，单列解码器消融。
https://papers.miccai.org/miccai-2026/0933-Paper0067.html

## DINO-3DRA: Leveraging 2D Foundation Model Semantics for 3D Cerebral Aneurysm Segmentation

- 来源 WR-036 · 相同约束 · full-text · WR-036 #035，报告第 15、25 页。本地核对正文选段，表 2，a1、a2、a4 行
- 惯例 比较二维特征直接拼接、空间混合和校准。
- 反例与边界 该表和摘要中的跨队列数据口径不同。
- 可比性 医学分割方向的DINO-3DRA，比较二维特征直接拼接、空间混合和校准。
https://papers.miccai.org/miccai-2026/0282-Paper2993.html

## DINO-Med3D: Bridging Dimension and Domain Gaps in Volumetric Segmentation via Progressive Adaptation

- 来源 WR-036 · 相同约束 · full-text · WR-036 #036，报告第 15、26 页。本地核对正文选段，表 2、3
- 惯例 逐步适配二维特征并改变输入切片数。
- 反例与边界 不同器官、层厚和视野下切片数的作用不同。
- 可比性 医学分割方向的DINO-Med3D，逐步适配二维特征并改变输入切片数。
https://papers.miccai.org/miccai-2026/0283-Paper3353.html

## MM-DINOv2: Adapting Foundation Models for Multi-Modal Medical Image Analysis

- 来源 WR-036 · 相同约束 · full-text · WR-036 #037，报告第 26 页。本地核对正文选段，表 2、3
- 惯例 比较整序列遮挡训练前后的缺模态鲁棒性。
- 反例与边界 完整模态和缺模态结果分列，随机缺失不等于真实医院的缺失机制。
- 可比性 脑 MRI方向的MM-DINOv2，比较整序列遮挡训练前后的缺模态鲁棒性。
https://papers.miccai.org/miccai-2025/0573-Paper1896.html

## Brain-Specialized Self-supervised Learning: Neuroanatomy-Aware Spatial Priors for 3D Brain MRI

- 来源 WR-036 · 近邻领域 · full-text · WR-036 #038，报告第 26 页。本地核对正文选段，表 1、2，图 3
- 惯例 用区域纯度与熵分析空间混合，并使用距离加权去相关。
- 反例与边界 不同任务并非一致获益。
- 可比性 脑 MRI方向的脑 MRI 空间先验，用区域纯度与熵分析空间混合，并使用距离加权去相关。
https://papers.miccai.org/miccai-2026/0123-Paper3889.html

## Resolution-Conditioned Representation Learning for Unified Brain MRI Modeling

- 来源 WR-036 · 相同约束 · full-text · WR-036 #039，报告第 26 页。本地核对正文选段，表 2–5
- 惯例 将层厚作为分辨率条件，比较模拟与真实厚层影像。
- 反例与边界 层厚与来源可能相关。
- 可比性 脑 MRI方向的分辨率条件建模，将层厚作为分辨率条件，比较模拟与真实厚层影像。
https://papers.miccai.org/miccai-2026/0886-Paper1434.html

## Dino U-Net: Exploiting High-Fidelity Dense Features from Foundation Models for Medical Image Segmentation

- 来源 WR-036 · 近邻领域 · full-text · WR-036 #040，报告第 26 页。本地核对正文选段，表 2–4
- 惯例 比较特征降维投影和保真投影。
- 反例与边界 分割指标不能单独定位信息损失的环节。
- 可比性 医学分割方向的Dino U-Net，比较特征降维投影和保真投影。
https://papers.miccai.org/miccai-2026/0281-Paper0995.html

## Glasses: Adapter-Enhanced DINOv3 with Boundary-Aware Multi-Scale Representations for Medical Image Segmentation

- 来源 WR-036 · 近邻领域 · full-text · WR-036 #041，报告第 27 页。本地核对正文选段，表 3 最后两行
- 惯例 对比独立式和嵌套式边界监督。
- 反例与边界 Dice 与 HD 分列，原表未写 HD95。
- 可比性 医学分割方向的Glasses，对比独立式和嵌套式边界监督。
https://papers.miccai.org/miccai-2026/0429-Paper1781.html

## DINO-Reg: Efficient Multimodal Image Registration With Distilled Features

- 来源 WR-036 · 近邻领域 · full-text · WR-036 #043，报告第 27 页。本地核对正文选段，图 1(b) 与可变形配准前的特征蒸馏小节
- 惯例 先提取二维表征、逐对做 PCA，再蒸馏到三维学生。
- 反例与边界 时间只针对特征提取，蒸馏另需训练。
- 可比性 配准方向的DINO-Reg，先提取二维表征、逐对做 PCA，再蒸馏到三维学生。
https://doi.org/10.1109/tmi.2025.3567247

## Structure-aware Semantic Discrepancy and Consistency for 3D Medical Image Self-supervised Learning

- 来源 WR-036 · 近邻领域 · full-text · WR-036 #044，报告第 27 页。网页端正文选读，图 1、5，表 3
- 惯例 以局部邻域分布约束结构一致性。
- 反例与边界 器官层面的分析不能替代病灶级结果。
- 可比性 医学分割方向的S²DC，以局部邻域分布约束结构一致性。
https://openaccess.thecvf.com/content/ICCV2025/html/Pan_Structure-aware_Semantic_Discrepancy_and_Consistency_for_3D_Medical_Image_Self-supervised_ICCV_2025_paper.html

## VoCo: A Simple-yet-Effective Volume Contrastive Learning Framework for 3D Medical Image Analysis

- 来源 WR-036 · 近邻领域 · full-text · WR-036 #045，报告第 27 页。网页端正文选读，图 1、方法
- 惯例 通过子体积与基准区域的关系学习空间位置。
- 反例与边界 依赖相对的位置关系。
- 可比性 医学分割方向的VoCo，通过子体积与基准区域的关系学习空间位置。
https://openaccess.thecvf.com/content/CVPR2024/html/Wu_VoCo_A_Simple-yet-Effective_Volume_Contrastive_Learning_Framework_for_3D_Medical_CVPR_2024_paper.html

## Geometric Visual Similarity Learning in 3D Medical Image Self-Supervised Pre-Training

- 来源 WR-036 · 近邻领域 · abstract-only · WR-036 #046，报告第 28 页。书目与摘要，摘要与几何匹配头
- 惯例 联合学习局部和全局几何匹配。
- 反例与边界 几何和强度差异可能同时影响匹配。
- 可比性 医学分割方向的GVSL，联合学习局部和全局几何匹配。
https://openaccess.thecvf.com/content/CVPR2023/html/He_Geometric_Visual_Similarity_Learning_in_3D_Medical_Image_Self-Supervised_Pre-Training_CVPR_2023_paper.html

## Anatomical Invariance Modeling and Semantic Alignment for Self-supervised Learning in 3D Medical Image Analysis

- 来源 WR-036 · 近邻领域 · full-text · WR-036 #047，报告第 28 页。网页端正文选读，引言与方法
- 惯例 约束跨个体同源解剖结构的语义对齐。
- 反例与边界 器官对应不能证明所有细微差异都被保留。
- 可比性 医学分割方向的解剖不变性，约束跨个体同源解剖结构的语义对齐。
https://openaccess.thecvf.com/content/ICCV2023/html/Jiang_Anatomical_Invariance_Modeling_and_Semantic_Alignment_for_Self-supervised_Learning_in_ICCV_2023_paper.html

## Representing Part-Whole Hierarchies in Foundation Models by Learning Localizability, Composability, and Decomposability from Anatomy via Self-Supervision

- 来源 WR-036 · 近邻领域 · abstract-only · WR-036 #048，报告第 28 页。书目与摘要，摘要、三个自监督分支
- 惯例 联合训练定位、部分组合和整体分解。
- 反例与边界 与本批 049 共享方法路线，不作独立复评。
- 可比性 医学影像方向的Adam-v2，联合训练定位、部分组合和整体分解。
https://openaccess.thecvf.com/content/CVPR2024/html/Taher_Representing_Part-Whole_Hierarchies_in_Foundation_Models_by_Learning_Localizability_Composability_CVPR_2024_paper.html

## Autodidactic dense anatomical models

- 来源 WR-036 · 近邻领域 · abstract-only · WR-036 #049，报告第 28 页。书目与摘要，期刊摘要，DOI 10.1016/j.media.2026.104117
- 惯例 研究自监督稠密表征中的层级解剖关系。
- 反例与边界 与本批 048 为相关出版记录，未分解版本增量。
- 可比性 医学影像方向的Adam-v2 期刊论文，研究自监督稠密表征中的层级解剖关系。
https://doi.org/10.1016/j.media.2026.104117

## AFiRe: Anatomy-Driven Self-Supervised Learning for Fine-Grained Representation in Radiographic Images

- 来源 WR-036 · 近邻领域 · full-text · WR-036 #050，报告第 28 页。网页端正文选读，图 1，解剖一致性
- 惯例 利用标准投照下的对应位置学习细粒度表征。
- 反例与边界 依赖成像几何和解剖位置相似性。
- 可比性 放射影像方向的AFiRe，利用标准投照下的对应位置学习细粒度表征。
https://ojs.aaai.org/index.php/AAAI/article/view/34091

## VasoMIM: Vascular Anatomy-Aware Masked Image Modeling for Vessel Segmentation

- 来源 WR-036 · 近邻领域 · abstract-only · WR-036 #051，报告第 29 页。书目与摘要，摘要、图 1
- 惯例 优先遮盖血管前景并约束重建语义。
- 反例与边界 依赖前景选择，不能直接推广到任意结构。
- 可比性 医学分割方向的VasoMIM，优先遮盖血管前景并约束重建语义。
https://ojs.aaai.org/index.php/AAAI/article/view/42503

## Mitigating Spurious Invariance in Contrastive Learning: A Probabilistic Self-Supervised Learning Framework for Medical Image Analysis

- 来源 WR-036 · 近邻领域 · abstract-only · WR-036 #052，报告第 29 页。书目与摘要，期刊摘要，DOI 10.1109/TMI.2026.3687158
- 惯例 用概率表示建模增强视图间不确定性。
- 反例与边界 对比学习的结果不构成特定 DINO 权重的缺陷证据。
- 可比性 医学影像方向的ProbSSL，用概率表示建模增强视图间不确定性。
https://doi.org/10.1109/tmi.2026.3687158

## Bridging the Objective Gap: A Unified Pre-Training Framework for Few-Shot Medical Image Segmentation

- 来源 WR-036 · 近邻领域 · abstract-only · WR-036 #053，报告第 29 页。书目与摘要，会议摘要，Drift-Gap
- 惯例 区分稠密匹配失配和适配引起的表征漂移。
- 反例与边界 证据针对原型匹配流程。
- 可比性 医学分割方向的BOG-Pretrain，区分稠密匹配失配和适配引起的表征漂移。
https://www.ijcai.org/proceedings/2026/112

## Anatomy-Anchored Self-Supervision: Distilling Vision Foundation Models for Invariant Ultrasound Representation

- 来源 WR-036 · 近邻领域 · full-text · WR-036 #054，报告第 29 页。本地核对正文选段，表 2 的 UDIAT-B 组件与扰动分解
- 惯例 以解剖区域为锚进行蒸馏和局部恢复。
- 反例与边界 区域生成器用过图像与掩膜对。
- 可比性 超声方向的AnaUS，以解剖区域为锚进行蒸馏和局部恢复。
https://papers.miccai.org/miccai-2026/0053-Paper1980.html

## Register and [CLS] tokens induce a decoupling of local and global features in large ViTs

- 来源 WR-036 · 通用证据 · abstract-only · WR-036 #059，报告第 30 页。书目与摘要，主会摘要，局部与全局特征分析
- 惯例 分析寄存器及 CLS 对局部和全局特征的影响。
- 反例与边界 注意力图外观不足以说明局部信息的用途。
- 可比性 通用视觉方向的寄存器再检验，分析寄存器及 CLS 对局部和全局特征的影响。
https://proceedings.neurips.cc/paper_files/paper/2025/hash/01bcbd34b02f3da9700a3ddd0480c156-Abstract-Conference.html

## SINDER: Repairing the Singular Defects of DINOv2

- 来源 WR-036 · 通用证据 · full-text · WR-036 #061，报告第 31 页。书目与摘要，摘要、奇异方向分析与下游验证。WR-043 本地核对。ECCV 正文选读，算法 1、§5、表 2–4。
- 惯例 通过受约束的微调削弱异常特征方向，评估冻结修复后骨干的分类、分割与深度估计。
- 反例与边界 需要微调，作者报告 V100 约 6 小时。不能外推到小骨干和血细胞。
- 可比性 通用视觉方向的SINDER，分析权重中的奇异方向并微调修复。
https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/1055_ECCV_2024_paper.php

## INSID3: Training-Free In-Context Segmentation with DINOv3

- 来源 WR-036 · 通用证据 · full-text · WR-036 #062，报告第 31 页。本地核对正文选段，补充材料 A.1 与表 4，SPair-71k
- 惯例 用噪声输入估计位置子空间并去偏。
- 反例与边界 对伪影训练来源的解释仍属假说。
- 可比性 通用视觉方向的INSID3，用噪声输入估计位置子空间并去偏。
https://openaccess.thecvf.com/content/CVPR2026/html/Cuttano_INSID3_Training-Free_In-Context_Segmentation_with_DINOv3_CVPR_2026_paper.html

## DenseDINO: Boosting Dense Self-Supervised Learning with Token-Based Point-Level Consistency

- 来源 WR-036 · 通用证据 · full-text · WR-036 #063，报告第 31 页。本地核对正文选段，表 1，DINO* 与 DenseDINO 的 300 轮结果。WR-043 本地核对。IJCAI 正文选读，§4.1–4.3、表 1–3、图 5。
- 惯例 在视图重叠区域设置对应的参考点，同时优化整图与点级一致性。
- 反例与边界 表 2 正文把 58.8 写成 58，按表列数值。裁剪尺度变化不等同于单独开关局部损失。
- 可比性 通用视觉方向的DenseDINO，用跨视图同一点的对应关系监督图块。
https://www.ijcai.org/proceedings/2023/188

## Near, far: Patch-ordering enhances vision foundation models' scene understanding

- 来源 WR-036 · 通用证据 · full-text · WR-036 #064，报告第 31 页。书目与摘要，会议摘要，patch 邻居排序。WR-043 本地核对。ICLR 2025 正文选读，§4、表 2、4、7，与 arXiv v1 对读。
- 惯例 在已有视觉骨干上继续训练，通过可微排序约束教师与学生的局部近邻次序。
- 反例与边界 早期预印本和正式版摘要数字不同。额外训练会更新骨干。约 19 GPU 小时是作者硬件下的开销。
- 可比性 通用视觉方向的NeCo，通过师生邻居排序进行图块后训练。
https://proceedings.iclr.cc/paper_files/paper/2025/hash/fbc9981dd6316378aee7fd5975250f21-Abstract-Conference.html

## Learning Sparse Visual Representations via Spatial-Semantic Factorization

- 来源 WR-036 · 通用证据 · abstract-only · WR-036 #067，报告第 32 页。书目与摘要，PMLR 306 摘要
- 惯例 以低秩分解区分语义身份和空间分布。
- 反例与边界 结果依赖容量和读出协议。
- 可比性 通用视觉方向的STELLAR，以低秩分解区分语义身份和空间分布。
https://proceedings.mlr.press/v306/zhao26t.html

## Are Object-Centric Representations Better at Compositional Generalization?

- 来源 WR-036 · 相同约束 · abstract-only · WR-036 #068，报告第 32 页。书目与摘要，PMLR 306 摘要
- 惯例 在可控场景中留出未见属性组合。
- 反例与边界 场景难度和数据量改变结论。
- 可比性 通用视觉方向的组合泛化测试，在可控场景中留出未见属性组合。
https://proceedings.mlr.press/v306/kapl26b.html

## Simplifying DINO via Coding Rate Regularization

- 来源 WR-036 · 通用证据 · full-text · WR-036 #069，报告第 32 页。书目与摘要，PMLR 267 摘要。WR-043 本地核对。ICML 正文选读，表 1–3、图 4、附录 F。
- 惯例 以表征对齐和编码率正则重新设计训练目标，分别和 DINO、DINOv2 对照。
- 反例与边界 图 4 的 COCO 训练稳定性比较也用 DINO 与 SimDINO。目标整体替换不单独检验 KoLeo。
- 可比性 通用视觉方向的SimDINO，以显式编码率正则简化自蒸馏目标。
https://proceedings.mlr.press/v267/wu25ar.html

## You Don’t Need Domain-Specific Data Augmentations When Scaling Self-Supervised Learning

- 来源 WR-036 · 通用证据 · full-text · WR-036 #072，报告第 33 页。书目与摘要，主会摘要。WR-043 本地核对。NeurIPS 正文选读，§1、图 1–3、表 1–4、§5。
- 惯例 区分独立增强、共享增强、仅裁剪缩放和仅裁剪，并核查数据规模与训练时间对结果的影响。
- 反例与边界 引言中的至少 10 分援引旧工作。Shared 与删除全部增强不同，不能推出血细胞短训的方向。
- 可比性 通用视觉方向的仅裁剪的 DINOv2，比较只做裁剪和常规增强的规模效应。
https://proceedings.neurips.cc/paper_files/paper/2024/hash/d2964af7bd4e891297a39dc9085fa754-Abstract-Conference.html

## Franca: Nested Matryoshka Clustering for Scalable Visual Representation Learning

- 来源 WR-036 · 通用证据 · full-text · WR-036 #073，报告第 33 页。网页端正文选读，图 4，压缩分析
- 惯例 通过嵌套聚类监督不同长度的特征前缀。
- 反例与边界 原始 DINOv2 未针对直接截断训练。
- 可比性 通用视觉方向的Franca，通过嵌套聚类监督不同长度的特征前缀。
https://openaccess.thecvf.com/content/CVPR2026/html/Venkataramanan_Franca_Nested_Matryoshka_Clustering_for_Scalable_Visual_Representation_Learning_CVPR_2026_paper.html

## Improving 2D Feature Representations by 3D-Aware Fine-Tuning

- 来源 WR-036 · 近邻领域 · full-text · WR-036 #074，报告第 33 页。网页端正文选读，正文方法、附录 A
- 惯例 以三维高斯表示和重渲染建立跨视图对应。
- 反例与边界 几何信息与配准质量影响结果。
- 可比性 三维场景方向的三维感知微调，以三维高斯表示和重渲染建立跨视图对应。
https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/176_ECCV_2024_paper.php

## DINO-Tracker: Taming DINO for Self-Supervised Point Tracking in a Single Video

- 来源 WR-036 · 近邻领域 · full-text · WR-036 #075，报告第 33 页。网页端正文选读，补充材料中 DINO 对应与光流
- 惯例 联合 DINO 对应和光流进行单视频适配。
- 反例与边界 有测试时优化成本。
- 可比性 视频跟踪方向的DINO-Tracker，联合 DINO 对应和光流进行单视频适配。
https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/3799_ECCV_2024_paper.php

## Dinomaly: The Less Is More Philosophy in Multi-Class Unsupervised Anomaly Detection

- 来源 WR-036 · 近邻领域 · full-text · WR-036 #076，报告第 34 页。网页端正文选读，引言、组件实验
- 惯例 比较噪声瓶颈、注意力及重建损失。
- 反例与边界 主要检验下游重建流程。
- 可比性 工业异常方向的Dinomaly，比较噪声瓶颈、注意力及重建损失。
https://openaccess.thecvf.com/content/CVPR2025/html/Guo_Dinomaly_The_Less_Is_More_Philosophy_in_Multi-Class_Unsupervised_Anomaly_CVPR_2025_paper.html

## Fine-Grained DINO Tuning with Dual Supervision for Face Forgery Detection

- 来源 WR-036 · 近邻领域 · abstract-only · WR-036 #077，报告第 34 页。书目与摘要，摘要与双任务设计
- 惯例 将操作类型与真伪识别联合监督。
- 反例与边界 引入额外操作类型标签。
- 可比性 图像取证方向的DFF-Adapter，将操作类型与真伪识别联合监督。
https://ojs.aaai.org/index.php/AAAI/article/view/38275

## A Likelihood Ratio-Based Approach to Segmenting Unknown Objects

- 来源 WR-036 · 近邻领域 · full-text · WR-036 #078，报告第 34 页。本地核对正文选段，表 4，DINOv2 评分对照
- 惯例 用外接估计器和似然比分数融合未知物证据。
- 反例与边界 离群监督来源会影响横向比较。
- 可比性 开放集分割方向的未知物分割，用外接估计器和似然比分数融合未知物证据。
https://doi.org/10.1007/s11263-025-02509-0

## Evolved Hierarchical Masking for Self-Supervised Learning

- 来源 WR-036 · 通用证据 · abstract-only · WR-036 #079，报告第 34 页。书目与摘要，期刊摘要，DOI 10.1109/TPAMI.2024.3490776
- 惯例 让训练掩码随学习进度从纹理过渡到语义。
- 反例与边界 优化日程和掩码集合都影响结果。
- 可比性 通用视觉方向的层级掩码，让训练掩码随学习进度从纹理过渡到语义。
https://doi.org/10.1109/tpami.2024.3490776

## SkySense: A Multi-Modal Remote Sensing Foundation Model Towards Universal Interpretation for Earth Observation Imagery

- 来源 WR-036 · 领域版图 · full-text · WR-036 #085，报告第 35 页。网页端正文选读，图 3，多粒度对比
- 惯例 地理对齐后联合多粒度与跨模态学习。
- 反例与边界 同属 DINO 技术路线不能推出使用某个 Meta 检查点。
- 可比性 遥感方向的SkySense，地理对齐后联合多粒度与跨模态学习。
https://openaccess.thecvf.com/content/CVPR2024/html/Guo_SkySense_A_Multi-Modal_Remote_Sensing_Foundation_Model_Towards_Universal_Interpretation_CVPR_2024_paper.html

## Optimal Transport Aggregation for Visual Place Recognition

- 来源 WR-036 · 领域版图 · full-text · WR-036 #087，报告第 36 页。网页端正文选读，图 1 与聚合方法
- 惯例 使用最优传输聚合局部特征。
- 反例与边界 描述符维度与检索协议影响比较。
- 可比性 地点识别方向的SALAD，使用最优传输聚合局部特征。
https://openaccess.thecvf.com/content/CVPR2024/html/Izquierdo_Optimal_Transport_Aggregation_for_Visual_Place_Recognition_CVPR_2024_paper.html

## Sonata: Self-Supervised Learning of Reliable Point Representations

- 来源 WR-036 · 领域版图 · full-text · WR-036 #088，报告第 36 页。网页端正文选读，正文动机与 CVPR 主会目录
- 惯例 分析高度、法向及监督尺度产生的捷径。
- 反例与边界 原生点云训练，不能等同于直接迁移图像权重。
- 可比性 三维点云方向的Sonata，分析高度、法向及监督尺度产生的捷径。
https://openaccess.thecvf.com/content/CVPR2025/html/Wu_Sonata_Self-Supervised_Learning_of_Reliable_Point_Representations_CVPR_2025_paper.html

## Depth Anything: Unleashing the Power of Large-Scale Unlabeled Data

- 来源 WR-036 · 领域版图 · full-text · WR-036 #089，报告第 36 页。网页端正文选读，方法中教师初始化与语义辅助
- 惯例 以标注和无标注数据学习单目深度。
- 反例与边界 使用 DINOv2 作骨干，与纯自监督模型分开。
- 可比性 单目深度方向的Depth Anything V1，以标注和无标注数据学习单目深度。
https://openaccess.thecvf.com/content/CVPR2024/html/Yang_Depth_Anything_Unleashing_the_Power_of_Large-Scale_Unlabeled_Data_CVPR_2024_paper.html

## Foundation Model for Endoscopy Video Analysis via Large-scale Self-supervised Pre-train

- 来源 WR-036 · 领域版图 · abstract-only · WR-036 #090，报告第 36 页。arXiv 2306.16741 摘要，另核 MICCAI 2023 出版记录。
- 惯例 同一视频内构造不同空间和帧率的视图。
- 反例与边界 属于视频自蒸馏，未确认加载 DINOv2 权重。
- 可比性 内镜方向的Endo-FM，同一视频内构造不同空间和帧率的视图。
https://doi.org/10.1007/978-3-031-43996-4_10

## General Methods Make Great Domain-specific Foundation Models: A Case-study on Fetal Ultrasound

- 来源 WR-036 · 领域版图 · full-text · WR-036 #091，报告第 37 页。本地核对正文选段，摘要，图 1
- 惯例 用已有 DINOv2 配方进行领域预训练。
- 反例与边界 整套配方的成绩不能分解单个增强或正则贡献。
- 可比性 超声方向的胎儿超声 DINOv2，用已有 DINOv2 配方进行领域预训练。
https://papers.miccai.org/miccai-2025/0370-Paper4487.html

## DINO Adapted to X-Ray (DAX): Foundation Models for Intraoperative X-Ray Imaging

- 来源 WR-036 · 领域版图 · full-text · WR-036 #092，报告第 37 页。本地核对正文选段，图 1，训练配置与下游任务
- 惯例 针对术中成像条件从头训练 DINO。
- 反例与边界 不能直接外推到胸片或其他采集系统。
- 可比性 放射影像方向的DAX，针对术中成像条件从头训练 DINO。
https://papers.miccai.org/miccai-2025/0241-Paper0521.html

## Understanding Geometric Representations in Self-Supervised Vision Transformers via Subspace Intervention

- 来源 WR-036 · 相同约束 · full-text · WR-036 #095，报告第 37 页。本地核对正文选段（预印本，另核正式出版信息），图 5、6，表 1，ECCV 卷 XXIX
- 惯例 在线性探针上截断奇异方向，比较不同层。
- 反例与边界 峰值层编号限于特定模型和任务。
- 可比性 通用视觉方向的几何子空间干预，在线性探针上截断奇异方向，比较不同层。
https://doi.org/10.1007/978-3-032-37627-5_20

## Learning Accurate Segmentation Purely from Self-Supervision

- 来源 WR-036 · 通用证据 · full-text · WR-036 #096，报告第 38 页。本地核对正文选段（预印本，另核正式出版信息），方法与实验，ECCV 卷 LXVIII
- 惯例 迭代图块聚类并以细化伪标签训练分割头。
- 反例与边界 前景显著性不等于小目标检出。
- 可比性 图像分割方向的Selfment，迭代图块聚类并以细化伪标签训练分割头。
https://doi.org/10.1007/978-3-032-37152-2_26

## Towards Foundation Models for 3D Scene Understanding: Instance-Aware Self-Supervised Learning for Point Clouds

- 来源 WR-036 · 近邻领域 · full-text · WR-036 #029，报告第 24 页。网页端正文选读，图 1，室内及室外分割表
- 惯例 用几何偏移预测强化同类物体的实例区分。
- 反例与边界 解码器和聚类也影响实例分割。
- 可比性 三维点云方向的PointINS，用几何偏移预测强化同类物体的实例区分。
https://openaccess.thecvf.com/content/CVPR2026/html/Yang_Towards_Foundation_Models_for_3D_Scene_Understanding_Instance-Aware_Self-Supervised_Learning_CVPR_2026_paper.html

## Into the Rabbit Hull: From Task-Relevant Concepts in DINO to Minkowski Geometry

- 来源 WR-036 · 通用证据 · abstract-only · WR-036 #065，报告第 31 页。书目与摘要，会议摘要，任务相关概念
- 惯例 用过完备字典研究任务相关概念。
- 反例与边界 概念激活相关性不能单独证明因果。
- 可比性 通用视觉方向的Rabbit Hull，用过完备字典研究任务相关概念。
https://proceedings.iclr.cc/paper_files/paper/2026/hash/fa68d2dfd8eb6202e7902586197f7629-Abstract-Conference.html

## The Extra Tokens Matter: Disentangled Representation Learning with Vision Transformers

- 来源 WR-036 · 通用证据 · abstract-only · WR-036 #066，报告第 32 页。书目与摘要，PMLR 306 摘要
- 惯例 以多视图约束和多阶段聚合分解附加 token 的语义。
- 反例与边界 解耦指标与任务表现应分开解释。
- 可比性 通用视觉方向的XTRA，以多视图约束和多阶段聚合分解附加 token 的语义。
https://proceedings.mlr.press/v306/tang26s.html

## ExPLoRA: Parameter-Efficient Extended Pre-Training to Adapt Vision Transformers under Domain Shifts

- 来源 WR-036 · 近邻领域 · abstract-only · WR-036 #070，报告第 32 页。书目与摘要，PMLR 267 摘要与 PEFT 消融
- 惯例 在目标域无标注预训练中使用低秩适配并解冻少量层。
- 反例与边界 可训练参数量不等于总计算开销。
- 可比性 遥感方向的ExPLoRA，在目标域无标注预训练中使用低秩适配并解冻少量层。
https://proceedings.mlr.press/v267/khanna25a.html

## Towards Seamless Adaptation of Pre-trained Models for Visual Place Recognition

- 来源 WR-036 · 领域版图 · full-text · WR-036 #086，报告第 36 页。网页端正文选读，图 1、附录图 6
- 惯例 将全局地点检索和局部匹配结合。
- 反例与边界 有监督适配，另有重排开销。
- 可比性 地点识别方向的SelaVPR，将全局地点检索和局部匹配结合。
https://iclr.cc/virtual/2024/poster/18569

## CrIBo: Self-Supervised Learning via Cross-Image Object-Level Bootstrapping

- 来源 WR-043 · 通用证据 · full-text · WR-043 本地核对。ICLR 正文选读，§3，表 1–5。
- 惯例 用跨视图联合聚类形成对象，结合记忆库做跨图对象自蒸馏，保留全图损失。
- 反例与边界 多物体自然场景的对象匹配有收益，不能据此认定血涂片的对象能被可靠分开。
- 可比性 多目标图像中，跨图对象对应能否改善局部表征？
https://proceedings.iclr.cc/paper_files/paper/2024/file/cc8c6b9d89f7a898a29f58869b238e46-Paper-Conference.pdf

## Current Pathology Foundation Models are unrobust to Medical Center Differences

- 来源 WR-043 · 近邻领域 · full-text · WR-043 本地核对。arXiv 正文选读，§3.1、§5、式 1、表 2。
- 惯例 以同类和同中心近邻数的比值描述邻域组成，另训练分类器识别癌种和中心。
- 反例与边界 近邻同类与同中心计数比依赖抽样与基率。两个任务的准确率差无法衡量来源对下游错误的因果贡献。
- 可比性 同一组织病理队列中，近邻更常共享癌种还是医疗中心？
https://arxiv.org/abs/2501.18055

## Learning from Noisy Labels for Long-tailed Data via Optimal Transport

- 来源 WR-043 · 相同约束 · full-text · WR-043 本地核对。arXiv 正文选读，§1、§4.1、表 1。
- 惯例 在有长尾和错标的数据上比较不同筛选准则及最优传输标签分配。
- 反例与边界 不能由合成类别噪声推定医生的缺标机制，也不能把小损失与干净标签等同。
- 可比性 类别不平衡如何影响噪声标签的筛选？
https://arxiv.org/abs/2408.03977

## SatDINO: A Deep Dive into Self-Supervised Pretraining for Remote Sensing

- 来源 WR-043 · 通用证据 · full-text · WR-043 本地核对。arXiv 正文选读，§3、表 2 和表 8。
- 惯例 用多尺度视图、均匀采样及预测地面采样距离的辅助目标预训练卫星图像模型。
- 反例与边界 §3 的辅助目标从图像预测地面采样距离，推理无需外部距离元数据。没有在血涂片上评测。
- 可比性 同一地物成像比例改变时，遥感特征如何保持稳定？
https://arxiv.org/abs/2508.21402

## Soft Equivariance Regularization for Invariant Self-Supervised Learning

- 来源 WR-043 · 通用证据 · full-text · WR-043 本地核对。ICLR 2026 正文选读，§3–4、表 2、10–11，报告幻灯片 16–18。
- 惯例 在中间层约束空间特征随已知几何变换而变，另测全局表示的分类性能。
- 反例与边界 显式几何变换和真实染色变化的语义不同。该研究不构成光度不变性对血细胞有害的证据。
- 可比性 如何保留位置和方向线索，同时让整体分类对几何变换稳定？
https://proceedings.iclr.cc/paper_files/paper/2026/file/3be6511c8f56d0dca4b5ed59fdf9b2f4-Paper-Conference.pdf

## Benchmarking Self-Supervised Learning on Diverse Pathology Datasets

- 来源 WR-043 · 近邻领域 · full-text · WR-043 本地核对。CVPR 正文选读，§3–5、训练配置与分类和实例分割对照。
- 惯例 用组织病理切片预训练多种骨干，比较线性读出、微调、少标签条件和实例分割。
- 反例与边界 骨干和训练配置有别，等效轮次不保证计算量相同。病理结果仅用来界定类比。
- 可比性 在组织病理上，改变自监督方法和改变训练来源的作用能否区分？
https://openaccess.thecvf.com/content/CVPR2023/html/Kang_Benchmarking_Self-Supervised_Learning_on_Diverse_Pathology_Datasets_CVPR_2023_paper.html

## SparseDet: Improving Sparsely Annotated Object Detection with Pseudo-positive Mining

- 来源 WR-043 · 通用证据 · full-text · WR-043 本地核对。ICCV 正文选读，图 1、§3–4、表 1 及多种缺标划分。
- 惯例 挖掘潜在漏标区域，用双视图一致性监督这些区域，并保留已知前景与背景的监督。
- 反例与边界 人工删框与医生按目标选择性标注存在区别，具体涨幅须注明缺标协议。
- 可比性 存在漏标目标时，检测器会怎样学习未知区域？
https://openaccess.thecvf.com/content/ICCV2023/html/Suri_SparseDet_Improving_Sparsely_Annotated_Object_Detection_with_Pseudo-positive_Mining_ICCV_2023_paper.html

