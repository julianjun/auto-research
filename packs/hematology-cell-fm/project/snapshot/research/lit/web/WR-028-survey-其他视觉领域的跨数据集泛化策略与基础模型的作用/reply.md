# 血细胞以外的视觉跨数据集泛化｜截至 2026-12-12

|任务|重复出现的做法及采用证据|同协议内可比的外测高值|近 12 个月另查所得，不代表最高|FM 的支持与反例|
|---|---|---|---|---|
|图像分类|源域混训、增强、权重平均、冻结提特征或源微调。PlantCLEF 2026 有说明的 8 队至少 7 队主用 FM，限该赛 〔[F3](https://ceur-ws.org/Vol-4283/paper320.pdf)、[F4](https://ceur-ws.org/Vol-4283/paper351.pdf)〕。|自然图像 ImageNet→V2，冻结同规格 ViT-L/14 加源线性头，DINOv2 78.0%、CLIP 75.3% 〔[G4](https://arxiv.org/abs/2304.07193)〕。眼底 APTOS→MESSIDOR-2，三方案二分类 AUROC 最高 MedSigLIP 0.915 〔[N1](https://pmc.ncbi.nlm.nih.gov/articles/PMC13128382/)〕。|2026-12-01 预印本，固定 DINOv3 只改头的训练，PACS 留域均值 92.5→94.7，内层也留域选模 〔[G7](https://arxiv.org/abs/2612.01377)〕。|强 FM 与优化可互补。眼底 RETFound 0.697 低于 EfficientNet 的 0.745 〔[N1](https://pmc.ncbi.nlm.nih.gov/articles/PMC13128382/)〕。遥感 RESISC45→UCMerced 同表全调 ImageNet ResNet-50 86.41% 高于 CLIP 73.36% 〔[G6](https://arxiv.org/abs/2605.29330)〕。|
|目标检测|源框监督、几何和颜色增强、候选二次分类、集成。病理也用中心热图。MIDOG 2022 的 9 队均用几何增强 〔[D3](https://doi.org/10.1016/j.media.2024.103155)〕。|真街景八类 mAP50，Cityscapes→BDD100K，VLTDet 39.6，SAM 37.2，常规 30.8。换成 BDD100K→ACDC 后 SAM 37.1 最高 〔[D2](https://openaccess.thecvf.com/content/ACCV2024/papers/Hummer_Strong_but_simple_A_Baseline_for_Domain_Generalized_Dense_Perception_ACCV_2024_paper.pdf)〕。|2026-12-08 有散焦增强预印本，仅核到摘要 〔[D10](https://arxiv.org/abs/2612.13333)〕。10-26 的 GIFT 四天气 59.4，选模待核 〔[D9](https://arxiv.org/abs/2610.35374)〕。|同检测器更换初始化，CLIP 在四天气增 2.6–5.5 点 〔[D1](https://openaccess.thecvf.com/content/CVPR2023/papers/Vidit_CLIP_the_Gap_A_Single_Domain_Generalization_Approach_for_Object_CVPR_2023_paper.pdf)〕。真实 BDD→ACDC，VLTDet 34.5 低于常规 35.7。病理盲测 KongNet F1 0.740 高于 RF-DETR 0.693，训练数据不同 〔[D2](https://openaccess.thecvf.com/content/ACCV2024/papers/Hummer_Strong_but_simple_A_Baseline_for_Domain_Generalized_Dense_Perception_ACCV_2024_paper.pdf)、[D4](https://arxiv.org/abs/2606.07368)、[D6](https://doi.org/10.1016/j.media.2026.104233)、[D7](https://link.springer.com/chapter/10.1007/978-3-032-25180-0_11)〕。|
|语义分割|源像素标注、合成城市场景、外观随机化、参数平均、预训练编码器配分割头或低秩适配 〔[S1](https://openaccess.thecvf.com/content/ICCV2023W/OODCV/papers/Termohlen_A_Re-Parameterized_Vision_Transformer_ReVT_for_Domain-Generalized_Semantic_Segmentation_ICCVW_2023_paper.pdf)、[S2](https://openaccess.thecvf.com/content/ICCV2023/papers/Chattopadhyay_PASTA_Proportional_Amplitude_Spectrum_Training_Augmentation_for_Syn-to-Real_Domain_Generalization_ICCV_2023_paper.pdf)、[S3](https://openaccess.thecvf.com/content/CVPR2024/papers/Wei_Stronger_Fewer__Superior_Harnessing_Vision_Foundation_Models_for_Domain_CVPR_2024_paper.pdf)、[S4](https://arxiv.org/abs/2508.01667)、[S6](https://arxiv.org/abs/2611.14519)〕。|同一真实街景表 Cityscapes→ACDC，VLTSeg 73.3、SAM 60.5、SegFormer 58.6 mIoU 〔[D2](https://openaccess.thecvf.com/content/ACCV2024/papers/Hummer_Strong_but_simple_A_Baseline_for_Domain_Generalized_Dense_Perception_ACCV_2024_paper.pdf)〕。医学独立外集 ETIS 的 Dice 为 0.6984 对 0.6321 〔[S6](https://arxiv.org/abs/2611.14519)〕。|2026-11-10 医学预印本区分冻结、低秩和全调 〔[S6](https://arxiv.org/abs/2611.14519)〕。9 月正式论文的另一套息肉外测中 PraNet Dice 0.8288，前三差异未确证 〔[N3](https://link.springer.com/article/10.1007/s10278-026-02268-5)〕。|同一 DINOv2-S 只训线性头在 ETIS 为 0.4947，做源 LoRA 才超过 U-Net，边界分仍低 〔[S6](https://arxiv.org/abs/2611.14519)〕。街景 Rein 部分参数参照外测选，不按严格直测排 〔[S3](https://openaccess.thecvf.com/content/CVPR2024/papers/Wei_Stronger_Fewer__Superior_Harnessing_Vision_Foundation_Models_for_Domain_CVPR_2024_paper.pdf)〕。|
|实例分割|前景和边界预测后拆分、分水岭、检测器自动给框、流场或直接掩膜。MoNuSeg 2018 中 21/32 用 U-Net 变体 〔[I4](https://pmc.ncbi.nlm.nih.gov/articles/PMC10439521/)〕。|**严格跨库无法排名**。相对直接的显微留库证据为 LIVECell 上 CellSAM 0.40、Cellpose 0.13 F1，开发过程待核 〔[I1](https://www.nature.com/articles/s41592-025-02879-w)〕。街景 SYNTHIA→Cityscapes 源行实例 mAP 22.0 〔[I3](https://openaccess.thecvf.com/content/ICCV2023/papers/Saha_EDAPS_Enhanced_Domain-Adaptive_Panoptic_Segmentation_ICCV_2023_paper.pdf)〕。|2026-07 显微复评与病理核融合分别有混合训练源、测试排序和派生数据问题 〔[N5](https://www.mdpi.com/2313-433X/12/7/297)、[N9](https://www.mdpi.com/2306-5354/13/8/886)〕。|自动提示可能有益，未分离数据、检测头与 SAM。自然图像同一检测器出框时，SAM 的 COCO mask AP 46.5 低于 ViTDet 51.0，上游已获目标监督 〔[I2](https://openaccess.thecvf.com/content/ICCV2023/papers/Kirillov_Segment_Anything_ICCV_2023_paper.pdf)〕。|

**结论边界。** 表中“最高”只指对应原表和条件下的点估计。高分、较小落差、采用者较多是三件事。较强的归因线索来自固定其余流程的局部消融。跨架构、预算或标签授权同时改变的，只能回答系统表现。未发现能对四项任务做统一排名或给出行业采用率的分母。所有结论限文中数据，不是血细胞实证。

记录索引按 F（采用样本）、G（分类与通用复评）、D（检测）、S（语义）、I（实例）和 N（邻域）编号，末尾共 50 篇。编号服务于定位，唯一检索主线见每篇 track。

## 1　检索覆盖与分流

检索日在多伦多当地为 **2026 年 12 月 12 日**。近一年取 2025-12-13 至 2026-12-12，个别搜索从 12 月 11 或 12 日宽取后按文献日期判定。以 2023 年起为重点，向前追到 MoNuSeg、自然图像复采、DomainBed、WILDS、CLIP 与测试时提示。按任务、协议、相近成像条件和通用复评独立起检，再交叉查证。下表给代表性实际检索串，后续 D、S、N 节保留各路更详细的查询和排除项。公开网页全文定向核查，未做付费数据库穷尽检索，不以搜索引擎的抓取日期充当发表日。

|路线|实际检索式摘录|来源与双向追查|排除与仍缺|
|---|---|---|---|
|field 任务入口| `image classification benchmark challenge natural image recognition ImageNet competition methods teams classification`、`instance segmentation benchmark challenge street scenes objects methods CVPR teams`、`nuclei instance segmentation pathology benchmark challenge methods teams top solutions MoNuSeg challenge cell nuclei segmentation Table 2018`、`2025 image classification competition challenge CVPR solutions winning teams approach table classification FGVC 2025 site:openaccess.thecvf.com` |CVF、ImageCLEF、CEUR、PMC、Grand Challenge。细粒度识别补追 PlantCLEF 总结和队报 F1→F2、F3→F4。MoNuSeg I4 对照后来复评 N9。MIDOG 历届报告 D3→D4→D6–7|排除把 Open-set 未知类别当同标签跨库、把同队多次提交当论文。自然分类样本偏植物，比赛高名次与自愿供稿有选择偏差。|
|protocol 同协议| `domain generalization datasets ImageNet replication strong ERM failed to reproduce single-source multi-source leave-one-domain-out PACS`、`domain adaptive instance segmentation Cityscapes Foggy Cityscapes COCO AP table model selection MaskRCNN Synthia EDAPS source only`、`site:arxiv.org TPT Test Time Prompt Tuning zero shot generalization ImageNet-a v2 64 views Table 1` |CVF、OpenReview、arXiv、官方仓库。由适应回查源行 I3、D5、S4，由 G13 回查未更新的 CoOp，由零样本 SAM 追上游 ViTDet；G3、G12 追是否用各列最优。|像素 mIoU、全景 PQ 不能填实例 AP。开放世界 UVO、换新类识别、目标拟合线性头另处理。缺自然实例固定直测的强同口径权重消融。|
|neighbor 邻近场景| `earth observation transfer learning geographical sensor cross dataset benchmark classification SSL data leakage field 2025 remote sensing transfer site:arxiv.org EarthShift`、`"cell segmentation" SAM generalist unseen datasets cellpose-sam micro sam generalization external zero-shot cell nuclei site:pmc.ncbi.nlm.nih.gov OR site:nature.com` |Nature、PMC、期刊全文、GitHub。G5→G6、N8 查区域和传感器，I1→N5 查显微，N2→N1 查眼底，N7 查同标本重拍。|同标本重拍未换患者。混有血液细胞的训练或测试集不作纯非血液定量主证据。放射分类限于乳腺摄影补证，独立胸片框检测与同病人重复采集排除证据不足。|
|general 基准及反向证据| `strong ERM baseline pretraining vs domain generalization DomainBed DINOv2 CLIP SWAD PACS DomainNet source model selection frozen rebasing 2025`、`"DomainBed" "unable to reproduce" domain generalization reproduction reported performance ID hyperparameter algorithm`、`ImageNet-V2 effective robustness negative transfer data contamination CLIP finetuning WISE-FT DINOv2 results ImageNet OOD test` |ICLR、NeurIPS、PMLR、CVF、GitHub。G1→G2/G7/G8，G9→G10/G3，G4→G11；回查早期评测定义、原表、附录与选模代码。|未找到可证明所有 FM 均无泄漏的数据清单。对齐难度与样本重复分开，G8 的未复现伴随配方差异。|
|近一年单查| `site:arxiv.org after:2025-12-11 "domain generalization" "domainbed" classification benchmarks 2026 pre-training independent evaluation reproduction models DINOv3 ERM++`、`site:arxiv.org/abs after:2025-12-12 robustness to distribution shifts ImageNet fine tuning ImageNet-V2 CLIP WISE-FT 2026`、`instance segmentation domain generalization 2026 after:2025-12-12 "instance segmentation" synthetic to real direct real-world unseen instance segmentation benchmark object segmentation UDA street scenes` |近期核到 G6–8、G12、F3–4、D4–10、S4/S6、N1/N3/N5/N7–9 等。F3 为工作论文集，G6/7/12、S6 等按预印本处理。|近一年补搜也会返回旧稿，按首发或正式版日期说明。商店遮挡补全与可见实例标签不同，不进同表。无命中不代表不存在。|

### 判据与记号

- **主表直测**要求 A 有对应任务训练（包括只训头），只用 A 决定参数、提示、阈值、归一化模板、早停和后处理。锁定后 B 逐例预测。固定裁剪、单图标准化、固定多视图平均和仅 A 的支持库可接受。标明“源验证明示”与“末轮固定，开发日志未全核”两档。原文明确的流程按文献计，不代表逐次运行取证。明确借用第三域验证、只见源行但选模不明和明确用 B 分开。
- **独立跨库**与**同基准留域**分开。VLCS 由四个库组成，PACS/DomainNet 主要是域风格留出，WILDS 的医院或时期是同库留域。随机划分只提供 A 或集内成绩。若开发域 C 不属于训练域，写成 A 训练、C 验证、B 测试。对 B 的标签参与划分或评估不自动算模型获益，但据此挑方案、使用目标统计量或用 B 训练任一模块就改变协议。
- **目标信息**分成无标注批量适应、单例或在线更新、B 校准、目标少样本、目标监督、测试标签选模。开放词表描述标签空间，无源任务训练描述训练历史，两者均不保证未见 B。固定测试时增强与梯度适应虽同缩写 TTA，按有无跨例统计或更新区分。
- **FM 的操作分类。** 确有可作为多用途表征或提示接口、跨任务或广域迁移而预训练的权重，且进入主系统，才计主用。通用视觉自监督 DINO/DINOv2/DINOv3，图文 CLIP 家族，提示式 SAM，医学或遥感的 RETFound、MedSigLIP、领域预训练模型另标。常规 ImageNet-1K/21K/22K 监督初始化单列，即使可迁移。单任务成品如 Cellpose 通用版、用途不清的专用权重标边界，不凭架构自动计。CellSAM 按系统中的 SAM 判，单一检测头叫 DINO 不代表用自监督 DINO。预训练教师、伪标注器、图像生成器、试过未提交与只作对照均不充当部署主干。分类口径会影响频率，故同时保留权重来源。
- **审计深度与读表。** 文中“作者”指论文自述，“表”指显示值，“重算”与“判定”是本文处理。未写清即未知。记录的 full-text 表示查到并读了相关正文、原表和可得方法段，full-text+code 额外查看具体实现或配置，均非从头重跑；摘要只供追踪。真实库、人工改图、同病人重扫与同库随机样本不合并。百分数相减是百分点，0–1 指标保持原尺度。只在同一模型、同一标签及同一指标上算 A−B；“最差域”限该行给出的目标。无方差不加显著性结论，未显著也不作等效判定。

## 2　领域 × 任务 × 泛化策略

以下是原文反复出现的方案，不是按数量排序。理由来自作者说明或可直接从任务定义得出，跨论文归纳标“判”。“近期”指本次可核新记录，表后每个编号可回到原表和文末题录。

|领域、任务|模型来源|实际改变哪一步，需要什么|采用原因和同条件证据|边界、反例及近期记录|
|---|---|---|---|---|
|自然识别、病理分类|从头 DenseNet、常规 ImageNet ResNet|把多个有标签源拼池或均衡取样，ERM 最小化平均损失。域对齐另需域编号，Group DRO 加重高损失组|简单、能统一训练预算。G1 源验证 PACS 的 ERM 85.7 与 CORAL 86.0 接近，G5 医院 ERM 70.3 居四方法首|G5 的域外验证额外用一家医院。G8 的新正则改善部分难域，未全胜|
|自然分类|常规监督、CLIP、DINOv2/3|冻结提取特征、源线性探针、全调、限调注意力、热身后解冻。需 A 标签|减少遗忘和训练成本。G2 表2–3分别改更新范围和初始化，G7 冻结后只改分类策略|G7 源内选模时两个 PACS 域反降。G11 显示预训练难对齐样本仍难，G12 未全面超过权重平均|
|自然图像、遥感分类|CLIP 与常规预训练|同轨迹参数平均、跨多次训练平均、零样本与源微调权重插值、输出集成|避免只依赖终点，常能以单次前向推理。G3 表1、G8 表1有对照|权重平均通常要求可对齐的参数。18次重训与一次训练成本不同，G6 经典卷积系统可占优|
|眼底、病理分类|MedSigLIP、RETFound、组织病理 FM、普通 EfficientNet|冻结特征后用 A 拟合头、温度和概率集成，或 A 全调。组织大图再做块聚合|减少训练开销，检验跨人群或扫描仪迁移 〔[N1](https://pmc.ncbi.nlm.nih.gov/articles/PMC13128382/)、[N2](https://www.nature.com/articles/s41586-023-06555-x)、[N7](https://pmc.ncbi.nlm.nih.gov/articles/PMC12932120/)〕|N1 同为领域 FM 方向相反。N7 同标本换扫描仪不能外推到换患者|
|街景检测|监督 R101、CLIP、EVA-02、SAM 视觉权重|源框训练，颜色、风格、语义特征扰动或合成标注，固定检测头看初始化，再加增强|天气改变外观，合成补足标注。D1 表6、D2 表5可拆开贡献|部分合成雨雾、目标概念先验与数据规模都影响结论。D9 固定 DINOv2 比训练法，D10 只作索引|
|组织病理定位|EfficientNetV2、YOLO、RF-DETR/DINOv2、SAM|多组织混训、染色增强、点热图、候选复核、模型平均或固定视图增强。点、框与轮廓成本不同|D3 混训基线和 D4 关模块重测，N6 联用组织上下文|F1、点 mF1、FROC 和框 AP 不是一项指标。D4–7 盲测常规系统可领先|
|街景语义分割|ImageNet MiT、CLIP、DINOv2、SAM|源像素标签，合成场景、频谱扰动、风格随机化、跨模型平均；可固定大骨干只训适配器与掩膜头|减弱纹理依赖或保留预训练信息。D2 表6真实互测，S1–3 有逐项比较|S1 借额外开发库，S3 选超参，S4 另含适应。G4 有 Cityscapes 上游接触|
|内镜、超声及放射语义分割|从头 U-Net、PraNet、DINOv2-S、SAM/MedSAM|用 A 掩膜训练专门网络、低秩微调 Q/V 或全调，固定单图输出|减少可训练参数，核实跨机构轮廓。S6 表5/16/19，N3 表5|Dice 和边界可反号。S5 的模型策略选择看过外测，不作为盲测|
|遥感分类与语义分割|通用、遥感 FM、ImageNet 或随机|对齐共有类、通道及分辨率，训练统一头。也可用配准光学教师产弱标签再做 SAR 预训练|减轻传感器和分辨率差异，G6 有训练方式交叉表，N8 有双向评估|G6 分类与分割不同向。N8 的教师、额外源与传感器不可拆，主表附表存疑|
|显微、病理实例|U-Net 系、StarDist、Cellpose、CellSAM、SAM|边缘或距离图接分水岭、星凸多边形、流场、自动框再分掩膜。需 A 实例轮廓或由其导出的框|处理相邻和重叠对象，减少逐个点框 〔[I1](https://www.nature.com/articles/s41592-025-02879-w)、[I4](https://pmc.ncbi.nlm.nih.gov/articles/PMC10439521/)、[N5](https://www.mdpi.com/2313-433X/12/7/297)〕|未贴近训练形态时提示不足，染色模板和混库会负迁移 〔[I1](https://www.nature.com/articles/s41592-025-02879-w)、[N9](https://www.mdpi.com/2306-5354/13/8/886)〕。N5 混合训练源只作旁证|
|自然物体及街景实例|SAM、ViTDet、MiT-B5|检测出框后提示掩膜，或共享编码器分实例、语义两头|I2 固定框比掩膜，I3 将实例误差从全景任务中分开|I2 框模型已监督，I3 适应看 B。近一年未核到可换成同条件严格排名的证据|

### 归因时哪组对照最有用

下表将研究内可以拆分的变化与跨系统比较分开。Δ 为本文按原表相减，表中的“支持”仅限相应测试条件。

|任务|固定了什么、改变了什么|同口径结果|证据可以支持到哪一步|
|---|---|---|---|
|分类 〔[S2](https://openaccess.thecvf.com/content/ICCV2023/papers/Chattopadhyay_PASTA_Proportional_Amplitude_Spectrum_Training_Augmentation_for_Syn-to-Real_Domain_Generalization_ICCV_2023_paper.pdf)〕 表3|同一 ViT-B/16 和 ImageNet 图像来源，切换监督与 DINO 自监督权重，再分别开关 PASTA|VisDA-C，普通增强 56.06→60.93，PASTA 58.08→63.55。换 DINO 各增 4.87、5.47 点，DINO 再加增强增 2.62 点|支持预训练方式与增强互补。按两组差值重算交互为 0.60 点，缺交互检验，不能说存在统计协同。合成到实拍同基准，超参开发边界见第 5 节|
|检测 〔[D1](https://openaccess.thecvf.com/content/CVPR2023/papers/Vidit_CLIP_the_Gap_A_Single_Domain_Generalization_Approach_for_Object_CVPR_2023_paper.pdf)〕 表6、〔[D2](https://openaccess.thecvf.com/content/ACCV2024/papers/Hummer_Strong_but_simple_A_Baseline_for_Domain_Generalized_Dense_Perception_ACCV_2024_paper.pdf)〕 表5|同检测器逐步替换初始权重，另一表固定图文模型换训练法|晴天到夜雨，初始化 12.4→15.7，加入全套训练到 18.7。UrbanSyn 三域均值中，EVA-02 基础 33.1，加颜色增强 35.8，换 ReVT 30.8|支持权重和训练两者均有贡献，不能把全套增益算给权重。合成测试的适用范围有限|
|语义分割 〔[S6](https://arxiv.org/abs/2611.14519)〕 表5、16、19|先固定编码器，从只训线性头到 LoRA，再以相同轮数做 LoRA 与全调的三种子比较|ETIS 区域 Dice 0.4947→0.6984。单独的 20 轮比较为 0.6986 对 0.6856，p＝0.1191|支持更新范围会影响结果。未证实 LoRA 优于全调，也没有等效检验。与 U-Net 比较还改变网络、增强和轮数|
|实例分割 〔[I1](https://www.nature.com/articles/s41592-025-02879-w)〕 扩展图4、〔[I2](https://openaccess.thecvf.com/content/ICCV2023/papers/Kirillov_Segment_Anything_ICCV_2023_paper.pdf)〕 补表7|前者换整套显微自动系统，后者固定预测框换掩膜模块|LIVECell 的 F1 差 +0.27。COCO 和 LVIS 的 mask AP 差分别 −4.5、−1.9|两个比较回答的问题不同。尚缺独立外库中固定自动框、只换预训练权重并确认源选模的直接检验|

### 采用频率，分类和实例补充样本

计数单位是同一赛道去重团队。列中的“？”是未能判定的队数，保留在分母内，确认比例是下限。主方案由公开方法描述判定；缺乏权重描述不能自动按非 FM。条件分母只取确认直测，若没有则不适用。下游不属于对齐任务的整个赛道，直测按其规定任务记 0，不能拿这个 0 估计其他研究做不做外测。专项补搜的文章单列为机制证据，不把本报告题录当研究总体。

|样本边界及出处|FM 主方案/样本|固定跨库/样本|主用 FM 做直测/直测|口径与作者说明|
|---|---|---|---|---|
|[F1 §4](https://ceur-ws.org/Vol-4038/paper_235.pdf#page=7)，PlantCLEF 2025 有逐队介绍的 §4.1–4.9|8/9，88.9%，？1|0/9，0%，？0|不适用|38 支提交队，称有 10 组说明，但正文可枚举 9 组。单株单标签训练→地块多物种预测，输出和推断粒度变了。|
|[F3 §4](https://ceur-ws.org/Vol-4283/paper320.pdf#page=7)，PlantCLEF 2026 有说明的 8 队|7/8，87.5%，？1|0/8，0%，？0|不适用|103 队参赛。提供现成 DINOv2 权重降低门槛，另见 BioCLIP。两年确认下限差 1.4 个百分点，未知和自选样本均足以改变次序，未证实采用率趋势。|
|[I4 表III](https://pmc.ncbi.nlm.nih.gov/articles/PMC10439521/)，MoNuSeg 2018 完赛队|0/32 已确认，0%，？32|0/32，0%，？0|不适用|同一 TCGA 来源的组织核挑战，肺、脑为新增器官。U-Net 变体 21/32，65.6%；Mask R-CNN 8/32，25.0%；分水岭 17/32，53.1%。用途可重叠。|

**名单复核。** 2025 确认 TheHeartOfNoise（[F2 模型与实验](https://ceur-ws.org/Vol-4038/paper_238.pdf)）、DS@GT-LifeCLEF、Chlorophyll Crew、webmaking、ADAM、NEUON_AI、VerbaNexAI、Shadow Park（正文也写 Shadow Spark）；I2C-UHU-PERSEUS 记未知，报告自建 InceptionV3 和 YOLOv11 未给完整权重来源。DS@GT 试过 Grounded SAM 但没用于最终提交，做过测试集聚类。2026 确认 DS@GT ARC、ANU、SUT、MicroNova AG、Neuon AI、Atlantic、VerbaNexAI Lab（[F4](https://ceur-ws.org/Vol-4283/paper351.pdf)），HG 在汇总中为跨图自训练，初始权重待核。两年方案说明均有跨图聚合，不能假设均属逐图固定推理。医学分类、病理检测、内镜语义分割的分母在 D 和 N 节，不跨队相加。

**动机和收益要分开。** F3 明说向低算力队伍供应权重，ANU 部分解冻为减轻遗忘，MicroNova 的 LoRA 和检索未超过调好的切块方案，DS@GT ARC 的 SAM3 裁图增强也未见增益。I4 表 III 按 14 图平均 AJI，CUHK & IMSIGHT 0.691（95% CI 0.680–0.702），组织者事后集成前五为 0.693（0.682–0.703），不能当作新的独立测试冠军。跨赛独立样本与逐方法随机对照均不足。

## 3　分类原表与复评

### 3.1　独立复采与自然偏移

**单源，先训任务再固定。** [G4 表4](https://arxiv.org/pdf/2304.07193#page=12) 中 ImageNet-1K 训练线性头，验证集选学习率、末层数和池化方式，冻结编码器。附录 B.3 与[官方 linear.py](https://github.com/facebookresearch/dinov2/blob/main/dinov2/eval/linear.py) 的 val_results_dict、best_classifier_on_val 支持把源最佳头交给另一测试集。224²，按图，千类 top-1，ImageNet-V2 是重采集；ReaL 是原图重标，排除。A 使用过选头，是验证值。源验证与 B 均非随机合成扰动。代码主分支未锁定为当次运行，V2 具体子版本及每个对比编码器的上游重叠未知。

|原表模型，权重来源|A 验证 %|B V2 %|A−B 重算|B 相对 CLIP-L 重算|
|---|---:|---:|---:|---:|
|CLIP ViT-L/14，WIT-400M|84.3|75.3|9.0|基准|
|DINOv2-S/14，LVD-142M|81.1|70.9|10.2|−4.4|
|DINOv2-B/14，同上|84.5|75.1|9.4|−0.2|
|DINOv2-L/14，同上|86.3|78.0|8.3|+2.7|
|DINOv2-g/14，同上|86.5|78.4|8.1|+3.1|
|EVA-CLIP g/14，自定义混合|86.4|77.4|9.0|+2.1|

同规格 L/14 对比下，78.0−75.3＝2.7，落差缩小 9.0−8.3＝0.7。g/14 是所列点估计最高，使用更大模型。表中的大模型蒸馏、训练语料和目标均有改变，不能分离自监督与图文训练。表中没有该比较的重复次数或置信区间。

**固定同一 FM，换任务微调方法。** [G3 表1、附录 D](https://arxiv.org/pdf/2109.01903#page=7)，OpenAI CLIP ViT-L/14@336，源 ImageNet。末轮端到端默认 10 轮，WiSE-FT 固定各半插值零样本和源微调权重。固定 0.5 行对应无需目标数据的推理规则，论文也在外集画扫参曲线，未证明研究开发过程事先盲定 0.5。逐列 optimal 用目标成绩挑系数，剔除。只给出固定设置的描述性比较。表未给各行种子数。

|A→B，单一目标|无源任务训练|只训头|端到端|端到端再插值|插值减端到端|
|---|---:|---:|---:|---:|---:|
|A 本身，ImageNet 验证|76.6|85.2|86.2|86.8|+0.6|
|→V2，复采|70.5|75.8|76.8|79.5|+2.7|
|→Sketch，画风|60.9|58.7|57.9|64.7|+6.8|
|→R，200类艺术表现|89.0|85.3|79.8|89.4|+9.6|
|→ObjectNet，113个有对应关系的类|69.1|67.2|63.3|71.1|+7.8|
|→A，200类自然难例|77.7|76.1|65.4|79.9|+14.5|

五个移位中四列方法各自最低均是 Sketch。V2 上端到端落差 86.2−76.8＝9.4，插值 86.8−79.5＝7.3；Sketch 同序 28.3、22.1。A/R/ObjectNet 的标签未与千类源分对齐，不算落差。无源训练在 V2 低于端到端，在 R、A 却更高。不能把“源微调必然伤害外测”当规律。

**最新方法旁证。** [G12，2026-05-15 预印本，表3、16、附录G](https://arxiv.org/html/2605.15961v1) 在 ViT-B/16 上用稀疏自编码器约束微调。依次为源、R、A、Sketch、V2，SAE-FT 为 82.9、78.5、52.6、53.4、73.9，对 WiSE-FT 的 81.7、78.7、52.2、53.9、72.8，外域均值 64.6 对 64.4。但 ViT-L/14 表16 反由 StarFT 76.2 高于 SAE-FT 76.0，后者为三种子。未核明扫参只用源验证，不能据此排严格榜，也不与 G3 直接比五域均值。

### 3.2　多源留域与强基线

[G1 表4、附录B/C](https://arxiv.org/pdf/2007.01434#page=8) 的原始 DomainBed 将原划分合并，再按每域 80%/20% 随机划。每次外层留一整域，较大部分供各源训练与目标评估。源验证按各训练域留出选参数，内层再留域用于模拟迁移，oracle 用目标较小部分的标签选超参。按[官方选模代码](https://github.com/facebookresearch/DomainBed/blob/main/domainbed/model_selection.py) oracle 用末轮，不能写成在目标测试分上早停。不同协议对 ERM 得到的 PACS 分别为 85.7、83.3、87.1，DomainNet 41.2、40.8、41.6。源留出准确率未与外测配对公开。

|基准与任务，源验证|ERM|IRM|Group DRO|Mixup|CORAL|九法中点估计最高|
|---|---:|---:|---:|---:|---:|---|
|VLCS，四图库五类|77.4±0.3|78.1±0.0|77.2±0.6|77.7±0.4|77.7±0.5|DANN 78.7±0.3|
|PACS，四种画风七类|85.7±0.5|84.4±1.1|84.1±0.4|84.3±0.5|86.0±0.2|CORAL 86.0±0.2|
|Office-Home，四域65类|67.5±0.5|66.6±1.0|66.9±0.3|69.0±0.1|68.6±0.4|Mixup 69.0±0.1|
|TerraIncognita，四相机地点十类|47.2±0.4|47.9±0.7|47.0±0.3|48.9±0.8|46.4±0.8|MMD 49.3±1.4|
|DomainNet，六域345类|41.2±0.2|35.7±1.9|33.7±0.2|39.6±0.1|41.8±0.2|CORAL 和 MLDG 均 41.8|

均为百分制准确率，ResNet-50、224²、统一裁剪翻转和颜色增强，20 组随机超参，完整流程三次，±标准误。DRO 相对 ERM 在 DomainNet 低 7.5 点；域对齐在另一些域确有优势。初版表4、后续 DomainBed 重跑与各实验室引用值不可拼成同榜。VLCS 的跨库属性比画风域更直接，但对象和预训练近重复仍未知。

**只换权重来源，或只换训练策略。** [G2 WACV 2025 表1–3](https://openaccess.thecvf.com/content/WACV2025/papers/Teterwak_ERM_An_Improved_Baseline_for_Domain_Generalization_WACV_2025_paper.pdf#page=6) 每 300 步看源验证，定好训练日程再用全部源重训，域等量组批。表3的 ImageNet 一列为上游分类表现，不能与下游五任务平均相减。

|表与比较|原报外域准确率 %|判读和反例|
|---|---|---|
|表3，同 ERM++ 框架的 ViT-B 初始化|ImageNet 65.3，大规模有监督 67.5，CLIP-B/16 76.9，DINOv2-B/14 78.6|DINOv2 对头两项 +13.3、+11.1，CLIP 对其 +11.6、+9.4。表头写 ImageNet-22k，正文称 21k，不擅自当成完全相同 checkpoint。表3无逐项方差。|
|表3，ResNet-50 初始化|TorchVision 66.6，AugMix 68.4，Meal V2 68.3，A1 62.3|上游 ImageNet A1 80.4 高于 AugMix 79.0，下游低 6.1。该表与表2其他组件配置不得混算。|
|表2，DINOv2 设定，限调注意力对不限制|Office-Home 86.7/85.6，PACS 96.8/95.6，DomainNet 59.8/60.3，Terra 67.4/62.6，VLCS 82.4/81.1|平均 78.6/77.0，最弱基准均 DomainNet，局部 −0.5。表中 ViT-B/16 总标题与方法 B/14 有冲突，按初始化段标注。|
|表2，ResNet-50，完整对去参数平均|74.7/71.5，89.8/72.3，50.8/46.9，51.2/48.9，78.0/79.8，同序|平均 68.9/65.9。VLCS −1.8。去掉全数据重训时 DomainNet 50.8→45.8，说明数据使用也能带来大变化。|

**复现与选模反例。** [G8 WACV 2026 表1](https://openaccess.thecvf.com/content/WACV2026/papers/Aminbeidokhti_High-Rate_Mixout_Revisiting_Mixout_for_Robust_Domain_Generalization_WACV_2026_paper.pdf#page=5) 与[补充B–C](https://openaccess.thecvf.com/content/WACV2026/supplemental/Aminbeidokhti_High-Rate_Mixout_Revisiting_WACV_2026_supplemental.pdf)，20% 源验证、三种子、主表标准误。ResNet-50 高比例 Mixout 是训练时把部分参数替回预训练值。PACS、VLCS、Office-Home、Terra、DomainNet 分别 87.94、79.40、72.14、58.42、47.69，ERM 87.66、79.64、70.46、52.62、48.48。五项 69.12±0.50 对 67.77±0.93。18 模型输出集成 68.80、权重平均 68.96，训练预算不等。作者明确未复现 Large Dropout 原优势（67.35±0.63），同时优化器由 SGD 变 Adam 且步数减半，不能定性为原方法无效。主文称 leave-one-out，补充明确源验证，不默认等于 G1 内层留一整域。

**近期固定特征复评。** [G7，2026-12-01 预印本，表5及附录B](https://arxiv.org/abs/2612.01377)，DINOv3 ViT-B/16 的 768 维 CLS 固定，训练线性分类时添加投影和两项几何损失。每任务 20 组超参、三次试验。内层留域时 PACS、VLCS、Office-Home、Terra 的基线/新法为 92.5/94.7、76.6/77.4、86.5/86.7、54.8/56.0。源内验证时 PACS 则为 92.5/93.5，其中 Photo 88.5→88.4、Sketch 92.9→92.3。以下 G1 对 ERM/CORAL，G7 对 EmbeddingERM/RangeNullProbe。G7 的 ± 是原表三次试验离散量，未确认是 SD 或 SE。两组间选模、特征和年份不同，不作差。

|基准、选模，均用其余域→本域|目标域|基线准确率|替代方法准确率|替代−基线，重算|
|---|---|---:|---:|---:|
|G1 VLCS，源验证|Caltech101|97.6±1.0|98.8±0.1|+1.2|
|G1 VLCS，源验证|LabelMe|63.3±0.9|64.6±0.8|+1.3|
|G1 VLCS，源验证|SUN09|72.2±0.5|71.7±1.4|-0.5|
|G1 VLCS，源验证|VOC07|76.4±1.5|75.8±0.4|-0.6|
|G1 PACS，源验证|Art|88.1±0.1|87.7±0.6|-0.4|
|G1 PACS，源验证|Cartoon|77.9±1.3|79.2±1.1|+1.3|
|G1 PACS，源验证|Photo|97.8±0.0|97.6±0.0|-0.2|
|G1 PACS，源验证|Sketch|79.1±0.9|79.4±0.7|+0.3|
|G1 DomainNet，源验证|Clipart|58.4±0.3|58.7±0.2|+0.3|
|G1 DomainNet，源验证|Infograph|19.2±0.4|20.9±0.3|+1.7|
|G1 DomainNet，源验证|Painting|46.3±0.5|47.3±0.3|+1.0|
|G1 DomainNet，源验证|Quickdraw|12.8±0.0|13.6±0.3|+0.8|
|G1 DomainNet，源验证|Real|60.6±0.5|60.2±0.3|-0.4|
|G1 DomainNet，源验证|Sketch|49.7±0.8|50.2±0.6|+0.5|
|G7 PACS，内层留域|Art|91.7±1.1|94.3±0.7|+2.6|
|G7 PACS，内层留域|Cartoon|96.8±0.2|97.2±0.4|+0.4|
|G7 PACS，内层留域|Photo|90.1±1.5|94.3±0.8|+4.2|
|G7 PACS，内层留域|Sketch|91.5±1.0|92.9±0.3|+1.4|
|G7 VLCS，内层留域|Caltech101|96.8±0.1|96.8±0.3|0.0|
|G7 VLCS，内层留域|LabelMe|64.2±0.5|66.5±0.4|+2.3|
|G7 VLCS，内层留域|SUN09|75.9±0.5|76.7±1.3|+0.8|
|G7 VLCS，内层留域|VOC07|69.6±0.5|69.7±1.1|+0.1|
|G7 Office-Home，内层留域|Art|85.3±0.1|85.7±0.1|+0.4|
|G7 Office-Home，内层留域|Clipart|79.1±0.2|79.6±0.5|+0.5|
|G7 Office-Home，内层留域|Product|90.0±0.1|90.3±0.2|+0.3|
|G7 Office-Home，内层留域|Real|91.5±0.1|91.4±0.2|-0.1|
|G7 Terra，内层留域|L100|60.2±1.1|59.7±3.2|-0.5|
|G7 Terra，内层留域|L38|53.3±1.2|56.4±1.6|+3.1|
|G7 Terra，内层留域|L43|54.2±0.8|54.8±1.0|+0.6|
|G7 Terra，内层留域|L46|51.5±0.9|52.9±0.2|+1.4|

G1 最差域为 VLCS 的 LabelMe、PACS 的 Cartoon 和 DomainNet 的 Quickdraw。G7 在 Terra 最差为 L46，均值提升不代表 L100 提升。分项平均四舍五入可能与原表均值差 0.1。以上均无同表 A 留出值，不计算 A−B。

### 3.3　不同来源的鲁棒性证据

- [G9 §2、图1–3](https://proceedings.neurips.cc/paper_files/paper/2020/file/d8330f857a17c53d217014ee776bfd50-Paper.pdf) 在 204 个 ImageNet 模型上说明“有效稳健性”是给定 A 后，B 相对基准曲线的残差，即 B−β(A)。自然偏移与人工破坏的稳健性不能互相替代。G6 也用残差，但拟合样本和尺度不同。
- [G11 ICLR 2025 正式版表1、附录实验设置](https://openreview.net/pdf?id=wCOJpXm0Me#page=8) 固定 LAION-400M 的 OpenCLIP-B/16，完整源训练，用全目标域而非 G1 的 80% 评测。按对齐度分层，CLIPood 高对齐 84.7、全体 78.1、低对齐 57.1，低对齐时 MIRO+参数平均 57.2。**两个方案都有 FM**。分层使用目标标签，类别构成也变了，只作事后诊断，0.1 的差不能视为等效。预印本相应为表2。
- [G10 §4](https://proceedings.mlr.press/v139/radford21a/radford21a.pdf#page=8) 原版 CLIP 35 个评测集仅 9 个未检出重叠，中位重叠 2.2%，均值 3.2%。这些是集合统计，不能断定任一目标污染。G4 的检索使用、训练入库和近重复过滤是三个不同事实，详见后文。

### 3.4　WILDS 同库留中心、同库跨时期

[G5 主文表1–2](https://proceedings.mlr.press/v139/koh21a/koh21a.pdf#page=7) 用同库的独立 OOD 验证域早停或调参。可以把这部分标注当额外开发源，不能当“只用训练三院选模”。使用 [附录表5](https://proceedings.mlr.press/v139/koh21a/koh21a-supp.pdf#page=15) 与[表18–19](https://proceedings.mlr.press/v139/koh21a/koh21a-supp.pdf#page=34) 核对同一模型的 ID/OOD。± 均为 SD。未把其他非视觉 WILDS 任务或 GlobalWheat 检测分数写成分类。

|库和允许数据|源域或开发域|目标，均为准确率 %|结论边界|
|---|---|---|---|
|Camelyon17，淋巴结 H&E 96² 中心 32² 有无肿瘤，DenseNet-121 从头，三院30张 WSI 训练，第4院10张验证，第5院10张测试|10种子，ERM 在训练医院验证 93.2±5.2，同院验证与训练共切片；第四院 84.9±3.1。CORAL 同院 95.4±3.6|第五院 ERM 70.3±6.4、Group DRO 68.4±7.3、IRM 64.2±8.1、CORAL 59.5±7.7|源验证点估计领先者到第五院落后。ERM 表面落差 22.9，CORAL 35.9，受源验证同片限制。测试是平衡切块，不等于患者诊断准确率。|
|FMoW，RGB 卫星单图62类建筑或土地功能，ImageNet DenseNet-121，约2002–2013训练、2013–16验证、2016–18测试|三种子，标准模型同分布测试均值59.7±0.65，最差区域58.3±0.92|新时期53.0±0.55，亚洲55.4、欧洲55.6、非洲32.3±1.25、美洲55.7、大洋洲59.1。最差区 CORAL 31.7、IRM 30.0、Group DRO 30.8|平均落差6.7，最差区统计差26.0。训练、验证、测试坐标分开，五大区全在，非整区外推。ID/OOD 在同一测试分区可能同坐标。|
|FMoW，保持训练量，半数换成带标注新时期样本|混合期模型同分布均值59.0，最差56.9|新时期均值57.4，最差48.6|比旧时期单训的最差域高16.3。主文表1的48.6是固定测试集换训练集，不能当旧模型的源分。|

### 3.5　独立跨库和换波段的近期反例

[G6 EarthShift，2026-05-28 arXiv v1，表1、4、10、11、15](https://arxiv.org/html/2605.29330v1) 与[官方 run_pipeline.py，数据载入、finetune 和 predict](https://github.com/kerner-lab/earthshift/blob/main/run_pipeline.py)。脚本训练、验证为 in，目标为 out，正向 UCMerced 虽在代码中指定 split=train，却只交给预测。检索时主分支不一定等于论文版本，未核学习率筛选的全部运行日志。按作者方案，正向和地物分割用源验证，反向列为有上游开发接触风险。每格为原报 A 测试→B 测试（%），±五种子 SD。A−B 按显示均值重算，原表可能因舍入差 0.01。

|单源→目标，训练方式|常规 ImageNet ResNet-50|CLIP|另一对照|B 的 CLIP−常规，常规/CLIP 的 A−B|
|---|---|---|---|---|
|RESISC45→UCMerced，场景 top-1，全调|97.28±0.18→86.41±1.55|94.25±0.50→73.36±0.52|随机 ResNet-50 90.44→59.58；TerraFM 94.73→79.32|−13.05，10.87/20.89|
|同向，冻结|91.61±0.21→72.39±1.26|78.11±0.14→39.90±0.39|TerraFM 86.49→61.78|−32.49，19.22/38.21|
|UCMerced→RESISC45，全调，反向待查|97.57±0.98→64.48±1.41|92.66±0.78→42.51±1.33|随机 ResNet-50 80.79→31.49；TerraFM 95.04→48.88|−21.97，33.09/50.15|
|同一反向，冻结，待查|94.46±0.77→55.33±0.29|75.20±0.41→29.28±0.30|TerraFM 89.60→39.72|−26.05，39.13/45.92|
|DeepGlobe→DFC2022，语义 mIoU，全调|79.64±1.55→53.19±3.67|85.54±0.79→61.98±3.62|ImageNet ViT 83.39→52.90，TerraFM 80.65→57.20，DINOv3 86.80→57.57|+8.79，26.45/23.56|
|同向，冻结|70.70±0.37→40.25±0.71|82.05±0.35→59.06±0.51|DINOv3 88.19→56.06，ImageNet ViT 80.76→50.53|+18.81，30.45/22.99|
|m-EuroSat，同库 RGB→RGE1，全调，换波段|97.31±0.28→76.22±4.95|96.25±0.23→73.29±1.83|TerraFM 96.33±0.63→78.84±4.38|−2.93，21.09/22.96。TerraFM 对常规 +2.62，未检验等效或显著性。|

- 标签与划分。场景 RGB 对齐 19 个共有类（§3.3 清单），正向训练/验证/源测/外测 7915/2726/2659/1260，反向 420/420/1260/2659。论文 §4 按偏移类型共享学习率，尺度搜索用正向任务。反向的目标库在正向是训练和验证源，不保证反向完全独立。地物分割两端均 0.5 米 RGB，7类与15类映射为城市、林地、水体、裸地，按真值筛含公共类的样本，539/75/175/175。此为评测集条件化。没有证据表明利用目标真值筛选预测。地理坐标与近重复未逐图排除。换波段的两组 996 张测试图是否逐位置重复未知。
- 分类线性头、语义两卷积层中间 ReLU，各模型按预训练尺寸缩放，必要时用 1×1 通道适配。冻结训40轮、全调50轮。表4中 ResNet-50 25.6M、ImageNet ViT 86.6M、CLIP 86.2M、TerraFM 113M。全调时同一 ResNet-50 从随机到常规权重正向外测增 26.83，控制比跨架构更强。分割上 CLIP 对常规 ViT 增 9.08，但同为 ViT 仍不保证预训练之外完全一致。DINOv3 的上游语料表述未独立核实。
- 分类两向外测及源测试点估计均以常规 ResNet-50 较高。分割表11的源最高和外测最高分属不同方案。不同任务、区域、类别与指标不能合成一个 FM 优势。

## 4　检测证据与病理挑战赛中的分类对照（D）

### 入口、范围与复核

|2026-12-12 实检式（保留代表性原查询）|站点、追溯及纳入依据|未纳入与缺口|
|---|---|---|
|`street scene object detection benchmark challenge methods overview road autonomous driving all teams challenge results`、`non blood medical image object detection challenge summary teams methods all detection lesions chest xray detection 2024`、`mitosis detection challenge all approaches team listing histology object detection 2022 MIDOG results`|CVF、MedIA、DeepMicroscopy。按任务查方案，定位 AI City 2025 鱼眼赛与 MIDOG 2022、2025，后者有可按队复核的表 D3–4，前者仅抽述方案 D11|剔除以未知类为目标的障碍物跟踪、以多标签分类为主的胸片赛。病理赛本身为泛化而办，对一般采用率有选择偏差|
|`source only cross-dataset detection single dg object detection benchmark last checkpoint domain generalization`、`single domain generalization object detection model selection source validation CLIP driving weather DINOv2`、`"Clip the Gap" domain generalization weather replicated reproduced object detection benchmarks single DGOD weak baseline 2026`|CVF、GitHub、arXiv。沿 D1 回溯 2022 Single-DGOD，经 D2、D8、D9 前追复用和反例。分开实拍外库、混合天气、艺术图和人工扰动|转引行不算同代码复现。未找到能确认这些公开街景数据从预训练到选模逐图排重的日志|
|`after:2025-12-11 domain generalized object detection single source driving detection DinoV2 2026 source only CLIP weather`、`site:arxiv.org 2026 "Single-DGOD" "domain generalization" detection weather 2026 rain domain generalization`、`"MIDOG 2025" "backbone" mitosis detect 2026 "Track 1" winner approach`|近12个月另查 CVF、arXiv、Springer、Warwick、Hugging Face，核 D4、D6–10。D4 原版 PDF 直连未读通，读到相同标题与编号的全文镜像，以[主办方 6 月 8 日通告](https://deepmicroscopy.org/insights-from-the-midog-2025-challenge-paper)、D6、D7 互证|D10 未取得全文，保留检索线索。若仅有检索摘要或论文付费墙则不纳入数值排名。未建立按年度的无偏检测论文分母|
|`cityscapes foggy cityscapes adaptation source only model selection domain adaptive object detection AP50 AP COCO IoU source only adaptation training only test source validation`、`site:openaccess.thecvf.com WACV2026 PROBE Self-Supervised Visual Prompting adaptation object detection Xiao`|由适应论文回查 D5 附表 6 和公开仓库，核双指标与源直测对照|合成雾图与原帧同源，不能凭 Foggy 名称计为独立实拍外库。未据此给无适应方案排榜|

### 检测的可数样本

只统计对应原表中**有名次、方法可追溯的团队**，排除组织者基线与同队第二赛道重复投稿。D4 的收件数、正文消融队数和榜内行数不同，不能互换。分子为已确认数，下表百分比用所有列入队伍作分母，未知项保留，故为下限。FM 采用按推理主方案统计，纯教师、自动造标、只报架构而不明权重者不自动计入。最终 B 锁在主办方、仅提交一次能证实盲测，但不能自动证明每一队从未用额外验证域调参、容器无跨图更新。严格直测栏按已能从方案与赛制联合确认的跨库路径统计。

|计数表与样本|主方案 FM / 全部|严格跨库直测 / 全部|FM / 已确认直测|另可核验的采用事实|
|---|---|---|---|---|
|[D3 表1、2](https://arxiv.org/pdf/2309.15589#page=12) MIDOG 2022 检测，Track 1 九队|0/9，0%，权重来源不足 9 队|0/9，0%，未定0，同赛留域 9 队，不能按 9 次独立跨库计|不适用|9/9 几何增强、3/9 专用染色增强、4/9 用未标注训练域、5/9 按检测建模，另外四队以分割或分类实现定位|
|[D4 表2](https://arxiv.org/abs/2606.07368) MIDOG 2025 检测 14 队|1/14，7.1%，明确非 FM 1、未知12|0/14，0%，按同赛留域计，未定0|不适用|14队决赛盲测，10/14 按检测建模、4/14 以分割实现，表内第2–5、10名使用 YOLO 系列，6/14 集成、4/14 测试时增强。RF-DETR 据 D7 核实 FM，KongNet 据 D6 核实常规权重与内部选模|
|[D4 表3](https://arxiv.org/abs/2606.07368) 同届异型核分裂象二分类 20 队|8/20，40%，常规 ImageNet FT 9、未知3|0/20，0%，同赛留域，未定0。20队盲测，逐队源选择和批处理未核清|不适用|按表3行号重算。FM 为1、2、6、8、9、10、14、20名，含视觉提示、LoRA、固定特征及混合集成。常规 FT 为3、4、5、7、11、13、15、17、19名，12、16名蒸馏和18名初始化待查。不能把 LoRA 数当 FM 数|

**分母敏感性。** 上表把同一赛事的留出医院、肿瘤种类和采集地都归入同赛留域，未知 0 指赛制可判定，并不表示所有容器的推理流程都已查清。若按独立采集来源而放宽至决赛盲测，D6 有内部选模证据，检测可确认 1/14（7.1%，未定 13），其中以 FM 做盲测为 0/1（0%，未定 0）。D7 的内部选模有记录，但不同来源对训练数据的叙述不一。此口径与独立跨库分列。

D3 九队依次为 TIA Centre、TCS Research、USZ/UZH、UCLA-HCI、SKJP、HTW Berlin、AI medical、Virasoft、HITszCPATH。D4 两表以原始名次定位，实际录取范围分别为第1–14、第1–20名。D3 和 D4 的数据权限、来源与难度变了，不能把两个比例之差当作采用趋势。D11 的 91 个 Track 4 参与队与有方法说明的队不一致，不能把介绍过的队充当全赛分母。该文 §5.4 记载 UIT-OpenCubee 用畸变感知复制粘贴和合成数据，UT_T1 用亮度处理、三模型融合，SmartVision 用蒸馏及几何变换，动机是鱼眼畸变、光照与边缘设备时延。临时榜可多次投，决赛另有内部测试集，最终指标同时考虑速度与 F1，无法同 AP 排名。[D11 §§3.4、4.4、5.4](https://openaccess.thecvf.com/content/ICCV2025W/AICity/papers/Tang_The_9th_AI_City_Challenge_ICCVW_2025_paper.pdf)

### 源训练后固定评测

**街景真实跨库。** [D2 §§4.1–4.4、表6](https://openaccess.thecvf.com/content/ACCV2024/papers/Hummer_Strong_but_simple_A_Baseline_for_Domain_Generalized_Dense_Perception_ACCV_2024_paper.pdf#page=12) 每行单源 train→另一库 val。Cityscapes、BDD100K、ACDC 验证图各 500、1000、406，论文按八类 mAP50 报告，逐类映射和版本哈希未列。训练裁剪 1024²，ViTDet 去掩膜头、随机初始化检测头，作者固定取末轮。§4.4 另明示 VLTDet 额外加入 RandAugment，表6不是纯权重替换。未见逐超参搜索日志或跨库序列去重证明。原表每格按 **ImageNet-21k / SAM / VLTDet** 顺序，SAM 用视觉权重做检测，未用真值点框，VLTDet 以 EVA-02-CLIP 视觉骨干源微调。源 A 为同库 val，B 为外库 val。差值据原表自算，单位均为百分点。没有可用种子数和区间。

|源→目标|A|B|B 中 SAM / VLTDet 相对 IN|各自 A−B|同表外测最高|
|---|---|---|---|---|---|
|Cityscapes→BDD100K|52.8/61.2/59.7|30.8/37.2/39.6|+6.4/+8.8|22.0/24.0/20.1|VLTDet|
|Cityscapes→ACDC|52.8/61.2/59.7|35.6/45.1/44.3|+9.5/+8.7|17.2/16.1/15.4|SAM|
|BDD100K→Cityscapes|51.2/53.8/49.2|45.2/47.5/46.6|+2.3/+1.4|6.0/6.3/2.6|SAM|
|BDD100K→ACDC|51.2/53.8/49.2|35.7/37.1/34.5|+1.4/−1.2|15.5/16.7/14.7|SAM|
|ACDC→Cityscapes|32.8/47.8/48.3|22.4/33.9/44.9|+11.5/+22.5|10.4/13.9/3.4|VLTDet|
|ACDC→BDD100K|32.8/47.8/48.3|22.5/25.3/31.0|+2.8/+8.5|10.3/22.5/17.3|VLTDet|

源域最高依次为 SAM、SAM、VLTDet。逐源看两目标中的最差值，三方案分别为 30.8/37.2/39.6、35.7/37.1/34.5、22.4/25.3/31.0。例，BDD→ACDC 的 VLTDet 外测优势 34.5−35.7=−1.2，落差却小于常规模型，因为 A 也更低。作者将部分现象归于 BDD 的大训练量，未单独控制规模。EVA-02-L-14 约 304M，图文预训练 Merged-2B，SAM 来自 SA-1B，层结构、初始化和训练细节没有全部锁齐，只比较方案。

**合成到真实。** [D2 表5 检测半表](https://openaccess.thecvf.com/content/ACCV2024/papers/Hummer_Strong_but_simple_A_Baseline_for_Domain_Generalized_Dense_Perception_ACCV_2024_paper.pdf#page=12) UrbanSyn 7540 张合成有标注图，目标、输入、末轮和指标同上。按表中顺序，分别列三域原值和原报均值。A 未知，不重算 A−B。平均数按原表舍入。

|训练策略|IN-21k，CS / BDD / ACDC，均值|EVA-02-CLIP，同序|FM 方案均值优势（重算）|
|---|---|---|---|
|基础训练|38.0 / 22.4 / 21.9，27.4|43.1 / 27.1 / 29.0，33.1|+5.7|
|RandAugment 颜色变化|40.8 / 22.6 / 21.6，28.3|47.3 / 29.4 / 30.6，35.8|+7.5|
|PixMix 图像混合|41.8 / 22.8 / 23.0，29.2|46.7 / 28.0 / 29.9，34.9|+5.7|
|ReVT 权重平均|39.3 / 20.7 / 21.5，27.2|42.8 / 23.5 / 26.2，30.8|+3.6|
|PASTA 频域增强|38.8 / 22.4 / 22.9，28.0|43.8 / 27.4 / 29.2，33.5|+5.5|

原表 FM 方案下 RandAugment 提高 35.8−33.1=2.7，ReVT 降低 30.8−33.1=−2.3。最优常规 PixMix 对最优 FM+RandAugment 的最差域为 22.8 对 29.4，均在 BDD。没有证据表明每个增强与 FM 都互补。

**气象换域，含人工渲染。** [D1 §4、表1与6、§5](https://openaccess.thecvf.com/content/CVPR2023/papers/Vidit_CLIP_the_Gap_A_Single_Domain_Generalization_Approach_for_Object_CVPR_2023_paper.pdf#page=8) 单个晴天域 19,395 张训练、8,313 张源验证选模。按夜晴、暮雨、夜雨、日雾排序，B 各 26,158、3,501、2,494、3,775 张。来自 BDD100K、Cityscapes 和 Adverse-Weather，雨图有渲染、雾图部分合成，帧、原图与派生图去重未知。七类框为巴士、自行车、汽车、摩托、行人、骑乘者、卡车。600×1067，Faster R-CNN R101，表6 逐步添加组件。作者明示用源域选模，天气和时段概念为事前先验。文本冻结，视觉第3–4块及注意力池化等更新，检测阶段不施加特征增强。下表前两分数列原报，A−B 自算。

|配置|A mAP50|B 同序，最低均为夜雨|各域 A−B|
|---|---:|---|---|
|ImageNet|48.1|34.4 / 26.0 / 12.4 / 32.0|13.7 / 22.1 / 35.7 / 16.1|
|仅改 CLIP 初始化（作者消融口径）|51.2|37.0 / 31.0 / 15.7 / 37.5|14.2 / 20.2 / 35.5 / 13.7|
|再加文本分类损失|50.7|36.0 / 31.3 / 16.3 / 36.9|14.7 / 19.4 / 34.4 / 13.8|
|再加注意力池化|51.0|35.9 / 31.3 / 16.7 / 37.7|15.1 / 19.7 / 34.3 / 13.3|
|再加语义增强|51.3|36.9 / 32.3 / 18.7 / 38.5|14.4 / 19.0 / 32.6 / 12.8|
|表1转引 S-DGOD|56.1|36.6 / 28.2 / 16.6 / 33.5|19.5 / 27.9 / 39.5 / 22.6|

仅换初始化的 B 优势为 +2.6/+5.0/+3.3/+5.5。夜晴从 34.4 到 37.0，落差反而扩大 0.5。文本损失在夜晴和日雾各降 1.0、0.6，语义增强相对上行各增 1.0/1.0/2.0/0.8。夜雨仅换初始化仍低于 S-DGOD 0.9。表1不是所有基线均由作者重训，单看夜晴也不能宣称全套优于仅换初始化。种子数和区间未知。[代码](https://github.com/vidit09/domaingen/blob/main/train.py) build_hooks 中 PreciseBN 若启用用训练加载器，另有按 TEST 配置周期评估，未取到实际运行 YAML，不能据此断言看过或没看过目标验证曲线。

### 近一年更新、选模不确定和适应分栏

|性质、原表|训练、目标与使用方式|原报成绩与证据边界|
|---|---|---|
|[D8 2026-07-08 预印本 §IV-A、表VI–IX](https://arxiv.org/abs/2607.07192)，跨库源选模|VOC07+12 trainval 16,551 张，VOC07 test 作选模集。文本引导风格变化、视觉模糊和原型约束。CLIP 参与训练，不能将文中关于冻结 CLIP 初始化的总述直接套到每个 Swin 或 DINOv2 骨干。最终 CLIP 推理依赖未知|MR-DCoT Swin-T 对同表 SE-COT Swin-T，源 88.7 对87.6，→Comic 40.4 对36.9，→Watercolor 63.2 对60.7，→Clipart 45.6 对42.5，mAP50。前两库仅自行车、鸟、车、猫、狗、人六类，与源不算落差。Clipart 同20类，落差 43.1 对45.1。源分已用于选择，非独立留出。该文转引 C-Gap 的 29.4/50.7 与 [D1 附表 A.2](https://openaccess.thecvf.com/content/CVPR2023/supplemental/Vidit_CLIP_the_Gap_CVPR_2023_supplemental.pdf) 33.5/43.4 不一致，原因待查|
|[D9 2026-10-26 预印本 §4、表3–5、附B](https://arxiv.org/abs/2610.35374)，选模待查|DINOv2-L 自监督编码器，DINO 为 DETR 系检测头。DWD 单源训练12轮，末16块学反射变换和通道缩放。附B写18,205张训练，与 D1 不同，天气图数对应也不同。未核清选模与目标验证用途|四域日雾、暮雨、夜雨、夜晴 mAP50，冻结 53.5/60.8/42.6/59.5，GIFT 58.3/65.9/49.9/63.3，均值 54.1→59.4，LoRA 54.9、Cauvis 57.5。支持固定 FM 改调法，不能证明 FM 必需。Cityscapes-C 是人工扰动。未核到种子与区间|
|[D10 2026-12-08 预印本摘要](https://arxiv.org/abs/2612.13333)，仅线索|源域模拟空间变化的离焦、曝光、噪声与成像处理|全文未核，权重、选模、数值与排名未知|
|[D5 WACV 2026 补充 F 表6](https://openaccess.thecvf.com/content/WACV2026/supplemental/Xiao_Self-Supervised_Visual_Prompting_WACV_2026_supplemental.pdf#page=5)，无标签适应|Sim10K 汽车框→Cityscapes，取无标签 B 提取原型并学习提示与分布对齐。冻结 ViT-B/16 约86M，初始权重未核清|Source-Only→PROBE 的 AP50 为 40.1→55.3，多阈值 AP 为 21.2→30.2，分别 +15.2、+9.0。三次均值，无该行区间，训练/测试街景重叠和源对照选模未明，不能当直测或 FM 净效应|
|[D5 主文表2–4](https://openaccess.thecvf.com/content/WACV2026/papers/Xiao_Self-Supervised_Visual_Prompting_for_Cross-Domain_Road_Damage_Detection_WACV_2026_paper.pdf#page=6)，少样本|道路缺陷 CRDDC’22 目标，先无标签适应，再用 B 标签|表2无 SSL/提示/对齐的源模型 42.5，完整适应 50.3。表3标注比例 0/1/5/10% 时 50.3/54.5/57.0/58.5，三次均值。0% 仍见目标图。表3只列 mAP，具体 IoU 及与 RDD 源图去重未核，不与补充表6并排|

### 非血液病理检测的盲测与分类反例

**[D3 正式版 §§2–4、表1–2、图7](https://phaidra.vetmeduni.ac.at/api/object/o%3A4285/download#page=9)**。MIDOG 2022 Track 1，H&E 有丝分裂象定位，五个有标注域与一个无标注黑色素瘤训练域共405例，另有四域20例技术预赛，十域各10例一次最终盲测。训练和测试可共享肿瘤类型、医院或扫描仪，病例分开。总体 F1 先汇总目标 TP、FP、FN，再算调和均值，区间来自病例重采样，并非训练种子波动。下列十域依次为人黑色素瘤、星形细胞瘤、膀胱癌、犬乳腺癌、犬皮肤肥大细胞瘤、人脑膜瘤、人结肠癌、犬脾血管肉瘤、猫软组织肉瘤、猫胃肠道淋巴瘤。A 内部留出均未知。

|检测方法|全域 F1 [95% CI]|各域原表 F1|最差|
|---|---|---|---|
|TIA Centre，Efficient-UNet→EfficientNet-B7，集成及测试时增强|0.764 [0.74,0.78]|.80/.65/.81/.71/.83/.71/.75/.79/.70/.77|.65|
|TCS Research，DETR→EfficientNet-B7，条件融合|0.757 [0.72,0.78]|.76/.48/.79/.73/.79/.65/.74/.84/.72/.77|.48|
|多域 RetinaNet，域对抗和染色增强|0.714 [0.68,0.74]|.74/.48/.75/.68/.81/.66/.72/.77/.69/.66|.48|
|单一乳腺癌来源的旧域对抗基线|0.513 [0.44,0.58]|.73/.38/.74/.23/.69/.62/.69/.50/.32/.08|.08|

多域比旧基线高 0.201，源样本、染色增强一起变，无法单归因。§4.1 逐图事后检验未检出前两名优于多域基线，不能推出等效。表2与§4个别分域叙述有出入，按表2。Track 2 TIA 用额外 TUPAC16 及 NuClick 造训练掩膜，F1 0.749，不能据此认定多数据有害。无标签黑色素瘤是训练域 F，不等于使用最终 B 的病例。

**[D4 表1–3、图6、8、§§2、4](https://arxiv.org/abs/2606.07368)**。MIDOG 2025 最终集含人、犬、猫12种肿瘤。按§2.1，沿用2022决赛100例热点，新增两域10和12例，合计122例，122热点、121随机、122困难区共365个 ROI。不能将它当作与2022独立的第二批病例，也不能把365个 ROI 当作365个患者。D6 写120例，主办方简讯用365 cases，这里以 D4 逐域计数为准。两届都允许额外的预赛反馈，预赛域和最终域不同，决赛容器仅一次。外部数据和上游自动裁图、候选生成模型的病例级交叠未知。

|同一盲测赛道|模型来源与策略|成绩、反例和适用范围|
|---|---|---|
|有丝分裂象定位，匈牙利匹配半径 7.5 μm，整集 F1，AP 按101点召回插值，不是框 AP50|[D6 §3.1.5、3.4、表7](https://wrap.warwick.ac.uk/id/eprint/202727/1/1-s2.0-S1361841526003026-main.pdf#page=12) 冠军 KongNet-Det，ImageNet EfficientNetV2-L 端到端，预测中心热图，局部峰值和去重，叠加三模型和测试时增强。MIDOG++ 单库随机留10%病例，其余按组织分层五折，另加 CMC、CCMCT 和 TCGA 自动标注，512²、约0.25 μm/px。作者明说省去轮廓标注便于快速开发|盲测 F1 .7400、P .7775、R .7059，源配对留出未知，预赛 .8147 不充当 A。D4 同榜 YOLOv12 .722，SDF-YOLO .708。FROC-AUC 在每图0–8误报范围反由 SDF-YOLO 领先 5.347，KongNet 为 4.195|
|同上，FM 参赛对照|[D7 正式摘要](https://link.springer.com/chapter/10.1007/978-3-032-25180-0_11) RF-DETR 用 DINOv2，380²，作者称 MIDOG++，预印本写内部 mAP50 早停，D4 表2训练数据栏还列额外库，未解差异|F1 .693、P .650、R .742。与冠军差 .693−.740=−.047，指标同榜，输入裁剪、训练数据、架构和集成均不同。只能说明传统系统能胜过该 FM 系统，无法推断换成 FM 本身会损失4.7点。两者均无同榜差值区间|
|异型核分裂象分类，给定确认目标中心的128²小图，非全图筛查|D4 表3。DINOv3-H 约842M 配 LoRA、单模型与测试时增强，三源 M25、AMi-Br、OMG。第三名用 ImageNet ConvNeXt-V2-Base 在 M25 微调并集成五模型|平衡准确率 DINOv3 .908、Virchow2 .901、ConvNeXt .900。第一与第三名差 +0.8 点，ROC AUC 却是 .970 对 .971，差 −0.1 点。额外数据、模型数不同，无配对 CI，不能称两者等效或由预训练独立导致|

D4 主办方重跑可取得的容器，对同一系统分别关闭集成或测试时增强。集成与成员单独评分的平均值相比，检测 F1 平均 +1.549 点，困难区 +2.212，测试时增强全域均值 +0.320、中位数 −0.042 点。分类平衡准确率相应均值 +1.299 和 +0.299 点。仅限成功消融者。热点、随机、困难区的跨队平均 F1 为 .735、.638、.479，后者精度 .400，热点 .805。按肿瘤域取跨队中位数，人胶质母细胞瘤最低 .444、犬血管肉瘤最高 .808。按取景位置和病种改变难度是数据事实，不能当作血细胞外测结果。

**可复查资源，2026-12-12 核对。** D1 [README 与数据入口](https://github.com/vidit09/domaingen)、[权重页](https://drive.google.com/file/d/1qMJfMZkE7cG6wwphQtA4uAxfh0NBVItu/view) 后者显示登录。D2 [作者页](https://vltseg.github.io/) 标明代码为非官方复现，检测权重未核。D3 §Data availability 与 D4 [参赛规则](https://midog.deepmicroscopy.org/2025/rules) 支持训练数据公开、比赛期间 B 保密。D6 [推理代码及入口](https://github.com/Jiaqi-Lv/KongNet_Inference_Main/blob/main/inference_MIDOG.py)、[模型卡](https://huggingface.co/TIACentre/KongNet_pretrained_weights/blob/main/README.md) 列三份检测权重、单体约126M，D4 记三模型共381M。未核验公开脚本等同于赛时容器。D5 [仓库声明](https://github.com/xixiaouab/PROBE) 只有框架，完整训练配方和末轮权重另行发布。D7–10 未核到完整代码和任务权重。D1 的 [CLIP 模型卡 Training Data](https://github.com/openai/CLIP/blob/main/model-card.md) 明示网络图文及 YFCC100M 等，D9 的 [DINOv2 官方 README](https://github.com/facebookresearch/dinov2) 列自监督142M图、ViT-L/14 约300M参数。以上均不能把上游重叠判为已排除。检测部分无确认数据、代码、权重及划分全部公开且可一键复核的组合。

## 5　语义分割

### 真实街景互测，按文献固定末轮

[D2 表6的左半表](https://openaccess.thecvf.com/content/ACCV2024/papers/Hummer_Strong_but_simple_A_Baseline_for_Domain_Generalized_Dense_Perception_ACCV_2024_paper.pdf#page=12) 的分割与前节右半表的检测完全分开。每行一库 train→他库 val，源 A 是本库 val。19 类对齐到 Cityscapes 定义，Mapillary 为 Vistas。真实训练 1024² 裁剪、20k 步，基础缩放、裁剪、翻转与颜色扰动。顺序 **监督 ImageNet SegFormer / SAM 视觉初始化+Mask2Former / 图文权重 VLTSeg**，后两种不使用 B 的点框。末轮明示，训练配方的独立开发史、路线或相邻帧重合及逐权重检测去重未知，属于固定推理证据，不能确认开发全程盲测。种子与 CI 未给。表中 mIoU 为百分制，后两栏重算。

|单源→外库|A|B|两种 FM 分别减常规|各自 A−B|
|---|---|---|---|---|
|Cityscapes→BDD100K|80.8 / 82.8 / 85.0|58.0 / 57.1 / 66.0|-0.9 / +8.0|22.8 / 25.7 / 19.0|
|Cityscapes→Mapillary|80.8 / 82.8 / 85.0|69.1 / 71.0 / 77.2|+1.9 / +8.1|11.7 / 11.8 / 7.8|
|Cityscapes→ACDC|80.8 / 82.8 / 85.0|58.6 / 60.5 / 73.3|+1.9 / +14.7|22.2 / 22.3 / 11.7|
|BDD100K→Cityscapes|64.4 / 69.3 / 72.5|62.4 / 68.8 / 78.9|+6.4 / +16.5|2.0 / 0.5 / -6.4|
|BDD100K→Mapillary|64.4 / 69.3 / 72.5|63.0 / 69.1 / 75.9|+6.1 / +12.9|1.4 / 0.2 / -3.4|
|BDD100K→ACDC|64.4 / 69.3 / 72.5|54.2 / 57.9 / 71.3|+3.7 / +17.1|10.2 / 11.4 / 1.2|
|ACDC→Cityscapes|75.0 / 77.4 / 80.0|66.3 / 68.9 / 78.8|+2.6 / +12.5|8.7 / 8.5 / 1.2|
|ACDC→BDD100K|75.0 / 77.4 / 80.0|54.1 / 57.0 / 65.0|+2.9 / +10.9|20.9 / 20.4 / 15.0|
|ACDC→Mapillary|75.0 / 77.4 / 80.0|64.9 / 68.1 / 74.1|+3.2 / +9.2|10.1 / 9.3 / 5.9|
|Mapillary→Cityscapes|78.9 / 78.9 / 83.8|76.1 / 76.4 / 81.6|+0.3 / +5.5|2.8 / 2.5 / 2.2|
|Mapillary→BDD100K|78.9 / 78.9 / 83.8|63.0 / 62.8 / 69.2|-0.2 / +6.2|15.9 / 16.1 / 14.6|
|Mapillary→ACDC|78.9 / 78.9 / 83.8|65.7 / 63.4 / 74.2|-2.3 / +8.5|13.2 / 15.5 / 9.6|

四个源内最高均为 VLTSeg，12 个外测方向点估计也均最高，各源三目标最低依次为 66.0、71.3、65.0、69.2。SAM 方案有 3 个方向低于常规。BDD100K 训练的 VLTSeg 在 Cityscapes 高于源 6.4 点，不能由此推出目标更难或域信息完全消失。原文报告任务权重和训练法整套比较，未证明只靠预训练就产生上述差异。

### S｜语义分割的原始证据与协议复查

#### 检索与采用率

|日期及覆盖|逐步执行的检索式（节选）与入口|取舍及未覆盖|
|---|---|---|
|2026-12-12，任务入口，以2023年起为主| `street scene semantic segmentation benchmark cityscapes challenge semantic segmentation driving 2024 2025 methods list`、`semantic segmentation street scene challenge 2023 2024 semantic segmentation benchmark participating teams methods challenge urban dataset report`，查 [Cityscapes 评测定义](https://www.cityscapes-dataset.com/benchmarks/) 和提交详情|官方像素榜与实例榜分列。提交含使用 Cityscapes 精标的方案，同一工作有多次提交，如 [2024年1月](https://www.cityscapes-dataset.com/method-details/?submissionID=18920) 与 [6月](https://www.cityscapes-dataset.com/method-details/?submissionID=19293)。未获得限定时间内完整、能核对全部训练权重与外测的去重清单。三种比例及趋势均未知，不能以本节专项检索论文为分母。|
|同日，协议、强对照和反例| `"domain generalization" segmentation "last checkpoint" GTAV BDD cityscapes semantic target model selection validation source only`、`"domain generalized semantic segmentation" "last iteration" validation set GTAV final model checkpoint`、`domain generalized semantic segmentation Rein 2024 github ablation DINOv2 gta5`。CVF、ECVA、GitHub。由 S1 的基线和 S3 表1回查 S2，从 S3 仓库前查 S4|排除纯点云、开放类别及官方训练集上训练后同库打榜。保留选择检查点、选择方法和训练不同的例子。未审计所有旧工作的标签转换、预训练近重复和选模脚本。|
|同日，近12个月单查，2025-12-13至2026-12-12| `domain generalized semantic segmentation gta5 cityscapes model selection validation protocol benchmark source only generalization 2026 after:2025-12-12`、`2026 arxiv "Rein++" semantic segmentation DGSS 2026 CVPR GTAV cityscapes dinoV3`、`after:2025-12-12 "out-of-distribution" medical image segmentation "nnU-Net" foundation model generalization cross dataset DINOv2 external validation`。arXiv、PubMed、ETH、GitHub|人工核日期。S4 的论文初稿早于窗口，正式发表落在窗口内。S6 为新预印本，纳入因其明示选模且核查图像重复。目标框辅助的交互任务不能与这些自动任务合并。|

#### 下游明确源验证后固定直测

**近期医学外测。** [S6，2026-11-10 预印本，§3.1–3.6、表1–5、16、19](https://arxiv.org/abs/2611.14519)｜[全文表5](https://arxiv.org/pdf/2611.14519)｜[全文镜像](https://borowiecki.dev/pdf/2611.14519)。作者明确所有检查点、学习率、秩和配置只按源验证 Dice 确定，各目标均不参与选择。这里的 adaptation 指用源标注适配 DINOv2。研究者在划分时查重并检查图像，不等于训练模型读取目标分布。下表按论文声明纳入，数值阈值、后处理及脚本执行未独立核实，预训练接触未知。不能证明推理前整个流程都未见 B。

以下均为二元病灶掩膜，逐图算 Dice 后平均，单位 0–1。F 为 [LVD-142M 自监督 DINOv2-S](https://github.com/facebookresearch/dinov2/blob/main/MODEL_CARD.md)（约22.1M）加源域 LoRA 秩32及线性头，合计训练590,209参数。U/R 为从头训练的普通/残差 U-Net（7.76M/8.11M）。无外部点框。息肉与乳腺输入同为224×224，F 训练40轮，U/R 300轮，增强、优化器、网络均不同。表5这两项均单种子42，未给置信区间。表内 F/U/R 为原报，差值与落差为重算。

|源训练、开发和留出|独立目标 B（图）|B 的 Dice，F / U / R|F 减较强常规方案|各模型 A−B，F / U / R|
|---|---|---|---:|---|
|Kvasir-SEG + CVC-ClinicDB 两库，1305训练、145验证。Kvasir留出100图为0.8877 / 0.8804 / 0.8611，Clinic留出62图为0.8684 / 0.8803 / 0.8826|CVC-ColonDB（380）|0.7694 / 0.7382 / 0.7240|+0.0312|以 Kvasir 留出为 A，0.1183 / 0.1422 / 0.1371。以 Clinic 为 A，0.0990 / 0.1421 / 0.1586|
|同上|ETIS（196），三者最差独立息肉外集|0.6984 / 0.6321 / 0.6179|+0.0663|以 Kvasir 为 A，0.1893 / 0.2483 / 0.2432。以 Clinic 为 A，0.1700 / 0.2482 / 0.2647|
|同上|CVC-T（60），与前列目标重复，单列|0.8665 / 0.8406 / 0.7941|+0.0259|以 Kvasir 为 A，0.0212 / 0.0398 / 0.0670。以 Clinic 为 A，0.0019 / 0.0397 / 0.0885|
|BUSI 单源479训练、54验证。验证0.8029 / 0.8177 / 0.8244，用于早停|BrEaST（252）|0.7133 / 0.6545 / 0.6463|+0.0588|无独立 A 测试，不报无偏落差|
|同上|BUS-UCLM（260），三者最差乳腺外集|0.7046 / 0.6320 / 0.5981|+0.0726|同上|
|ISIC 2018，2075训练、519验证，未给独立 A 分|PH²（200），真正另库|0.925 / 0.9167 / 0.9032|算术差 +0.0083，输入不齐，无法排名|F 为392像素、20轮、三种子均值，U/R 为384像素、100轮、单种子。ISIC 2016/2017经去重仍同档案，另列为同库不同版本，不与PH²合数。|

- **算例与反例**。F 在 ETIS 的外测优势为 0.6984−0.6321＝0.0663。以 Kvasir 为 A，F 落差为 0.8877−0.6984＝0.1893。表19同一编码器冻结后只训练线性头，ColonDB / ETIS 为 0.5875 / 0.4947，均低于 U。改用源 LoRA 后分别增 0.1819 / 0.2037。表5两像素容差的边界 Dice（NSD）却是 U 的 0.538 / 0.496 高于 F 的 0.515 / 0.478。ColonDB 中 F 有10个空预测，U 为0。不同终点会改变优劣。
- **独立的三种子试验**。表16在20轮下比较同一 DINOv2-S 的 LoRA 秩32和全量微调，种子42、123、2024。ColonDB 为0.7401比0.7380，作者报差0.0022，显示值相减为0.0021；ETIS 为0.6986比0.6856，差0.0130，p＝0.1191。检验以跨种子均值的逐图配对为单位，未检验种子间方差，不能判等效。单种子配置重复可差0.013仅是作者的经验参考。
- **重复与可核性**。§3.2 的源/目标 MD5 检查未发现相同文件，不能排除重编码或同患者邻帧。CVC-T 的60图像素均已在 ColonDB，59个掩膜也一致。BUSI 排除正常空掩膜133张后，感知哈希再移除114张。BUS-UCLM 排除掩膜尺寸不符4张。作者称数据公开且给出[代码与逐图结果地址](https://github.com/emrekutlusan/foundation-model-vs-scratch-medical-segmentation)，本次未打开该库，训练成品未知。表5不能单独归因于预训练。

#### 街景｜固定模型、额外开发域与待核流程分列

[Cityscapes 官方指标](https://www.cityscapes-dataset.com/benchmarks/)按整套数据逐类计算交并比，再取类均值。以下为语义 mIoU（百分制），不衡量物体实例。G＝GTAV，Y＝SYNTHIA，C＝Cityscapes，B＝BDD100K，M＝Mapillary Vistas。C/B/M 分别用500/1000/2000张验证图作为外测，区别于 C 官方测试榜。以图像为单位，未见源/外集逐场景、路线、视频帧全量近重复核查。合成域与实拍域采集不同，预训练见过目标与否仍未知。未特别列出的源留出、重复次数与区间均未知。

|协议与原表|源、输入、模型出处|实际策略与数据代价|原表结果及边界|
|---|---|---|---|
|[S2 表1、4、6、8](https://openaccess.thecvf.com/content/ICCV2023/papers/Chattopadhyay_PASTA_Proportional_Amplitude_Spectrum_Training_Augmentation_for_Syn-to-Real_Domain_Generalization_ICCV_2023_paper.pdf)｜[附表1a](https://openaccess.thecvf.com/content/ICCV2023/supplemental/Chattopadhyay_PASTA_Proportional_Amplitude_ICCV_2023_supplemental.pdf) 单源，检查点明确，增强超参来源待查|G 训练子集，19类，原图随机裁剪，监督 ImageNet 的 DeepLabv3+ R50/101|对源图傅里叶幅度作随频率而变的随机扰动，保留相位，意在减轻合成图高频差异。4万步按域内验证选检查点。三任务共用同一组增强参数，但图4在 C 检测上分析敏感性，不能排除 C 影响参数设计|R50，C/B/M 上 RandAug 31.89/38.28/34.54，PASTA 44.12/40.19/47.11，分别 +12.23/+1.91/+12.57。原报三种子平均及标准差34.54±0.57对43.81±0.74。原表 RandAug 分域算术均值重算为34.90，与原报不符，按分域解释。R101+PASTA 45.33/42.32/48.60，最差 B，均45.42±0.14。论文带星的旧基线为转引，非同跑。表8的 HRDA 53.01→57.21 是 G 全量、末轮、未用无标签 C 的变体，不合并。|
|[S1 §4.1–4.3、表6–7](https://openaccess.thecvf.com/content/ICCV2023W/OODCV/papers/Termohlen_A_Re-Parameterized_Vision_Transformer_ReVT_for_Domain-Generalized_Semantic_Segmentation_ICCVW_2023_paper.pdf)｜[附表8–12](https://openaccess.thecvf.com/content/ICCV2023W/OODCV/supplemental/Termohlen_A_Re-Parameterized_Vision_ICCVW_2023_supplemental.pdf) 一个训练域加外部开发域，固定测试至 B、M 等|G 12403图训练、6382图开发。另用 Y 2820图及 C 训练部分抽500图的开发表现选方法。19类。监督 ImageNet SegFormer MiT-B5，全网84.7M|用普通增强、分形图 PixMix、PixMix 加双边滤波分别训练，末轮合并三个编码器权重，配原解码器。作者希望保留单模型推理速度。4万步，测试按比例缩放至不超过512×1024，输出恢复标签分辨率|表7普通→开发选出的组合①④⑥，G 开发68.17→66.40，B 43.32→48.01，M 46.85→52.76，ACDC 406图36.22→41.15，KITTI 200图46.16→50.39。最差 ACDC。G−B 从24.85降至18.39，同时 B 本身 +4.69。附表10同样三个普通增强模型，输出集成对编码器平均，B 为44.8对45.3，M 为48.0对49.3。|
|S1 表6–7，目标库参与开发|G→C|虽未用 C 最终500张验证图选检查点，另500张 C 训练图参与选择增强和合并规则|C 45.31→49.96，不能称为仅凭 G 的跨库直测。表6组合①④⑥在 B/M 为48.0±0.3/52.8±0.2，事后看⑥⑥⑥为48.5±0.4/53.5±0.1。标准差取共享编码器的三个头，不是三次独立重复完整系统。|
|S1 附表11–12，独立方向|Y 6580训练、2820开发，G 与 C 另作开发，16类|其余同上，用 Y 作为唯一梯度训练域|组合①④⑥，Y 开发76.49→74.11，B 35.19→40.30，M 42.51→44.76，ACDC 30.81→35.75，KITTI 37.02→37.86。C 45.07→46.28另列目标开发。禁止与19类混排。|
|[S3 表1、2、4、8、图4和表9](https://openaccess.thecvf.com/content/CVPR2024/papers/Wei_Stronger_Fewer__Superior_Harnessing_Vision_Foundation_Models_for_Domain_CVPR_2024_paper.pdf)，作者称 DGSS，目标参与超参设计|G→C/B/M，19类，512方形训练裁块、4万步，Mask2Former 头20.6M。DINOv2-L 自监督304.20M，Rein 另训2.99M。CLIP-L 图文，SAM-H 取图像编码器，不输真实框|固定编码器训练头、全微调或加实例相关可学习 token。§4.3 据外测均值选长度100、秩16。冻结的0M只指骨干|DINOv2-L 冻结63.3/56.1/63.9，全调63.7/57.4/64.2，Rein 66.4/60.4/66.1，分别比冻结 +3.1/+4.3/+2.2，均值61.1→64.3。EVA02-L+Rein 65.3/60.5/64.9，在 B 高0.1。表8常规 ImageNet-21K ConvNeXt-L 与 DINOv2-S 在全调均值52.2对51.8，加 Rein 为55.5对55.7，不能断言等效或单独归因于预训练。|
|S3 表2、4、7，负结果与实拍换库|同 G 协议及独立 C→B/M|作者比较同骨干下的增强和微调。C→B/M 未独立核实所有选模步骤，作待查|G 下 CLIP-L 全调均51.1低于冻结52.4。MAE-L 在 B 加 Rein 49.3低于全调50.8。DINOv2-L 全调再加 PASTA 均61.5低于61.7。C→B/M 的 DINOv2-L 冻结63.4/69.7，Rein 65.0/72.3。|
|S3 表3、5，任务信息不同|单 G、G+Y、G+Y+UrbanSyn → C。另有 C→ACDC 或 C-C|多合成源增加场景、监督量，训练预算等未完全匹配。加入 C 标签单列|C 为66.4→68.1→78.4，再用1/16有标签 C 训练为82.5（+4.1）。真实恶劣天气 ACDC 测试为77.6，最弱夜晚70.6。人工扰动 Cityscapes-C 五级均60.0，高斯噪声仅6.2，表中 HGFormer 为27.2。两类测试不可互换。|

**同一工作的后续版本与允许目标信息的扩展。** [S4，TPAMI 2026年8月](https://pubmed.ncbi.nlm.nih.gov/41950134/) 的具体数字取 [2025-08-03 公开稿表II、III、VIII–XI及§VI](https://arxiv.org/html/2508.01667v1)，未对照期刊付费版。属于 S3 作者的后续研究，含新增适应算法，不能视为独立复现。§VI-A3 明示 C 测试分辨率改成2048×1024，不能用 S4 减 S3 度量版本增益。

|S4 条件|C/B/M mIoU 或单独 C|如何判断|
|---|---|---|
|G，DINOv2-L 全调→Rein-G|65.7/53.0/66.2→70.7/61.1/70.8|表III外测均值61.7→67.5。§VI-A10、11 明示按消融选长度和秩，目标独立性不足。|
|G → C/B/M，Radio-Giant + Rein-G|71.9/62.9/71.7|表II该组最高均值68.8。不同预训练家族、重量和预算。|
|G+UrbanSyn+Y → C/B/M，DINOv2-Giant + Rein-G|79.0/63.7/74.7|表II该组三域均值72.5，最弱仍为 B。不能与单源混排。|
|G → C，另用无标签 C 自训练|DINOv2-L 从70.7到76.9（+6.2），Radio-Giant 从71.9到78.2（+6.3）|Rein-A 的教师伪标签、跨域混合和掩蔽训练更新适配模块及头。SAM 掩膜为语义迁移模块提供辅助监督，表XI同为 DINOv2-L 适应，SAM1 为75.5，SAM2 为76.9。掩膜生成细节未全核，不能当作单靠 SAM 直推结果。|

**权重、配置及可追溯性。** [S1 官方库](https://github.com/ifnspaml/revt-domain-generalization#trained-weights)列出数据、预训练及 G 的 B5 成品，部分型号仍无下载。[S2 官方库](https://github.com/prithv1/PASTA)有训练命令，成品未知。[S3/S4 官方库](https://github.com/w1oves/Rein)给出训练源数据处理、M 至 C 标签转换、权重及日志。S3 README 的 G→C 为66.7，与表2的66.4不一致，G+Y 的72.2也不同于表5的68.1。这里固定采用原表。[C→ACDC 配置](https://github.com/w1oves/Rein/blob/train/configs/dinov2_citys2acdc/rein_dinov2_mask2former_512x512_bs1x4.py)每万步验证、每4000步存档，不足以断言按目标挑最佳模型，也不能据此代替 G 的配置。2026-10-30 公告只称首批六份 Rein++ 权重、推理评估代码可用。上述链接均为2026-12-12查询，未实跑，不标全链复现。

**S2 同文核对的分类和检测。** 表3及附表1c，VisDA-C 12类合成训练集90%训练、10%源验证，真实划分测类均衡准确率，属同一基准两个来源。ViT-B/16 在 ImageNet 监督权重和 ImageNet 自监督 DINO 间切换，普通增强时56.06→60.93（+4.87），加 PASTA 时58.08→63.55（+5.47）。同为 DINO 再加 PASTA 是+2.62，支持两者可兼用。这是早期自监督视觉编码器，不是检测器 DINO。表2及附表1b，Sim10K 全量→C 验证，仅 car，Faster R-CNN R101 末轮 AP50 为43.3，RandAug 为57.2，PASTA 为55.2，两者并用59.9。图4在 C 做检测参数分析，另列选参待核。这些值不能用于语义分割排名。

#### 医学语义分割｜涉及目标选法的反例

[S5，ECCV 2024 工作坊，2025年论文集](https://www.research-collection.ethz.ch/items/78659725-f14f-4c9f-9858-d9334867d121)｜[原稿§3–4、表1–7](https://arxiv.org/pdf/2409.07960#page=16)｜[仓库 Training and Testing](https://github.com/kerem-cekmeceli/Foundation-Models-for-Medical-Imagery#training-and-testing)。作者用跨域结果选择 HQHSAM 头，再用域内与跨域平均分为不同编码器选微调方式。仓库按验证体积 Dice 选检查点也不能消除该选择偏差。表中 A→B 为同一模型的源测试→目标 Dice，百分制。单例体积归一化、二维切片训练，未报告需要患者真值提示。种子和区间未知。

|源→目标，病例数按表1训练/验证/测试|源头适配 FM 的 A→B|常规对照、换算与反例|
|---|---|---|
|VerSe CT 116/1/15 → MRSegV T1 MRI 测试20，腰椎6类|冻结 MAE-L 83.99→53.58，MedSAM-B + Ladder 88.17→2.54|Swin U-Net 86.63→1.22，普通 U-Net 85.97→0.21。MAE-L 比 Swin 外测 +52.36，落差30.41 对85.41。MedSAM 域内最高，外测接近失效。|
|MRSegV 162/20/20 → VerSe 测试15|DINOv2-L + Rein-LoRA 86.51→46.77，冻结 MAE-L 87.94→43.31|Swin U-Net 86.95→10.03，外测差 +36.74，落差39.74对76.92。|
|NCI T2 MRI 10/5/15 → 院内测试20，前列腺中央腺、外周区及背景|DINOv2-B + Rein-LoRA 69.19→31.11，SAM-B + Rein 68.77→23.49|普通 U-Net 75.33→25.39。外测差分别 +5.72、−1.90。SAM 落差45.28小于 U-Net 的49.94，但外测更低。|
|院内28/20/20 → NCI 测试15|冻结 MAE-H 85.21→61.90，DINOv2-B + Rein-LoRA 82.62→61.76|ImageNet-1K ResNet101 + U-Net 74.66→43.94。MAE-H 外测 +17.96。仅0.14的 FM 间差距无法作显著性判断。|

S5 明示 MedSAM 预训练用过 NCI、BraTS，故排除其相应评测，不能把空格当零分，也不能说已知每个病例重合。BraTS 同病人 T1/FLAIR、HCP 同人 T1/T2 属同库换序列，具体测试患者交集未知。其他权重的上游暴露未排除。院内数据不视为公开。各方法连头和优化方案一起变化，结论只到系统层面。

## 6　实例分割与目标信息分层

### 6.1　自动实例、辅助框与监督检测器

|来源和实际流程|数据与指标|原表结果及反例|直测判定|
|---|---|---|---|
|[I1 Nature Methods，2025-12-08 在线，扩展图4–5、Methods](https://www.nature.com/articles/s41592-025-02879-w)。CellSAM 用 SAM ViT-B 与 Anchor DETR，CellFinder 预测框，微调连接层和掩膜流程。Cellpose 3.0.11 通用版对照由作者从头训练|合并十组训练数据，包括 TissueNet、DeepBacs、酵母、H&E、Phase400 等。留 LIVECell 无标记相差显微单细胞实例，IoU≥0.5 的 F1。人机比较另取0.3，不并表|B 的通用模型 0.40 对 0.13，差 +0.27；没有同分布配对 A 或该差值区间。论文按细胞系另给图，未从图估读精确最差值。每系标 10 个视野后 A172 改善，SH-SY5Y 仍难恢复|作者称 zero-shot。框分数基线0.4，按**单图**两簇置信均值动态组合，掩膜质量和像素阈值均0.5，规则本身可固定。人工筛标注质量，少样本取自 good 测试子集，早停、阈值来历和派生图未全核，置待查。真值框扩展图1另算。|
|[I2 ICCV 2023 补充 E.4、表7、图13](https://openaccess.thecvf.com/content/ICCV2023/supplemental/Kirillov_Segment_Anything_ICCV_2023_supplemental.pdf#page=10)。SAM 以 MAE ViT-H 起步，用 SA-1B 约1100万图、十亿掩膜训练|COCO 验证，按同一 ViTDet-H 的预测框提示 SAM，再回输掩膜细化一次；标准 mask AP 而非 AP50|SAM 46.5，原 ViTDet-H 51.0，差 −4.5。人评掩膜质量相反|SAM 模块无需 B 掩膜微调，上游框模型是目标任务全监督。不是跨库整系统证据。|
|I2，同方法|LVIS v1 验证，掩膜 AP|44.7 对 46.6，差 −1.9|同上，不能把表6提案召回或人工偏好替代 AP|
|[I4 表II、III与算法1](https://pmc.ncbi.nlm.nih.gov/articles/PMC10439521/)，MoNuSeg|30张训练、14张盲测，40× H&E 每患者每片一个 1000² 区域，源21,623核，测试约7,223核。匹配交并面积并惩罚多余实例，按图平均 AJI|同赛前两队 0.691、0.687。肺脑只在测试，整体含与训练相同器官|同库留样本混合新器官，非独立跨库。试验时可见测试图，统一只评最后一份。|

[I1 代码](https://github.com/vanvalenlab/cellSAM) 与[数据入口](https://cellsam.deepcell.org)、[I2 成品和代码](https://github.com/facebookresearch/segment-anything)。I1 作者称提供划分，未核全部原图、真实执行配置和权重版本的一致性。I2 的 ViTDet 也有上游预训练，此例检验换掩膜模块，不能充当纯非 FM 随机初始化对照。更近期显微和核分割证据 N5、N9 在邻域节单列。

### 6.2　从适应论文还原固定模型对照

[I3 EDAPS 表8](https://openaccess.thecvf.com/content/ICCV2023/papers/Saha_EDAPS_Enhanced_Domain-Adaptive_Panoptic_Segmentation_ICCV_2023_paper.pdf#page=8) 将三任务指标明确分列。SYNTHIA 9400 合成图带全景标签，Cityscapes 2975 无标签训练图和 500 验证图，16 个共有语义类，其中人、骑乘者、车、巴士、摩托、自行车为实例类。MiT-B5 共享骨干，两解码头，512² 裁块，40k 步，三种子均值±SD。语义伪标签影响共享表示，论文 §4 说再加实例伪标签无增益。源码入口[明确区分三种指标](https://github.com/susaha/edaps)，未独立核实 mAP 的 IoU 阈值集合，保留作者 mAP，不改称 AP50 或 COCO AP。

|依次添加训练组件|是否用无标签 B|实例 mAP|语义 mIoU|全景 mPQ|
|---|---|---:|---:|---:|
|源行，无适应|否，选模未全核|22.0±1.0|33.0±1.8|21.6±1.2|
|自训练|是|34.7±0.9|54.0±0.1|37.5±0.2|
|加指数平均教师|是|35.7±1.7|56.3±0.9|38.9±1.2|
|再加 ImageNet 特征距离|是|35.2±0.9|56.7±1.8|39.7±0.9|
|再加稀有类采样|是|34.4±0.5|57.5±0.0|41.2±0.4|

重算全套对源行，实例 +12.4、语义 +24.5、全景 +19.6。全套不是实例指标最高，低于加平均教师行 1.3。三者不能相互代替，源留出未知。

### 6.3　允许目标信息后的各任务对照

|协议|额外信息与位置|同系统的固定起点及结果|边界|
|---|---|---|---|
|无监督域适应|D5 用未标注真实 B 作提示学习和对齐。S4 用 B 伪标签更新头和适配器|Sim10K→Cityscapes 汽车 AP50 40.1→55.3，多阈值 AP 21.2→30.2。GTA5→Cityscapes 语义 70.7→76.9|源模型行仍有各自的开发限制，不当纯直测冠军|
|单图更新|[G13 表1](https://arxiv.org/pdf/2209.07511#page=8)，CLIP-B/16，CoOp 先用 ImageNet 每类16例，测试时原图和63裁剪取低熵10%，更新提示一次|源 CoOp→加 TPT。ImageNet 71.51→73.61，外域 A 49.71→57.95、V2 64.20→66.83、R 75.21→77.27、Sketch 47.99→49.29|即便每张重置也更新了参数。换成 CoCoOp，Sketch 48.75→48.47。表2换新类别不并入。|
|跨例测试统计|F1 的 DS@GT 对整批测试嵌入聚类，F3 的 HG 利用重复访问图和伪标签|未核到与其余模块完全相同的固定模型差值|无目标标签依然新增测试信息。用 B 建近邻库或重新估计 BN 同理，未取得合格 BN 配对原表。|
|目标标签校准|〔[N11](https://link.springer.com/article/10.1007/s44163-026-02520-5)〕 的源模型加一个用 100 张目标标签拟合的温度参数|眼底分类等频 ECE 由 0.262 降至 0.081，源温度为 0.261。降低为改善|不改变 AUROC。样本与检验见第 7 节。|
|任务少样本或目标监督|S3 使用 1/16 标注 Cityscapes，I1 使用各系10视野或真框，I2 用 B 监督出框|S3 多合成源 78.4→82.5。I1 仅部分细胞系改善|全监督同域结果只能作参照。冻结骨干在 B 拟合新头也是监督，不属于外测。|
|目标选模|G1 oracle 利用目标留出标签选超参。N9 用测试表现挑源组合，S3 按外测选 token 设计|三者按不同泄漏路径单列。G3 逐目标 optimal 系数也排除|不能把独立目标验证、看最终测试分和先验知道目标类别合成一档。|

## 7　邻近领域补证（N）

### 检索入口与排除

2026-12-12 检索。先从任务和比赛结果找名单，再按模型和相反结果补查。下表是实际用过的检索式摘录，站点指打开或检出的来源。检索不限定起始年份，重点读 2023 年起的结果。近期加查使用 `after:2025-12-11` 作宽取，再按首次公开或正式发表日期判断；搜索命中日期本身不算发表日期。

|入口|检索式|来源、追溯及取舍|
|---|---|---|
|分类和检测| `diabetic retinopathy grading image classification benchmark challenge teams external test`、`histopathology cell detection challenge benchmark teams tissue`、`medical lesion detection target detection radiology benchmark challenge external test teams` |PMC、Grand Challenge、MedIA。DeepDRiD 为早期样本 N10。OCELOT N6 以任务词复查，点检测独立计数。[PI-CAI 任务页](https://pi-cai.grand-challenge.org/AI/) 的前列腺 MRI 病灶图评估不作二维框 AP。|
|密集预测| `cell instance segmentation microscopy NeurIPS challenge benchmark methods teams`、`histopathology nuclei instance segmentation challenge benchmark teams CoNIC`、`medical imaging semantic segmentation polyps challenge external test teams benchmark` |Grand Challenge、PMC、Springer。N4 回查轮次，N3 对照近年严格外测。CoNIC 与 [NeurIPS 2022 多模态细胞赛](https://neurips22-cellseg.grand-challenge.org/) 的比赛整体未按非血液目标逐队拆分，不计分母。|
|补证与反例| `RETFound external validation vs ImageNet DINOv2 diabetic retinopathy population evaluation`、`retfound APTOS IDRiD MESSIDOR external AUC 0.822 0.738 github issue reproduction`、`histopathology unseen scanner tumor nuclei segmentation benchmark domain generalization stain multi-center contrastive external H&E image classification TCGA external transfer vision foundation models` |Nature、Frontiers、PMC、GitHub。由 N2 追到 N1 并回查 N1 参考文献 9 和原权重说明。N7 区分同标本重扫与不同切片。未核到严格同条件的复现失败报告。|
|近 12 个月专项补查| `Cellpose SAM independent benchmark microscopy out-of-distribution models classical 2026 after:2025-12-11`、`histopathology foundation models vs ImageNet external validation pretraining leakage 2026 after:2025-12-11`、`instance segmentation histology generalization unseen external test nuclei histopathology benchmark CellViT MoNuSeg without fine-tuning site:pmc.ncbi.nlm.nih.gov` |PMC、MDPI、Nature。N5 对照 CellSAM 与 Cellpose-SAM，N9 核查多库混训、染色模板和数据派生。未确认显微目标序列与训练源的逐对象去重。|
|遥感与街景| `cross-domain remote sensing semantic segmentation sensor benchmark region generalization after:2025-12-11`、`CrossEarth Geospatial vision foundation model cross sensor domain generalizable arxiv PDF`、`object detection cityscapes foggy versus GTA synthetic real adverse weather benchmark 2026 after:2025-12-11` |arXiv、GitHub、CVF。由 CrossEarth 追到 N8，检查两个训练配置。街景补查有去雾及源自由适应，未将这批结果计作固定直测。|

### 可复核的采用样本

计量单位是各赛道在综述表中列出的不同队，限该赛道规定的评测。未检出一个足以代表学科的去重论文分母。下表三列是确认采用数/总数（比例，另列未定数）。未定项留在分母中，比例是已确认下限。N1–N3、N5、N7–N9 都是定向证据，不能与参赛队合计。不同赛道不作年度趋势。

|样本及名单|FM 主方案|严格跨库直测|直测中用 FM|依据及限制|
|---|---|---|---|---|
|N10 ISBI 2020 常规眼底分级，Xi Fang、Jiang Li、Jaemin Son|0/3（0%，未定 1）|0/3（0%，未定 0）|不适用|[表 6–8](https://pmc.ncbi.nlm.nih.gov/articles/PMC9214346/) 的前 3 队，非全赛道 11 队。均用 EfficientNet，前两队为同任务 Kaggle2015＋APTOS 预训练，第三队标注/无标注数据来源与迁移用途不清。Set-B 可调校，Set-C 同库，300/100/100 名患者。第一名加权 κ 0.9303。|
|N6 OCELOT 2023 肿瘤/背景细胞点检测，Li、Millward、Schoenpflug 与 Koelzer、Ji、Lo 与 Yang|1/5（20%，未定 0）|0/5（0%，未定 0）|不适用|[表 3–4 及 §3.4](https://arxiv.org/pdf/2509.09153#page=7)，前 5 队，去掉组织者。按申报权重 SAM、ImageNet、ImageNet、ImageNet、N/A 计，N/A 按没有预训练理解，若视为漏报则未定 1。23 次测试提交不能作团队分母。|
|N4 EndoCV2021 框检测，AIM_CityU、HoLLYS_ETRI、JIN_ZJU、GECE_VISION|0/4（0%，未定 4）|0/4（0%，未定 0）|不适用|[表 1 与 Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC10805888/) 重点分解 4 队，主干和集成方式齐备，初始化未逐份实核。3/4 标 Ensemble。只测同库，且用 C6 的成绩筛选。|
|N4 EndoCV2021 语义分割，Aggcmab、AIM_CityU、HoLLYS_ETRI、MLC_SimulaMet、Sruniga|0/5（0%，未定 5）|0/5（0%，未定 0）|不适用|同表重点分解 5 队。按 Nature 栏 2/5 标 Ensemble，另有级联与多尺度。未定 5 不能解释为无人使用 FM。|

N6 的细胞视野为 1024²、0.2 μm/像素，组织视野下采样到 1024²、0.8 μm/像素。TCGA 六器官按 WSI 随机分组，未核患者跨组。仅许比赛训练数据和披露的公开预训练，验证榜可调。两类点按 3 μm 半径匹配取平均 F1（%）。Li 的 CellViT 变体用 SAM 权重、LoRA、组织联合训练与四模型集成，得 72.44 [69.04,75.23]，Millward 的 ImageNet SegFormer 得 72.21 [69.13,74.84]（原报 95% 区间）。差 0.23 点未分离权重、模型与集成贡献。[§§2.3–3.5、表 4](https://arxiv.org/pdf/2509.09153#page=10)

### 固定直测的原表

**眼底分类。** [N1 表 1–3、§§2.1–2.7、4.7–4.8](https://pmc.ncbi.nlm.nih.gov/articles/PMC13128382/)（2026-04-16，正刊）。单源印度 APTOS 2019 的 3,662 张彩照 → 法国 MESSIDOR-2 的 1,744 张可分级图，874 人。二分类 0–1 对 2–4，另训 0–4 五级。只从源按图分层五折，训练折再留 15% 依宏 F1 早停及拟合温度。冻结编码器，训 512 隐单元 MLP，5 个种子先在折内平均概率，再报 5 折均值±SD。目标只推理，无重新定阈或温度。源无患者标识，域内可能乐观。A、B 是表 3，差值由显示均值相减，均为 0–1 标度。

|编码器和输入|A 二分类 AUROC|B 二分类 AUROC|A−B|B−EfficientNet|五级宏 F1 A→B|五级 A−B / B−EfficientNet|
|---|---:|---:|---:|---:|---|---|
|MedSigLIP 视觉分支 448²|.985±.005|.915±.005|.070|+.170|.708±.018 → .450±.022|.258 / +.159|
|RETFound 224²|.984±.005|.697±.009|.287|−.048|.670±.012 → .247±.029|.423 / −.044|
|EfficientNet-B0 224²|.981±.007|.745±.012|.236|参照|.644±.012 → .291±.022|.353 / 参照|

- 原报表 2 对外测患者聚类重采样 2,000 次，MedSigLIP 和 RETFound 对 EfficientNet 的 AUROC 差各为 +.167 [.140,.196] 和 −.051 [−.091,−.013]。与表 3 重算不完全一致，表 2 的区间不能直接套给重算差值。正文 §3.2.1 的 EfficientNet 域内 .980 也与表 3 差 .001。二分类换指标会换结论，RETFound 外测 F1 .443 高于 EfficientNet .365。源调温不能保证迁移，RETFound 外测 ECE 反升 .002（§3.4、4.5）。
- 按 [Google MedSigLIP 模型卡 Model information、Source 和 Data ownership](https://huggingface.co/google/medsiglip-448)（2026-12-12 查），医学及自然图文训练，视觉和文本各约 400M，N1 只取视觉，不能把 §4.7 的 878M 当视觉参数。RETFound 约 303M，EfficientNet 约 4M（N1）。前者与 MedSigLIP 都有 EyePACS 来源，故 N1 将该库排除。针对 MESSIDOR-2，N1 表 1 称 ImageNet-1K 无、RETFound 仅评估、MedSigLIP 未确认。后者含私有与 PMC-OA 数据，派生图未知。两种 224² 方案仍换架构，448² 还多四倍像素。只能比较系统。数据有访问条件，[代码](https://github.com/opisthion06/diabetic_retinopathy)有目录，未读到笔记本内容，任务头权重未知。
- [N2 Nature 2023-09-13 图 2a–b、Methods](https://www.nature.com/articles/s41586-023-06555-x#Fig2) 的 RETFound 对彩照用 ImageNet-1k 自监督后接 904,170 张眼底照的 MAE（另有 OCT）。AutoMorph 去背景，256² 预处理，自监督训练随机裁至 224²，外测最终裁剪分辨率待核。ViT-L/16 编码器与头用源标签微调，按验证 AUROC 选同一检查点，五级逐类 AUROC 宏平均，5 个种子。公开眼病库划分是否逐患者未核。与 N1 的二分类 AUROC 或五级 F1 均不能横比。结果段明列的两个方向如下，CI 基于种子。完整反向分数在补表 3，未能打开工作簿，未从图上估读。

|单源方向|A 原报 [95% CI]|B 原报 [95% CI]|重算 A−B|原文比较|
|---|---|---|---:|---|
|APTOS 2019 → IDRiD|.943 [.941,.944]|.822 [.815,.829]|.121|高于监督 ImageNet-21k，作者报 P<.001。该外测数和 CI 恰与正文 IDRiD 域内值相同，待补表确认。|
|APTOS 2019 → MESSIDOR-2|.943 [.941,.944]|.738 [.729,.747]|.205|高于自监督 ImageNet-1k，作者报 P<.001。两库中该库较低。|

N2 体现额外眼底预训练与源微调配合的收益，未保持预训练预算不变。不能用 N1 和 N2 拼成冻结对微调消融。N2 主预训练清单未列上述目标，AutoMorph 或衍生图接触未知，其他方向也曾将该库作源。数据和[代码、权重入口](https://github.com/rmaphoh/RETFound_MAE)见 Data/Code availability，MEH 源预训练数据受限。

**内镜语义分割。** [N3 表 4–6、External Validation on Kvasir-SEG](https://doi.org/10.1007/s10278-026-02268-5)（2026-09-15 正刊）。单源 FAR-POLYP-SEG 伊朗单中心 187 人 432 张阳性图按患者五折 → Kvasir-SEG 全部 1,000 张息肉阳性图。256²，模型输出恢复原尺寸再按 .5 切分，YOLO 多实例取逐像素最大；无目标选模、微调、测试增强。每折一次，不同折训练集有重叠，B 复用同一批图，±为折 SD，非五次独立外部抽样。A、B 均按图算前景 Dice 后汇总。反向未测。

|系统|A|B|重算 A−B|
|---|---:|---:|---:|
|PraNet（ImageNet ResNet50）|.7552±.0221|.8288±.0074|−.0736|
|U-Net（ImageNet MiT-B0）|.7369±.0239|.8243±.0166|−.0874|
|nnU-Net 2D|.7460±.0226|.8180±.0050|−.0720|
|U-Net++（ImageNet ResNet34）|.7141±.0289|.7981±.0220|−.0840|
|U-Net（ImageNet ResNet34）|.7027±.0423|.7920±.0242|−.0893|
|YOLOv11m-seg|.6486±.0156|.7562±.0195|−.1076|

PraNet、三种 U-Net 均用翻转旋转，损失不同，nnU-Net 自配置 500 轮，YOLO 使用独立默认配方。源 IoU 第一为 nnU-Net .6647，外部为 PraNet .7447。外测 Dice 前三两两未达显著，不等于等效。B 全阳性且筛图不同，B 更高不能推出外部误检更少。源无息肉人群以 ≥100 像素连通域计的假阳性帧率，nnU-Net 59.5%，YOLO 24.9%。无 FM 对照，逐图上游排重未知。[数据](https://doi.org/10.5281/zenodo.20284781)与[仓库 README，E1/E4 和结果](https://github.com/FAR-POLYP-SEG/Codes)公开，README 指出权重未纳入 git。[官方复现说明 §§3–4](https://github.com/FAR-POLYP-SEG/Codes/blob/main/REPRODUCIBILITY.md)（2026-12-12 查）明确每个模型及折单独派生随机种子，掩膜灰度阈值 127，预测概率阈值 .5。

### 同库留中心、同标本重扫及目标监督

|对象和协议|策略与为何使用|对照、结果与归属|
|---|---|---|
|[N4 表 1–3、图 4、Methods 的 Round 1–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC10805888/)，内镜框和掩膜|C1–5 白光 3,242 帧混训。测试为新患者，窄带单帧、C6 白光单帧、已见中心序列、C6 序列。作者称集成为提高准确性，亦有 FCOS 重速度。|检测跨四拆分平均 Avg_det（IoU .50:.05:.95，非 AP50）Mask R-CNN 集成 HoLLYS_ETRI .491，JIN_ZJU .478，AIM_CityU .450，后者兼顾偏差和速度获综合第一。C6 序列单项原文称 HoLLYS_ETRI 的 APmean、AP50、AP75 均领先，未取到补表 3 的点值。分割表 3 的 Seg_score 在窄带、C6 单帧、C6 序列分别由 Sruniga .771、MLC_SimulaMet .858、Aggcmab .788 领先，不能当 Dice。|
|N4 同上，协议复核|前两轮公开榜已含 C6 单帧并用于淘汰，第三轮才新增 C6 序列 432 帧，组织者运行提交模型。|可称未见序列，无法证明全流程未见 C6。未核实队伍是否据榜改阈值。无纯源单项配对落差，种子未知。[评测仓库](https://github.com/sharib-vision/EndoCV2021-polyp_det_seg_gen)，论文表 1 列队伍代码，完整权重未知。|
|[N7 表 1、图 1–5 和 Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC12932120/)，2026-03 正刊，14 类软组织肿瘤与类似病变|C1 单院 H&E，835/279/280 张 WSI 训/验/测。不同切片的 C4-Test 813 张来自多染色机构，扫描仍用 Aperio。20×，224² 图块特征加注意力聚合、验证损失早停，TITAN 512² 和 PRISM 为全片向量配逻辑回归。|作者图 1、3 报六个病理 FM（Path Foundation、UNI-v2、CONCH-v1.5、Virchow、TITAN、PRISM）在两项测试均超过 ResNet50，全部转到 C4 都下降。加入 C4 的 121 张有标签图后各图块 FM 外测回升，部分 C1 成绩略降。属目标监督；未核到补表 S3 点值，不能定量拆分。|
|N7 同上，重扫控制|C2 是 14 个病例的连续切片送 30 所实验室并用三台扫描仪，得到 1,243 张 WSI。C3 每类 8 例同片重扫，分别训练后固定在 C1-Test 上测。|TITAN、UNI-v2 在扫描条件间表现较稳定。C3 部分来自 C1/C2，不能视为独立外部患者。C4 的表 1 与图 3 把 813 张列测试，Methods 一句却称其用于训练，机构分项合计也与总数有出入，保守列待查。作者按切片 bootstrap 1,000 次。仅核到 [C2 数据](https://bhchai.com/visualise_scan_stain_efffects/dataset.html)和[代码说明](https://github.com/cbhindex/path_foundation_variation)，未确认全部病例、权重、前处理去重。|

### 实例分割的外集结果与反例，排除出严格排名

[N5 表 4、5、A1–A2，§§3.1–3.5、局限](https://doi.org/10.3390/jimaging12070297)（2026-07-02，Journal of Imaging）。只摘录非血液外测。作者多源训练集 DSB18、Aureus **还混有 T 细胞**，仅作边界证据，不能用它估计纯非血液训练的收益。Breast 为 16 张乳腺癌细胞荧光图，Flow Chamber 为 57 张胰腺癌细胞明场时序图，不能假定 57 个独立样本。中心裁 256²，各行是掩膜 mAP，IoU .50:.05:.90，并非 COCO .50:.95。

|训练和提示|Breast|Flow Chamber|对 StarDist 的 B 差，分别重算|最差外测|
|---|---:|---:|---|---|
|StarDist 从头学星凸多边形|.573|.047|参照|Flow .047|
|YOLOv8n（约 3.2M）源训练、NMS 预测框提示 SAM ViT-B，冻结编码器只调掩膜解码器|.791|.643|+.218 / +.596|Flow .643|
|Cellpose-SAM 预训练后本地再训，流场解码，不需人工点框|.813|.766|+.240 / +.719|Flow .766|
|CellSAM 成品模型直接推理，CellFinder 预测提示，未本地再训|.770|.697|+.197 / +.650，仅不同训练预算系统|Flow .697|

作者明确声明两个外集帧未进入任何模型预训练及微调；没有独立核对衍生图、验证来源及归一化统计。没有增强，作者承认这可能压低 StarDist。附表 A1 把检测 F1 和分割 AP75 相减，指标不同，不作流程损失估计。表 5 与附表 A2 的高阈值排序也有变化，Breast AP90 由 YOLO-SAM .27 略高于 Cellpose-SAM .26。未见置信区间或种子数，源三库不提供单一匹配 A，CellSAM 上游已训练过 DSB18。作者给[代码](https://github.com/diegomartiperezz/MicroscopyCellSegmentation)及数据说明，未核齐代码与权重。

[N9 §§2.2、3.1–3.5、4.2–4.3、图 6、表 3](https://www.mdpi.com/2306-5354/13/8/886)（2026-07-31，Bioengineering）提供另一个方向的证据。十个 H&E 核实例库各留 14 张，源训练 256² 图块按 8:2 训练/验证，300 轮，忽略核类别，IoU >.5 唯一匹配计 PQ。HoVerNeXt 用 ConvNeXt V2 Tiny，CellViT 用 ViT256，实际初始化文件待查，不能依据名字判作无 FM 与有 FM。

- **测试集参与挑源。** 在 NucFuse-test 排单库再按顺序合并，用同一测试集观察加入第十库 CryoNuSeg 无提升后选九库。HoVerNeXt 的 PQ 从 55.66 到 63.94，CellViT 从 55.14 到 62.34。表 3 中 CellSAM 为 48.79。CryoNuSeg 单项 51.95、48.95、35.76。该目标影响了源选择，其他九个目标还有同库训练，提示来源也未明，不能据此声称严格外测击败 FM。
- **染色和数据规模有反例。** HoVerNeXt 加 MoNuSeg 七器官图作模板的染色处理，混合评估平均 PQ 从 48.10 到 47.49，降 .61 点，各库方向不同。用 PanNuke 作另一个测试时，三库到十库 HoVerNeXt 从 56.97 到 57.10，CellViT 从 57.32 到 56.70。原文明示 PanNuke 构建用过 MoNuSeg、CPM17，属于已知派生关系，具体图像交叠未定。数据[重整版](https://www.kaggle.com/datasets/nimatorbati/nucfuserank-nuclei-instance-segmentation/data)和[代码入口](https://github.com/masih4/NucleiAnalysis)见原文，权重待查。

### 跨区域及传感器语义分割，源选模待核

[N8 arXiv v1，2026-03-12，表 1、3、7、§§4–5](https://arxiv.org/html/2603.12008v1)。两端均用 FM。DINOv2-L（300M，自监督视觉）与在其上继续预训练的 CrossEarth-SAR-L（约 1.3B、激活约 300M，物理信息指导的稀疏专家）比较。后者另用 20 万幅 SAR，含约 4 万全标注、16 万弱标注，部分由配准光学图上的 CrossEarth 生成标签，教师未列作最终推理模型。源训练用像素标签，冻结骨干训解码器 4 万步，星号另调 Earth-Adapter。下列均为原表 B 的 mIoU 百分值，最后一列为重算百分点。

|单源 → 目标（训练/测试图数，类数）|DINOv2|SAR-L|SAR-L*|SAR-L 减 DINOv2 / 加适配器减未加|
|---|---:|---:|---:|---|
|OpenEarthMap-SAR → DDHR-SK（13865/1567，6）|17.8|23.7|23.1|+5.9 / −.6|
|DDHR-SK → OpenEarthMap-SAR（6265/3467，6）|10.1|9.6|11.3|−.5 / +1.7|
|DDHR-SK → FUSAR-Map（6265/488，5）|26.0|25.1|26.5|−.9 / +1.4|
|FUSAR-Map → DDHR-SK（1952/1566，5）|21.4|25.0|24.1|+3.6 / −.9|
|SARBuD → AIR-PolSAR-Seg 2.0（20000/309，建筑）|55.9|59.1|57.9|+3.2 / −1.2|
|AIR-PolSAR-Seg 2.0 → SARBuD（1233/5000，建筑）|52.4|52.4|53.5|0.0 / +1.1|

六行中最低点都在 DDHR-SK → OpenEarthMap-SAR，类别数不同，不合并排名。附表 11–12 的六类为建筑、农田、绿地、其他、道路、水，五类为建筑、其他、道路、植被、水。**附表内部不一致。** 按 v1 网页版表 11，SAR-L 的 O2D 六类 (42.6+0+10.8+2.5+28.9+44.9)/6≈21.62，与原报 23.7 不符。表 12 的 D2F 同样有 (20.4+30.9+5.1+5.0+55.4)/5=23.36 与原报 25.1 的差别。这里只记录主表及其差值，不自行替换或据此定优。A、种子、误差、原类映射细节和地理缓冲距离未核。§4.2 声明持续预训练库与基准不重叠，未证明初始权重、配准光学图或相邻地块无接触。[O2D 配置](https://github.com/VisionXLab/CrossEarth-SAR/blob/main/configs/CrossEarthSAR_dinov2/CrossEarthSAR_dfc252ddhr_O2D.py)及 [D2F 配置](https://github.com/VisionXLab/CrossEarth-SAR/blob/main/configs/CrossEarthSAR_dinov2/CrossEarthSAR_fusar_ddhr2sar_D2F.py) 的 train_cfg 每 5,000 步验证，checkpoint 每 5,000 步保留，未取到继承的数据配置，无法确认验证域或最后选哪份。不能断言目标选模，也不能认证纯源选模。[官方仓库](https://github.com/VisionXLab/CrossEarth-SAR)列配置和权重，全部预训练数据开放性未核。

**可类比范围（推断）。** N7 的染色、扫描仪与重复标本，N5 的相邻细胞、分辨率和连续帧，直接揭示图像外观与统计独立性可能同时改变。N1/N2 的人群、相机与阅片标准共同改变，N3 还改变筛图条件，均不能分离单因素。N8 的微波极化、平台与区域不是显微染色机制，只能说明同一种训练调整在不同迁移方向可能反号。上述没有一项是血细胞实证。

### 新增的放射分类与目标校准核查

补检式为 `medical image classification external data target recalibration temperature scaling target set recalibration source domain table hospitals medical imaging ECE cross domain calibration dermatology`、`post hoc recalibration external hospital model image classification external test recalibration on target data before after calibration diabetic retinopathy radiographs domain shift`。以下两篇均为 2026 年单篇期刊研究，用来限定结论，不充当独立重复实验。

**放射影像按目标分开的反例。** [N12，Sensors 2026-06，§3、表2和表5a–c](https://pmc.ncbi.nlm.nih.gov/articles/PMC13307299/)。美国 CBIS-DDSM 单源，预测恶性，源训练统计量归一化，518²、同类二层头，10 轮全调，按 714 张源验证 AUC 选轮，3 个种子 42、7、123。外测为中国 CMMD 1032 图、印度 DMID 509 例、英国 MIAS 322 图。各列为 AUC 均值±种子 SD。采集器、病种比例和病理或阅片参考标准不同。源验证兼选模，因此下表落差是描述值。未采用各域定特异度后的敏感性作固定阈值结论。

|模型|A 源验证|→CMMD|→DMID|→MIAS|最差 B|三个 A−B，重算|
|---|---:|---:|---:|---:|---:|---|
|ImageNet-1K ResNet-50|0.867±.006|.568±.020|.547±.029|.630±.019|.547|.299 / .320 / .237|
|Mammo-CLIP B5|.847±.007|.612±.024|.644±.059|.669±.036|.612|.235 / .203 / .178|
|Mammo-FM|.846±.006|.561±.034|.612±.048|.681±.020|.561|.285 / .234 / .165|
|DINOv2-B/14|.813±.028|.504±.019|.565±.092|.618±.071|.504|.309 / .248 / .195|

Mammo-CLIP 对 ResNet 分别 +.044/+.097/+.039，Mammo-FM −.007/+.065/+.051，DINOv2 −.064/+.018/−.012。表5c 逐种子配对后合并，Mammo-CLIP 在 CMMD 和 DMID 的校正 p 为 .019 和 .001，MIAS 三个差值均未获显著支持。5a 给出相应的患者聚类 bootstrap 区间，如 CMMD 的 ResNet [.532,.590] 与 Mammo-CLIP [.579,.642]。用显示均值重算与表中逐种子差最多可有尾数差，不能把三次预测当三倍患者。两种 B5 约30M，源批量和更新配方不完全一致，Rad-DINO 只报源上 .703，不能添到 B 比较。[作者 README](https://github.com/sommossgl/paper-03-density-aware-mammography) 给出权重路径和启动命令，[Mammo-FM 模型卡](https://huggingface.co/batmanLab/Mammo-FM) 也列 CMMD 下游任务。预训练干净性未知，不能据此称看过相同测试图。

**目标标签改变概率，不保证排序。** [N11，2026-10-21，表1–5](https://link.springer.com/article/10.1007/s44163-026-02520-5) 用 APTOS 2019 按图 70/15/15，ImageNet EfficientNet-B0，224²，五轮内取源验证损失最低，五种子。标签是 0 对所有大于 0，区别于 N1 的 0–1 对 2–4。Messidor-2 有 523 图校准池、1221 图测试，两者图片分离，患者独立性未确认。原始 AUROC 从 .997±.002 到 .665±.066，落差 .332。源内出现 48 组跨划分逐像素相同图，排除测试中所有27张受影响图后源 AUC 仍 .997。此处不能直接认定其他论文的划分也有相同重复。

|条件|Messidor-2 等频15箱 ECE，越低越好|实际额外信息|
|---|---:|---|
|原始锁定|.262±.077|无|
|仅源温度|.261±.076|只用 A 验证标签|
|目标温度，固定子集|25/50/100/200 标签依次 .099/.083/.081/.087|使用 B 标签，独立于评分图。100 张对原始 Δ −.1810，配对图像 bootstrap 95% CI [−.1910,−.1515]|

温度为正标量时排序不变。上表是固定子集，不能和随机反复抽取后的平均值混用。数据需按提供方条件获取，结果和复现材料未核全。

## 8　全流程接触、可复查状态与结论缺口

### 目标接触审计

|证据等级|可核事实|不能推出什么|
|---|---|---|
|有依据排除某些步骤|[G4 §3、附录表18](https://arxiv.org/pdf/2304.07193#page=32) 对 ImageNet-V2 写明不用作直接预训练或检索种子，并说明非策划池去重。G5 的 Camelyon17 从头训练，测试院 WSI 与训练、验证院分开。N3、S6 明说外集不参与下游调优，N5 作者称两个外集未进预训练。|预训练库未全部开放，近重复仍有漏检空间。G5 是同库医院，N5 混合源且未全核推理历史。|
|已知接触域、数据或派生材料|G4 表18 的 Cityscapes、ADE20K、VOC2012 用于选取预训练图像。D2 因此排除 DINOv2。I2 上游检测器获目标任务监督。N9 的 PanNuke 与 MoNuSeg、CPM17 有构建关系。D4 与 D3 复用决赛病例，S6 的 CVC-T 与 ColonDB 重合。|检索使用不等于把测试图当预训练正样本，两个测试集重叠不必然意味着训练泄漏。尤其不能将 Mapillary SLS 与 Vistas 自动认作相同图。|
|疑似或记录冲突|N7 的 C4 方法和图表用途不一致，N12 的模型家族有目标库下游版本，G6 反向共享正向超参。|不能由已发布某个数据集的微调权重，倒推某次实验用的就是该版本。|
|未能核实|G1/2/7、D1/2、S6、N1/2、I1 等仍有部分预训练、裁图、模型开发或衍生数据无法逐图对账。G10 为跨集合重叠率，不是特定模型证明。|未知不是零，也不能据未知认定污染。|

**全流程未见 B 子集。** 若将对象和派生图、所有预训练与辅助模块、阈值和超参的接触均纳入审计，本次未建立证据链完整的独立跨库子集。若只要求文献明确下游选择规则，N1、N3、N11 的原始/源温度行、S6、G4 的线性评估、D8 的跨库行均有可核依据。D1 是混合气象域，G1/G7 是基准留域，D2 明确固定末轮但开发史未全核，G3 固定系数是固定配置对照。D4 检测按同赛留域处理，独立跨库计 0/14，条件项不适用。D6 的内部选模与跨来源盲测另见第 4 节，不能证明所有病例和上游均独立。

### 原始资源与口径说明

下列非论文材料均于 2026-12-12 核对，另见各章节注明的仓库、模型卡和规则。公开指有公开说明或可获取入口，未下载全量受限数据、核对每个权重的哈希或从头复训。**数据、训练代码、任务成品及版本均可无条件复核的行，此次未逐件证齐**。入口可查不等于已复现。

|非论文材料与具体位置|用途及公开性|
|---|---|
|[DomainBed README](https://github.com/facebookresearch/DomainBed) 的数据、模型选择和 [model_selection.py](https://github.com/facebookresearch/DomainBed/blob/main/domainbed/model_selection.py)，[ERM++ README](https://github.com/piotr-teterwak/erm_plusplus)，[WILDS examples](https://github.com/p-lambda/wilds)|G1、2、5 有数据获取、训练和选模代码。G1 的当前实现与原论文版可能不同。G2 需按源验证结果全数据重训。G5 有默认脚本，未逐一核全训练成品。|
|[DINOv2 线性评估](https://github.com/facebookresearch/dinov2/blob/main/dinov2/eval/linear.py)、[WiSE-FT 插值](https://github.com/mlfoundations/wise-ft/blob/master/src/wise_ft.py)、[TPT 运行说明](https://github.com/azshue/TPT)|G3、4、13 有公开模型和流程，原始网页图文与清洗后语料未能完整取得。ImageNet 等按数据方条款访问。|
|[EarthShift 代码](https://github.com/kerner-lab/earthshift) 的 run_pipeline.py 与 data_manager.py，[G8 仓库](https://github.com/Masseeh/HR-Mixout)、[G12 仓库](https://github.com/Fabian-Mor/sae-ft)|G6 有数据和训练入口，不能保证完整种子成品。G8、G12 的仓库链接来自论文，未复核所有实现。G7、G11 的精确复现入口未核。|
|[PlantCLEF 2025](https://www.imageclef.org/PlantCLEF2025)、[主办方预训练模型](https://doi.org/10.5281/zenodo.10848263)、[MoNuSeg](https://monuseg.grand-challenge.org/)|说明比赛任务与权重获取。纳入队以 F1/F3 方法分节及 I4 表III 为准。部分方案或试验权重不可得。|

### 尚不能回答的部分与可重复的续查式

|问题|本次证据能到哪里|仍缺什么，续查检索式|
|---|---|---|
|FM 是否普遍被采用|有界团队样本中能确认应用、部分年度有同赛说明。N、D、F、I 的队与文章绝不相加。|缺跨年同任务全集和未披露初始化。检索 `image classification challenge all accepted solutions model initialization technical reports 2026`，`instance segmentation challenge all submissions checkpoint pretraining list`。|
|分类的独立作用|S2 的 VisDA-C 最接近同架构、同训练数据换预训练方式；G2、G4 支持强初始化，N1、N12、G6 同时有反例。|缺相同图像尺寸、总算力和同特征头下的医疗及自然跨库权重对照。检索 `frozen encoder identical backbone patient-level external validation initialization controlled comparison`。|
|检测与分割能否只靠增强|D1、D2、S2 有控制比较。D2 的增强并非都有效，S6 的轮廓与区域结果不同。|缺相同训练预算、全部目标独立的天气与成像设备复评，尤其 COCO 多阈值 AP。检索 `source selected checkpoint cross dataset object detection AP50 AP75 repeated seeds dataset overlap`。|
|实例分割能否独立归因|I1 有外集自动框，I2 有固定框替换，I3 有适应对照，N5 和 N9 提供污染与反例边界。|缺自然可见实例和纯非血液细胞两侧都满足源选模、上游隔离、同框且同预算的原表。检索 `visible instance masks same detector boxes cross dataset source validation held out cell lines no manual prompts`。|
|适应和污染的外部复查|G13、D5、S4、I3、N11 可查相同模型更新前后，G8 明确报告部分未复现。|未取得同一套真实外集同时核 BN、少样本头、全监督及自动裁图预训练清单的表。检索 `cross-dataset source-only transductive batch norm test-time calibration head-only model selection audit exact duplicates`。|

本次没有把检索不到的记录解释成不存在。论文版本以正式出处为先，若数值只能读到公开稿则在证据段说明。S3 和 S4 是同一研究线的会议工作与新增适应方法的期刊扩展，分别记录新增内容；同赛概述与参赛方法是不同文章，但采用计数只算一个团队一次。

## 9　逐篇记录

### F1

```paper
title: Overview of PlantCLEF 2025: Multi-Species Plant Identification in Vegetation Quadrat Images
year: 2025
venue: CLEF Working Notes, CEUR-WS Vol. 4038
venue_type: workshop
url: https://ceur-ws.org/Vol-4038/paper_235.pdf
doi: unknown
arxiv: unknown
code: https://doi.org/10.5281/zenodo.10848263
track: field
relevance: 任务词检出的自然图像分类团队清单
paper_category: general-algo
problem_and_setting: 单株图训练，样方多标签推断，允许有条件的外部数据与元数据
data_and_splits: 38队，§4.1–4.9九个可点名团队。文称十篇说明但可逐队核的分节为九
method_summary: 主办方提供DINOv2模型，各队做切块、检索或聚合
practice: 训练单株与测试多物种尺度不匹配，主办方总结共同做法
counterevidence: §4.2测试嵌入聚类参与修正，探索过的Grounded SAM未用于最终提交
key_findings: §5私榜最高0.3648，按样带聚合的F1非普通分类准确率
read_depth: full-text
evidence_loc: §§2–5，图4，表2
limitations: 不满足源与目标任务相同条件。参赛说明为自选样本
```

### F2

```paper
title: Preprocessing Is All You Need: TheHeartOfNoise Submission to PlantCLEF 2025
year: 2025
venue: CLEF Working Notes, CEUR-WS Vol. 4038
venue_type: workshop
url: https://ceur-ws.org/Vol-4038/paper_238.pdf
doi: unknown
arxiv: unknown
code: https://github.com/v-espitalier/PlantCLEF2025
track: field
relevance: 核实F1第一队实际用的模型，只计一次
paper_category: general-algo
problem_and_setting: 单株到样方多标签，比较推理与预处理
data_and_splits: 主办方图像与权重，按样带统计
method_summary: 用DINOv2及带寄存器版本，调整JPEG、插值与聚合
practice: 作者检验预处理对F1的影响
counterevidence: 按样带阈值和私榜事后分析不支持独立逐图选参
key_findings: 原文图5–6及表6显示插值和编码参数影响结果
read_depth: full-text
evidence_loc: 模型段、实验结果、表6
limitations: 与F1同一赛事，不另计团队，不外推至其他自然图像
```

### F3

```paper
title: Overview of PlantCLEF 2026: Identify Multi-species Plants in Images of Vegetation Plots
year: 2026
venue: CLEF Working Notes, CEUR-WS Vol. 4283
venue_type: workshop
url: https://ceur-ws.org/Vol-4283/paper320.pdf
doi: unknown
arxiv: unknown
code: https://doi.org/10.5281/zenodo.10848263
track: field
relevance: 近期同一赛事汇总
paper_category: general-algo
problem_and_setting: 单株到地块多标签，允许额外数据和元数据对照
data_and_splits: 103支提交队，8队说明。包含重复地点多次访问
method_summary: 主办方提供冻结头训练版及全调DINOv2，队伍也用BioCLIP或SAM3
practice: 减轻计算和小目标识别困难，组委会按队归纳
counterevidence: §4.1用SAM3造增强未增益，§4.4跨测试图伪标签，§4.5 LoRA未超切块
key_findings: 八队可列举，提交名次与全榜名次有别
read_depth: full-text
evidence_loc: §§2–5，表2，§4.1–4.8
limitations: 自愿供稿和主办方权重改变采纳概率，不能推算行业采用率
```

### F4

```paper
title: Contextual Multi-Label Identification of Plant Species in Multi-Species Plots
year: 2026
venue: CLEF Working Notes, CEUR-WS Vol. 4283
venue_type: workshop
url: https://ceur-ws.org/Vol-4283/paper351.pdf
doi: unknown
arxiv: unknown
code: unknown
track: field
relevance: 为F3第八支供稿队补核权重
paper_category: general-algo
problem_and_setting: 样方图像多标签分类，站点日期分组
data_and_splits: PlantCLEF 2026，组内多个样方共同后处理
method_summary: DINOv2多视图、类别原型检索及生态一致性
practice: 检索补回漏识别的物种，作者按模块比较
counterevidence: 跨样本共识超出逐图固定规则
key_findings: 作者核实VerbaNexAI Lab即ANDREAMENCOTOVAR，DINOv2用于主方案
read_depth: full-text
evidence_loc: 摘要，方法的视觉骨干与场地日期聚合段
limitations: 与F3同队不重复计数，非严格跨库
```

### G1

```paper
title: In Search of Lost Domain Generalization
year: 2021
venue: ICLR
venue_type: conference-main
url: https://arxiv.org/abs/2007.01434
doi: unknown
arxiv: 2007.01434
code: https://github.com/facebookresearch/DomainBed
track: general
relevance: 分类多源强基线及三种选模
paper_category: general-algo
problem_and_setting: 每次留一域，另区分源内验证、内层留域和测试域验证
data_and_splits: PACS四域七类，DomainNet六域345类，VLCS四库五类。池化原划分再随机80/20，未核跨库近重复
method_summary: ImageNet ResNet-50及统一增强，20次随机超参搜索，九算法
practice: 用源验证模拟部署，原表直接切换选模规则
counterevidence: 表4中目标验证的ERM在PACS为87.1，源验证85.7，两者不可混排
key_findings: 源验证DomainNet上ERM 41.2、CORAL 41.8、DRO 33.7，三次完整搜索均值
read_depth: full-text+code
evidence_loc: §3–5，表4，附录B.3/B.4/B.7/C，domainbed/model_selection.py
limitations: 初版数字和持续更新的仓库不能逐行等同。原始站点与对象去重未证
```

### G2

```paper
title: ERM++: An Improved Baseline for Domain Generalization
year: 2025
venue: WACV
venue_type: conference-main
url: https://openaccess.thecvf.com/content/WACV2025/papers/Teterwak_ERM_An_Improved_Baseline_for_Domain_Generalization_WACV_2025_paper.pdf
doi: 10.1109/WACV61041.2025.00826
arxiv: 2304.01973
code: https://github.com/piotr-teterwak/erm_plusplus
track: general
relevance: 同配方换初始化及固定骨干改优化
paper_category: general-algo
problem_and_setting: 五组多源留域分类，用源验证定日程后全源重训
data_and_splits: DomainBed五个非MNIST基准，隐含预训练重叠未排
method_summary: 强化初始化、参数平均、热身、解冻BN或仅调注意力
practice: 沿用源验证并测回收验证样本的价值
counterevidence: 表2注意力微调在DomainNet反降0.5，ResNet参数平均在VLCS也反降
key_findings: 表3 ViT-B常规ImageNet 65.3、CLIP 76.9、DINOv2 78.6，五基准均值
read_depth: full-text
evidence_loc: §3–4，表1–3，补充表4–6，官方README
limitations: patch、数据与权重一起变，跨基准选优可能偏乐观。表3未给逐权重方差
```

### G3

```paper
title: Robust Fine-Tuning of Zero-Shot Models
year: 2022
venue: CVPR
venue_type: conference-main
url: https://arxiv.org/abs/2109.01903
doi: 10.1109/CVPR52688.2022.00780
arxiv: 2109.01903
code: https://github.com/mlfoundations/wise-ft
track: protocol
relevance: 同CLIP权重下微调或插值
paper_category: general-algo
problem_and_setting: ImageNet单源，调分类层或端到端，再与原模型权重线性插值
data_and_splits: V2与Sketch按千类，R/A为200类，ObjectNet有113对应类。WIT与B未逐图排除
method_summary: 固定系数0.5与每列选最优系数分列
practice: 用零样本权重保持预训练能力，表1直接比较
counterevidence: 表1全量微调相对无源训练在R和A下降，optimal列不可当直接测试
key_findings: L/14@336微调与固定插值在V2分别76.8和79.5，ImageNet验证86.2和86.8
read_depth: full-text+code
evidence_loc: 表1，§4，附录D.2，src/wise_ft.py
limitations: 原始CLIP预训练集未完整公开。五目标标签口径不同
```

### G4

```paper
title: DINOv2: Learning Robust Visual Features without Supervision
year: 2024
venue: Transactions on Machine Learning Research
venue_type: journal
url: https://arxiv.org/abs/2304.07193
doi: unknown
arxiv: 2304.07193
code: https://github.com/facebookresearch/dinov2
track: general
relevance: 自监督编码器、线性评估和预训练检索接触边界
paper_category: general-algo
problem_and_setting: 冻结骨干，ImageNet训练线性头，源验证选头后另测V2
data_and_splits: LVD-142M，表18列Cityscapes参与检索、V2仅评估。§3对非策划图作近重复删除
method_summary: 图像级与块级自监督，大模型向小模型蒸馏
practice: B.3搜索学习率、层和池化。官方linear.py将源验证最佳头传给测试函数
counterevidence: 表4 DINOv2-B在V2低于CLIP-L，架构不等。表18不能推出每张测试图均被排除
key_findings: L/14线性头ImageNet 86.3、V2 78.0，对CLIP-L/14为84.3、75.3
read_depth: full-text+code
evidence_loc: §3，表4、18，附录B.3，dinov2/eval/linear.py
limitations: 代码主分支不是论文运行快照。预训练语料不可逐张独立审查
```

### G5

```paper
title: WILDS: A Benchmark of in-the-Wild Distribution Shifts
year: 2021
venue: ICML
venue_type: conference-main
url: https://proceedings.mlr.press/v139/koh21a.html
doi: unknown
arxiv: 2012.07421
code: https://github.com/p-lambda/wilds
track: general
relevance: 真实医院、时间与地理变化，独立域验证的强ERM反例
paper_category: general-algo
problem_and_setting: 按基准允许有标签OOD验证，测试域与验证域另分
data_and_splits: Camelyon17三家训练、一家验证、一家测试。FMoW按时间和地点切分，验证测试内部两时期可重合地点
method_summary: 比较ERM、CORAL、IRM、Group DRO，再考察同预算混入较新时期样本
practice: 站点留出与最差组准确率，表2直接比较
counterevidence: 附录表5训练医院验证与训练共用WSI。表18的混合期模型用过新时期标签
key_findings: Camelyon17 ERM测试70.3优于三项惩罚，FMoW最差区32.3，混合期48.6
read_depth: full-text
evidence_loc: 主文表1–2与§5–6，附录H.2表5、H.7表18–19
limitations: 同库留域，不能视为独立跨库。不同任务的分数不能平均
```

### G6

```paper
title: EarthShift: a benchmark for measuring robustness to real-world distribution shifts in Earth observation
year: 2026
venue: arXiv
venue_type: preprint
url: https://arxiv.org/abs/2605.29330
doi: unknown
arxiv: 2605.29330
code: https://github.com/kerner-lab/earthshift
track: neighbor
relevance: 跨库地物分类和分割，含非FM与双向结果
paper_category: general-algo
problem_and_setting: 单源训练线性头或小解码头，冻结或全调，按每类偏移中一个任务的验证分选学习率
data_and_splits: RESISC45与UCMerced对齐19类，DeepGlobe和DFC2022对齐4类。地区及预训练重合未知
method_summary: 统一解码器与可学习通道适配器，按预训练输入尺寸缩放
practice: 同协议报告ID/OOD及五种子标准差，另拟合有效稳健性
counterevidence: §4调参方向不能保证反向未见目标库，表10常规ResNet-50两向均胜CLIP
key_findings: 表11全调CLIP跨库分割61.98，ImageNet-ResNet 53.19。表10正向分类73.36与86.41
read_depth: full-text+code
evidence_loc: §3–4、表1/4/10/11/15，run_pipeline.py及data_manager.py
limitations: 预印本。原始输入适配、预训练和网络有别，主分支未锁论文版本
```

### G7

```paper
title: Geometric Subspace Learning for Domain Generalization
year: 2026
venue: arXiv
venue_type: preprint
url: https://arxiv.org/abs/2612.01377
doi: unknown
arxiv: 2612.01377
code: unknown
track: general
relevance: 固定DINOv3对照分类头训练
paper_category: general-algo
problem_and_setting: 多源留域，分源内、内层留域和目标验证
data_and_splits: PACS、VLCS、Office-Home、TerraIncognita。冻结特征预先提取，未核预训练去重
method_summary: 在ViT-B/16的768维CLS上训练线性头，加入投影及两项几何损失
practice: 20次超参抽样、三次试验，同骨干比较
counterevidence: 表B1源内验证时Photo和Sketch略降，目标验证的提升不纳入直测
key_findings: 内层留域选模PACS 92.5到94.7，四数据集均值77.6到78.7
read_depth: full-text
evidence_loc: §4.4，表5，附录表B1–B4
limitations: 未独立复现，未比较等价非FM，不能用增益衡量DINOv3贡献
```

### G8

```paper
title: High-Rate Mixout: Revisiting Mixout for Robust Domain Generalization
year: 2026
venue: WACV
venue_type: conference-main
url: https://openaccess.thecvf.com/content/WACV2026/papers/Aminbeidokhti_High-Rate_Mixout_Revisiting_Mixout_for_Robust_Domain_Generalization_WACV_2026_paper.pdf
doi: 10.1109/WACV61042.2026.00371
arxiv: 2510.06955
code: https://github.com/Masseeh/HR-Mixout
track: general
relevance: 单模型训练、集成、复现偏差
paper_category: general-algo
problem_and_setting: DomainBed五项分类，作者称留一交叉验证
data_and_splits: 源域划分遵循DomainBed，逐样本预训练接触未知
method_summary: 按结构高概率把参数换回初始化权重，减少遗忘
practice: 与ERM及18次独立训练后的权重和输出平均比较
counterevidence: §4.1未复现Large Dropout原优势，但优化器与步数不同
key_findings: ResNet50五项69.12对ERM 67.77，DomainNet 47.69对48.48
read_depth: full-text
evidence_loc: §4.1 表1，复现实验段
limitations: 三种子标准误，集成预算不同，主文未给逐目标调参日志
```

### G9

```paper
title: Measuring Robustness to Natural Distribution Shifts in Image Classification
year: 2020
venue: NeurIPS
venue_type: conference-main
url: https://proceedings.neurips.cc/paper_files/paper/2020/file/d8330f857a17c53d217014ee776bfd50-Paper.pdf
doi: unknown
arxiv: 2007.00644
code: https://modestyachts.github.io/imagenet-testbed/
track: general
relevance: 有效稳健性的旧称与基线
paper_category: general-algo
problem_and_setting: 比较现有ImageNet模型在自然偏移集的表现
data_and_splits: 204个模型，自然重采集、风格、对象、视频一致性等，协议异质
method_summary: 在基准模型上拟合域内到域外准确率的预测关系，求残差
practice: 控制起点，另报告外测绝对变化
counterevidence: §4合成扰动稳健性难以保证自然偏移稳健性
key_findings: §2有效稳健性为外测减给定域内性能时预测的外测
read_depth: full-text
evidence_loc: §2–4，图1–3
limitations: 依赖基准族和变换，不能代替外测或用于跨任务换算
```

### G10

```paper
title: Learning Transferable Visual Models From Natural Language Supervision
year: 2021
venue: ICML
venue_type: conference-main
url: https://proceedings.mlr.press/v139/radford21a/radford21a.pdf
doi: unknown
arxiv: 2103.00020
code: https://github.com/openai/CLIP
track: general
relevance: CLIP来源、无源任务训练与污染核查
paper_category: general-algo
problem_and_setting: 四亿图文对预训练，文本类别提示或另训线性探针
data_and_splits: 35个评价集做重叠分析，非逐模型逐目标的无泄漏证明
method_summary: 对比学习对齐图文向量
practice: 用提示构建分类器，§4估计重叠敏感性
counterevidence: §4仅9个集合未检出重叠，且近重复检测可能漏检
key_findings: 报告重叠比例中位2.2%，平均3.2%，不能套到某一个新目标集
read_depth: full-text
evidence_loc: §2–4，数据重叠分析
limitations: 语料不可逐张审计，提示选择依赖具体任务
```

### G11

```paper
title: Is Large-scale Pretraining the Secret to Good Domain Generalization?
year: 2025
venue: ICLR
venue_type: conference-main
url: https://openreview.net/pdf?id=wCOJpXm0Me
doi: unknown
arxiv: 2412.02856
code: unknown
track: general
relevance: 区分测试样本与预训练的对齐程度和真实泄漏
paper_category: general-algo
problem_and_setting: 完整源域上训练，目标留出后再按对齐度分层评估
data_and_splits: DomainBed五项，计算图文对齐并排除极端错标和文本捷径，分层后类别比例改变
method_summary: 用预训练表示对目标样本难易分层，另查LAION近邻
practice: 沿用源训练基线与正则方法，依据原实现推荐超参
counterevidence: §5低对齐子集MIRO加参数平均57.2、CLIPood 57.1，未做等效检验
key_findings: 正式版表1的CLIPood高对齐84.7、全体78.1、低对齐57.1
read_depth: full-text
evidence_loc: §3–5，ICLR版表1及附录C
limitations: 基于目标标签的分层诊断。低对齐不能证明未见，高对齐不等于同图泄漏
```

### G12

```paper
title: Sparse Autoencoders enable Robust and Interpretable Fine-tuning of CLIP models
year: 2026
venue: arXiv
venue_type: preprint
url: https://arxiv.org/abs/2605.15961
doi: unknown
arxiv: 2605.15961
code: https://github.com/Fabian-Mor/sae-ft
track: general
relevance: 同一图文基础模型更换微调方法的近期结果
paper_category: general-algo
problem_and_setting: ImageNet训练后评估R、A、Sketch及V2，超参只用源选择未证
data_and_splits: 四种移位评估，WIT及上游接触未知
method_summary: 稀疏自编码器限制图像表示微调的变化
practice: 用WiSE-FT等对照，论文报告超参扫描
counterevidence: 表3不是所有外域胜，A低于StarFT，V2低于CaRot
key_findings: ViT-B/16四域均值64.6对WiSE-FT 64.4，原表给SAE-FT ±0.1
read_depth: full-text
evidence_loc: §6.2表3及附录G.1、表16
limitations: 预印本。不能把表16的三种子直接转抄到表3，未证实相同选模与预算
```

### G13

```paper
title: Test-Time Prompt Tuning for Zero-Shot Generalization in Vision-Language Models
year: 2022
venue: NeurIPS
venue_type: conference-main
url: https://arxiv.org/abs/2209.07511
doi: unknown
arxiv: 2209.07511
code: https://github.com/azshue/TPT
track: protocol
relevance: 单图自适应仍更新参数
paper_category: general-algo
problem_and_setting: CLIP固定提示或ImageNet上每类16样本的源提示，再单图做一次梯度更新
data_and_splits: 表1的ImageNet偏移与表2换类细粒度任务分开
method_summary: 63个裁剪加原图，取低熵10%视图，最小化边缘熵优化提示
practice: 改善无需额外标记时的预测，原表有未更新对照
counterevidence: 表1在Sketch上CoCoOp加TPT由48.75降至48.47
key_findings: ViT-B/16的CoOp到CoOp加TPT在V2上64.20到66.83
read_depth: full-text
evidence_loc: §3–4，表1–2
limitations: 使用B即时更新，逐图重置也不是固定模型。未排除预训练重叠
```

### D1

```paper
title: CLIP the Gap: A Single Domain Generalization Approach for Object Detection
year: 2023
venue: IEEE/CVF CVPR
venue_type: conference-main
url: https://openaccess.thecvf.com/content/CVPR2023/papers/Vidit_CLIP_the_Gap_A_Single_Domain_Generalization_Approach_for_Object_CVPR_2023_paper.pdf
doi: 10.1109/CVPR52729.2023.00314
arxiv: 2301.05499
code: https://github.com/vidit09/domaingen （README 的 Weights 链接）
track: field
relevance: 检测任务换初始化与固定 CLIP 加增强，辨别外测收益和落差
paper_category: general-algo
problem_and_setting: 单一晴天域训练，晴天验证选模，四天气只测。预知天气和时间是偏移因素
data_and_splits: Diverse Weather 七类，晴天19395训练和8313验证。BDD100K 等来源混合，部分雨雾渲染，派生图交叉未知
method_summary: R101 Faster R-CNN 源微调，冻结文本，语义增强由15个时段及天气短语离线学习，推理关闭增强
practice: 承袭 Single-DGOD mAP50 和训练域选模，表6拆分初始化、分类损失、池化和增强
counterevidence: 表6文本损失令夜晴由37.0降至36.0。§5提示依赖对偏移的先验
key_findings: 表6 ImageNet 至 CLIP，夜晴、暮雨、夜雨、日雾为34.4/26.0/12.4/32.0至37.0/31.0/15.7/37.5
read_depth: full-text+code
evidence_loc: §§3–5、表1、6–7，补充表A.2，train.py 中 build_hooks、do_test
limitations: 未核执行时的配置、原始帧去重和训练方差，转引对照不能视为重训
```

### D2

```paper
title: Strong but simple: A Baseline for Domain Generalized Dense Perception by CLIP-based Transfer Learning
year: 2024
venue: ACCV
venue_type: conference-main
url: https://openaccess.thecvf.com/content/ACCV2024/papers/Hummer_Strong_but_simple_A_Baseline_for_Domain_Generalized_Dense_Perception_ACCV_2024_paper.pdf
doi: 10.1007/978-981-96-0972-7_27
arxiv: 2312.02021
code: unknown
track: field
relevance: 真实街景双向检测和合成到真实增强矩阵，也评估语义分割
paper_category: general-algo
problem_and_setting: 各源监督微调，按末轮在异库验证集测试，合成到真实不用目标训练集
data_and_splits: UrbanSyn 7540张，Cityscapes、BDD100K、ACDC 分别留验证图500、1000、406，场景或预训练重复未知
method_summary: EVA-02-CLIP 视觉编码器全量微调，检测头为去掩膜的 ViTDet，分割用 Mask2Former
practice: 以普通微调作强基线，直接交叉检验不同初始化与增强、权重平均
counterevidence: 表6 BDD→ACDC 检测 VLTDet 34.5 低于 IN21k 35.7 和 SAM 37.1
key_findings: 表5检测 EVA-02-CLIP 单用33.1，RandAugment后35.8，ReVT后30.8。表6 CS→BDD 检测39.6 对 IN21k 30.8，均mAP50
read_depth: full-text
evidence_loc: §§4–5，表3、5、6，作者页 https://vltseg.github.io/
limitations: 非逐参数等价，分辨率、预训练规模和架构影响未分离，项目仅链接非官方复现
```

### D3

```paper
title: Domain generalization across tumor types, laboratories, and species — Insights from the 2022 edition of the Mitosis Domain Generalization Challenge
year: 2024
venue: Medical Image Analysis 94, 103155
venue_type: journal
url: https://doi.org/10.1016/j.media.2024.103155
doi: 10.1016/j.media.2024.103155
arxiv: 2309.15589
code: https://github.com/DeepMicroscopy/MIDOG_evaluation_docker （评估，队伍权重 unknown）
track: field
relevance: 同届九队全清单，病例重采样区间和多域强基线
paper_category: med-domain
problem_and_setting: H&E 有丝分裂象检测，Track 1 限赛方训练数据，Track 2 另准公开数据。预赛与决赛域分开，容器一次盲测
data_and_splits: 训练六域405例含一个无标签域，另有四域20例预赛，十域100例决赛。部分同机构或瘤种
method_summary: 参赛者利用框、圆盘分割或图块分类定位，赛方另评域对抗与染色增强基线
practice: 采用汇总 TP、FP、FN 的 F1，同时评 AP 和附加免疫组化参照，病例 bootstrap
counterevidence: §4.1 领先两队与多源基线逐图差异未达显著，不能视作等效
key_findings: 表2 TIA .764、TCS .757、多源域对抗 .714、旧单域 .513，协议和种子不同于独立跨库训练试验
read_depth: full-text
evidence_loc: §§2.1、2.4–2.6、3、4.1，表1–2、图7、Data availability
limitations: 训练策略同时变化，比赛留域，不能单独分离染色、数据量和预训练影响
```

### D4

```paper
title: Mitosis Detection in the Wild: Multi-Tumor and Context-Aware Generalization in the MIDOG 2025 Challenge
year: 2026
venue: arXiv
venue_type: preprint
url: https://arxiv.org/abs/2606.07368
doi: unknown
arxiv: 2606.07368
code: https://github.com/DeepMicroscopy/MIDOG25_T1_evaluation_docker 和 https://github.com/DeepMicroscopy/MIDOG25_T2_evaluation_docker （评估，队伍权重不全）
track: field
relevance: 病理检测及分类，重跑参赛容器，定量复评集成和测试时增强
paper_category: med-domain
problem_and_setting: 公开源集训练，预赛非决赛域，最终单次盲测。分类已给确认目标中心裁图
data_and_splits: 12个肿瘤域，122热点、121随机、122困难区。100例热点沿用2022，非独立新患者
method_summary: 重跑可获得的容器，分别禁用推理增强或将单成员分数平均与集成比较
practice: 定位用半径7.5微米匹配及汇总F1，分类按两类召回均值评，表2–3列方法
counterevidence: §4.5 测试时增强的检测F1中位增益−0.042点。图6热点与困难区排名可变
key_findings: 表2 KongNet .740，RF-DETR .693。表3 DINOv3-H 平衡准确率 .908，常规 ConvNeXt V2 .900，ROC AUC 次序相反
read_depth: full-text
evidence_loc: §§2–4、表1–3、图6、8。PDF镜像全文及 https://deepmicroscopy.org/insights-from-the-midog-2025-challenge-paper
limitations: 各处参赛数口径不一，只按榜内有排名队伍计数，未全量核单队选模。预印本未作为正式期刊成果
```

### D5

```paper
title: Self-Supervised Visual Prompting for Cross-Domain Road Damage Detection
year: 2026
venue: IEEE/CVF WACV
venue_type: conference-main
url: https://openaccess.thecvf.com/content/WACV2026/papers/Xiao_Self-Supervised_Visual_Prompting_for_Cross-Domain_Road_Damage_Detection_WACV_2026_paper.pdf
doi: 10.1109/WACV61042.2026.00343
arxiv: 2511.12410
code: https://github.com/xixiaouab/PROBE （框架，完整权重 unknown）
track: field
relevance: 无监督适应与少样本对照，区分 AP50 与多阈值 AP
paper_category: general-algo
problem_and_setting: 训练时可见带标签源图和无标签目标图，少样本另用目标标签
data_and_splits: 道路缺陷跨库，另有 Sim10K→Cityscapes，目标适应和评测图是否交叉 unknown
method_summary: 冻结 ViT-B/16，聚类目标样本学习视觉提示，用分布对齐和轻检测头
practice: 以源模型作对照，补充表分开报告两种 AP，三次均值
counterevidence: 主表3所谓零样本已用未标注目标域，仓库说明完整配方未附
key_findings: 补充表6 Sim10K→Cityscapes 源直接测到适应，AP50 40.1→55.3，多阈值 21.2→30.2
read_depth: full-text
evidence_loc: 主文表2–4，补充 F 表6及协议说明，README
limitations: 源对照权重来源与验证细节未核，无法将优势归因于 FM 或某个单一组件
```

### D6

```paper
title: KongNet: A multi-headed deep learning model for detection and classification of nuclei in histopathology images
year: 2026
venue: Medical Image Analysis 114, 104233
venue_type: journal
url: https://doi.org/10.1016/j.media.2026.104233
doi: 10.1016/j.media.2026.104233
arxiv: unknown
code: https://github.com/Jiaqi-Lv/KongNet_Inference_Main 和 https://huggingface.co/TIACentre/KongNet_pretrained_weights
track: field
relevance: 核实 MIDOG 2025 检测冠军的非 FM 权重及源选择
paper_category: med-algo
problem_and_setting: 中心定位，内部验证，外部决赛盲测。其余任务不并入
data_and_splits: MIDOG++ 随机留10%病例，余下按组织五折，加 CMC、CCMCT、TCGA 伪标签。外部 MIDOG 25 病例数按主办方计
method_summary: 常规 ImageNet EfficientNetV2-L 全量训练，KongNet-Det 只预测中心，不需辅助轮廓任务
practice: 中心热图峰值与去重，独立外测，省去额外掩膜制作。赛方记录三模型及测试时增强
counterevidence: §4.6 多头消融主要在其他任务，未作本赛道固定数据仅换 FM 对照
key_findings: 表7 决赛 F1 .7400、P .7775、R .7059，预赛 .8147 属不同数据
read_depth: full-text+code
evidence_loc: §§3.1.5、3.4、3.6、4.5，表7，inference_MIDOG.py 入口及权重清单
limitations: 入口脚本与赛时完整容器的等同性未核，自动标签上游重叠未知
```

### D7

```paper
title: RF-DETR for Robust Mitotic Figure Detection: A MIDOG 2025 Track 1 Approach
year: 2026
venue: MICCAI 2025 MIDOG Challenge Proceedings, Springer
venue_type: workshop
url: https://link.springer.com/chapter/10.1007/978-3-032-25180-0_11
doi: 10.1007/978-3-032-25180-0_11
arxiv: 2509.02599
code: unknown
track: field
relevance: 确认同赛 RF-DETR 使用 DINOv2 以及预赛与正式成绩的区别
paper_category: med-algo
problem_and_setting: 源任务微调，预印本用验证 mAP50 早停，决赛容器盲测
data_and_splits: 作者报 MIDOG++，380²图块，预印本7:1.5:1.5切分，患者隔离未知。赛方表还列额外数据
method_summary: DINOv2 骨干配查询式 RF-DETR，预印本讨论难负例
practice: 开发时关注域比例和早停，最终按赛制报告 F1
counterevidence: 预印本讨论改变内部划分敏感。决赛与冠军不是相同训练预算
key_findings: 正式摘要 F1 .693、R .742、P .650。预印本 .789 来自预赛
read_depth: full-text
evidence_loc: arXiv 预印本全文第1–3页，正式版仅核摘要，D4表2
limitations: 正式版于2026-07-02上线，训练配方版本差异及决赛模型选择链未能完整核实
```

### D8

```paper
title: Prototype-Anchored Generalized Manifold Regression for Unknown-Domain Object Detection
year: 2026
venue: arXiv
venue_type: preprint
url: https://arxiv.org/abs/2607.07192
doi: unknown
arxiv: 2607.07192
code: unknown
track: field
relevance: 补充跨库源选模的照片到艺术图检测，区分六类与二十类
paper_category: general-algo
problem_and_setting: VOC 源监督，用 VOC07 test 选择检查点后测试艺术库。天气任务的选模细节另待查
data_and_splits: VOC07+12 trainval 共16551图。Comic 与 Watercolor 各六个重叠类，Clipart 二十类。上游相似图未知
method_summary: CLIP 文本、视觉扰动和 AdaIN 合成特征，利用类别原型回归。各检测器的初始化细节不全
practice: 遵循 mAP50，源选模与按类别 AP 分解
counterevidence: 表VI中 C-Gap 与原作附表A.2的数值不一致，不能按同一实现解释
key_findings: 表VI Swin-T 源88.7，Comic 40.4、Watercolor 63.2、Clipart 45.6
read_depth: full-text
evidence_loc: §§III–IV，表 I、VI–IX
limitations: 源测试集充当选模集。R101、Swin-T、DINOv2 各自如何与 CLIP 权重衔接未逐项交代
```

### D9

```paper
title: GIFT: Representation Geometry Matters for Single-Domain Generalized Object Detection
year: 2026
venue: arXiv
venue_type: preprint
url: https://arxiv.org/abs/2610.35374
doi: unknown
arxiv: 2610.35374
code: unknown
track: field
relevance: 固定视觉 FM 换参数高效调法，独立核查版本差异
paper_category: general-algo
problem_and_setting: 单晴天源训练12轮，目标四天气，Cityscapes-C 为另列人工扰动
data_and_splits: 附B 写 DWD 源18205图训练、8313评估，图数和天气对应与 D1 记录不同，场景去重未知
method_summary: 在 DINOv2-L 上学习反射变换及通道缩放，使用 DINO 检测头或 Faster R-CNN
practice: 四域平均 mAP50 作 mPC，和冻结、LoRA、VPT、Cauvis 同表
counterevidence: 表5 LoRA 夜晴59.3低于冻结59.5，调参未必逐域更高
key_findings: 表3–5 DINO头冻结54.1，LoRA54.9，Cauvis57.5，GIFT59.4，最差夜雨49.9
read_depth: full-text
evidence_loc: §§3–4，表3–5，附A.3、B、C.1
limitations: 无确定检查点选择流程，不列严格直测排名，非 FM 必要性试验
```

### D10

```paper
title: Exposure-Conditioned Depth-Free Space-Variant Defocus Augmentation for Single Domain-Generalized Detection
year: 2026
venue: arXiv
venue_type: preprint
url: https://arxiv.org/abs/2612.13333
doi: unknown
arxiv: 2612.13333
code: unknown
track: field
relevance: 2026-12-08 的新检索线索，仅记录摘要
paper_category: general-algo
problem_and_setting: 作者称单源泛化检测，推理与选模 unknown
data_and_splits: unknown
method_summary: 摘要称联合模拟光学离焦、曝光、传感器和成像处理
practice: unknown
counterevidence: unknown
key_findings: unknown
read_depth: abstract-only
evidence_loc: 摘要
limitations: 未核原表、完整协议或预训练类型，未作效果判断
```

### D11

```paper
title: The 9th AI City Challenge
year: 2025
venue: IEEE/CVF ICCV Workshops
venue_type: workshop
url: https://openaccess.thecvf.com/content/ICCV2025W/AICity/papers/Tang_The_9th_AI_City_Challenge_ICCVW_2025_paper.pdf
doi: 10.1109/ICCVW69036.2025.00579
arxiv: unknown
code: unknown
track: field
relevance: 不限定模型的鱼眼道路检测挑战赛方案采样入口
paper_category: general-algo
problem_and_setting: Track 4 训练验证和初赛可反馈，决赛内部集在 Jetson 上评测
data_and_splits: FishEye8K 共18摄像头，5288训练和2712验证。FishEye1K_eval 初赛，内部集决赛。跨相机场景排重未知
method_summary: 队伍各用模拟畸变、合成贴图、亮度处理、蒸馏或融合
practice: 动机为鱼眼畸变、小目标与部署时延。抽述高位方案而非统一受控消融
counterevidence: §4.4、5.4 临时榜与最终指标和数据均不同
key_findings: Track 4 有91队参与，最终榜综合 F1 与归一化速度，方法清单不全，不推断 FM 比例
read_depth: full-text
evidence_loc: §§1、3.4、4.4、5.4
limitations: 非完整逐队权重与选模审计，不能进入统一 AP50 排名
```

### S1

```paper
title: A Re-Parameterized Vision Transformer (ReVT) for Domain-Generalized Semantic Segmentation
year: 2023
venue: ICCV Workshops, OODCV
venue_type: workshop
url: https://openaccess.thecvf.com/content/ICCV2023W/OODCV/papers/Termohlen_A_Re-Parameterized_Vision_Transformer_ReVT_for_Domain-Generalized_Semantic_Segmentation_ICCVW_2023_paper.pdf
doi: unknown
arxiv: 2308.13331
code: https://github.com/ifnspaml/revt-domain-generalization#trained-weights
track: protocol
relevance: 单源训练与开发域数量不同，显式说明检查点、增强及融合选择。保留工作坊论文因细节可追查。
paper_category: general-algo
problem_and_setting: 合成街景到真实像素分类，最后一步权重直接推理，另有跨域开发集。
data_and_splits: GTA5 12403训练，6382开发。SYNTHIA 6580训练，2820开发。以其一训练时另域开发集及Cityscapes训练中500张作选择。评估用Cityscapes、BDD、Mapillary、ACDC、KITTI。路线重叠与上游暴露未知。
method_summary: ImageNet预训练SegFormer，多次训练采用不同初始化或分形混合与双边滤波增强。编码器权重平均，接原解码器。
practice: §4.3 明示不用目标测试挑轮次。Cityscapes另取训练部分参与超参开发，不能视为从未见过该库。
counterevidence: 表4同样合并编码器在DeepLabv3+标准优化配置开发分34.7降至31.9，换优化配置则35.3升至38.5。表6外集事后最高组合与开发选出的不一致。
key_findings: 表7 GTA5训练加异域开发，B5在BDD从43.32至48.01，在Mapillary从46.85至52.76，19类。附表12 SYNTHIA训练，16类，BDD为35.19至40.30。
read_depth: full-text
evidence_loc: §4.1–5.3，表1–7，补充B节及表8–12，仓库README的Usage、Trained weights
limitations: 共享合并后的编码器，三解码器离散度不能推为完整模型种子方差。BM含开发域。
```

### S2

```paper
title: PASTA: Proportional Amplitude Spectrum Training Augmentation for Syn-to-Real Domain Generalization
year: 2023
venue: ICCV
venue_type: conference-main
url: https://openaccess.thecvf.com/content/ICCV2023/papers/Chattopadhyay_PASTA_Proportional_Amplitude_Spectrum_Training_Augmentation_for_Syn-to-Real_Domain_Generalization_ICCV_2023_paper.pdf
doi: 10.1109/ICCV51070.2023.01767
arxiv: 2212.00979
code: https://github.com/prithv1/PASTA
track: protocol
relevance: 常规增强与自监督预训练的组合证据，分类结果不能替代密集预测。
paper_category: general-algo
problem_and_setting: 三个合成到真实场景，分割、检测、分类分别按域内验证或末轮选取，无目标梯度训练。
data_and_splits: GTAV训练子集到C、BDD、Mapillary验证集。Sim10K全量到C的car。VisDA-C合成部分九一分训验，真实部分评12类。预训练与目标重复未知。
method_summary: 在源图傅里叶幅度谱上对不同频率施加不等强度随机扰动，后接通用增强。
practice: 附表1列学习率、检查点和监督ImageNet初始化。分类另换同一ViT-B/16的DINO自监督初始化。
counterevidence: 表2 R101检测单PASTA 55.2低于RandAug 57.2，组合59.9。图4目标检测灵敏度分析，增强参数首次选择来源未明。
key_findings: 表1 R50的G到C、BDD、M为44.12、40.19、47.11 mIoU，三种子均43.81±0.74。表3相同增强下监督与DINO为58.08及63.55类均衡准确率。
read_depth: full-text
evidence_loc: §4–5，表1–6及8、图4，附录A.1表1，仓库Experiments
limitations: 部分基线来自其他论文，表1 RandAug均值与三域算术平均不合。各任务训练数据不同。
```

### S3

```paper
title: Stronger, Fewer, & Superior: Harnessing Vision Foundation Models for Domain Generalized Semantic Segmentation
year: 2024
venue: CVPR
venue_type: conference-main
url: https://openaccess.thecvf.com/content/CVPR2024/papers/Wei_Stronger_Fewer__Superior_Harnessing_Vision_Foundation_Models_for_Domain_CVPR_2024_paper.pdf
doi: 10.1109/CVPR52733.2024.02704
arxiv: 2312.04265
code: https://github.com/w1oves/Rein
track: protocol
relevance: 固定骨干分别改变训练方式，同时核非FM骨干，外测参与超参数选择。
paper_category: general-algo
problem_and_setting: 作者称DGSS，源像素标注训练适配模块和解码器。没有点框条件。目标验证指标参与选方法。
data_and_splits: GTAV单源及叠加Synthia、UrbanSyn到Cityscapes、BDD100K、Mapillary验证集。Cityscapes到真实ACDC与人工Cityscapes-C。上游近重复未知。
method_summary: Mask2Former搭配CLIP、DINOv2、SAM等图像编码器，加入可训练token与掩膜查询连接。
practice: 表2比较冻结、全调、Rein。§4.3图4和表9按外测消融选长度100和秩16。
counterevidence: 表2 CLIP全调均值51.1比冻结52.4低，MAE在BDD的Rein不及全调。表3高斯噪声6.2低于HGFormer的27.2。
key_findings: 表2固定DINOv2-L由冻结到Rein三目标均值61.1至64.3。表5三合成源到C为78.4，加1/16的C标注后82.5。
read_depth: full-text+code
evidence_loc: §4.1–4.3，表1–9、图4，README与configs/dinov2_citys2acdc/rein_dinov2_mask2former_512x512_bs1x4.py的train_cfg及default_hooks
limitations: 读取的是Cityscapes至ACDC配置，未核GTAV全部执行日志，仓库部分数字不同。未见主要外测种子方差。
```

### S4

```paper
title: Rein++: Efficient Generalization and Adaptation for Semantic Segmentation With Vision Foundation Models
year: 2026
venue: IEEE Transactions on Pattern Analysis and Machine Intelligence 48(8), 9826–9843
venue_type: journal
url: https://arxiv.org/abs/2508.01667
doi: 10.1109/TPAMI.2026.3681631
arxiv: 2508.01667
code: https://github.com/w1oves/Rein
track: protocol
relevance: S3团队新增无监督适应分支，可以在同一研究内区分使用无标签目标训练的增量。非独立复验。
paper_category: general-algo
problem_and_setting: 先用源域标签训练Rein-G。Rein-A用无标签目标训练，分开计。
data_and_splits: GTAV到Cityscapes验证，另有多源及Cityscapes到真实恶劣天气。GTAV单源和多源不同，Cityscapes测试分辨率较S3改变。上游暴露未知。
method_summary: 冻结FM，训练参数高效模块和分割头。适应期用教师伪标签、掩膜训练、跨域混合、SAM2掩膜语义迁移。
practice: 表III比较冻结、全调、Rein-G。表IX–XI拆开适应及SAM版本。§VI-A10–11仍有按性能选择超参。
counterevidence: 表III以Cityscapes为源测ACDC、BDD、Mapillary时，EVA02-L全调平均69.0高于Rein-G的67.5。不能泛称适配器总是胜出。
key_findings: 表II与IX GTAV到Cityscapes，DINOv2-L 70.7至76.9，Radio-G 71.9至78.2，后者各自使用无标签目标。表XI同一适应方案SAM1 75.5，SAM2 76.9。
read_depth: full-text
evidence_loc: 公开稿§V、§VI-A3/A10–11/B，表II–IV及VIII–XI。PubMed 41950134核期刊，仓库2026-10-30公告
limitations: 数字取2025-08-03公开稿，期刊正文差异未知。表II和III个别数值不同，训练代码及权重发布不全。
```

### S5

```paper
title: Do Vision Foundation Models Enhance Domain Generalization in Medical Image Segmentation?
year: 2025
venue: Computer Vision – ECCV 2024 Workshops, LNCS 15640, 185–200
venue_type: workshop
url: https://arxiv.org/abs/2409.07960
doi: 10.1007/978-3-031-91672-4_12
arxiv: 2409.07960
code: https://github.com/kerem-cekmeceli/Foundation-Models-for-Medical-Imagery
track: protocol
relevance: 医学语义分割双向反例，明确排除有预训练数据交集的任务，保留工作坊因其提供逐方向原表。
paper_category: med-domain
problem_and_setting: 源标注训练分割，未报告真值框输入，跨域分数用于选择解码器和PEFT。
data_and_splits: 前列腺NCI与院内，腰椎VerSe与MRSegV。MedSAM训练使用NCI和BraTS，故相关组合排除。HCP、BraTS的不同序列可能来自同一对象。
method_summary: 比较多种解码器并选HQHSAM，分别给DINOv2、SAM、MedSAM、MAE选Rein-LoRA、Rein、Ladder、冻结。
practice: §4.1–4.2 使用ID及DG平均选择策略。仓库另说明以验证体积Dice选检查点。
counterevidence: 表7 NCI到院内SAM-B为23.49低于普通U-Net的25.39。表6 VerSe到MRSegV，MedSAM-B源88.17而外测2.54。
key_findings: 表6 VerSe到MRSegV冻结MAE-L 53.58，反向DINOv2-L 46.77。表7 NCI到院内DINOv2-B 31.11，反向61.76。单位为Dice百分制。
read_depth: full-text
evidence_loc: 公开稿§3–4、表1–4和附表5–8，代码库README的Training and Testing，ETH书目
limitations: 院内数据不公开，跨域参与选法，未核每名患者是否跨库重叠，不能隔离权重贡献。
```

### S6

```paper
title: Medical Image Segmentation: Foundation Model Adaptation versus Task-Specific Training
year: 2026
venue: arXiv, 2026-11-10
venue_type: preprint
url: https://arxiv.org/abs/2611.14519
doi: unknown
arxiv: 2611.14519
code: https://github.com/emrekutlusan/foundation-model-vs-scratch-medical-segmentation
track: protocol
relevance: 预印本，明确用源验证集选超参，且给出重复审计和反例。各家族预算不同。
paper_category: med-domain
problem_and_setting: 息肉、乳腺超声及皮肤镜二元分割，仅在源域适配，未用外集选模型。逐图统计Dice及边界质量。
data_and_splits: Kvasir-SEG与CVC-ClinicDB联合训练1305验证145。BUSI去重后479/54。ISIC2018 2075/519。CVC-T的60图也在CVC-ColonDB。ISIC不同年份同档案，PH2独立。患者交集与预训练接触未知。
method_summary: DINOv2-S加单层头，比较冻结、BitFit、LoRA或全调，另比从头训练的普通与残差U-Net。
practice: §3.5声明仅按源验证Dice选检查点、学习率、秩和配置。分割结果先按图计算再平均。
counterevidence: 表5在ETIS两像素容差NSD普通U-Net 0.496高于LoRA 0.478。表19冻结DINOv2-S在ETIS为0.4947 Dice。表16三种子20轮下LoRA与全调在ETIS差异未达显著，不等于等效。
key_findings: 表5单种子40轮LoRA与300轮普通U-Net，ColonDB为0.7694对0.7382，ETIS为0.6984对0.6321，BrEaST为0.7133对0.6545，BUS-UCLM为0.7046对0.6320。
read_depth: full-text
evidence_loc: §3.1–3.6、表1–5、16、19、§5.4及Code availability
limitations: 未经同行评审，单骨干，多数对照单种子，架构、增强和预算不同，皮肤镜输入分辨率不齐，乳腺集内值来自验证集。仓库实际可用性未核实。
```

### I1

```paper
title: CellSAM: a foundation model for cell segmentation
year: 2025
venue: Nature Methods, online
venue_type: journal
url: https://www.nature.com/articles/s41592-025-02879-w
doi: 10.1038/s41592-025-02879-w
arxiv: 2311.11004
code: https://github.com/vanvalenlab/cellSAM 及 https://cellsam.deepcell.org
track: neighbor
relevance: 非血液贴壁细胞显微实例与人工框的区别
paper_category: med-algo
problem_and_setting: 多源自动实例分割，留出LIVECell。另用真值框或每细胞系十视野
data_and_splits: 十组来源，LIVECell去重叠区，人工质量分层，少样本取自good测试子集，预训练重合未知
method_summary: SAM ViT-B与Anchor DETR共享编码器，CellFinder自动框，调整neck并单图聚类改框阈值
practice: 以自动框替代耗时逐实例人工提示，另训Cellpose通用和专用模型
counterevidence: 扩展图4–5及讨论，十视野不能恢复SH-SY5Y，真值框为另一种输入
key_findings: 扩展图4a LIVECell通用模型F1由Cellpose 0.13到CellSAM 0.40，IoU阈0.5
read_depth: full-text
evidence_loc: Methods datasets、thresholding、metrics，扩展图1、4–5
limitations: 手动整理测试集、少样本划分及开发阶段未全核实，无法只归因SAM
```

### I2

```paper
title: Segment Anything
year: 2023
venue: ICCV
venue_type: conference-main
url: https://openaccess.thecvf.com/content/ICCV2023/papers/Kirillov_Segment_Anything_ICCV_2023_paper.pdf
doi: 10.1109/ICCV51070.2023.00371
arxiv: 2304.02643
code: https://github.com/facebookresearch/segment-anything
track: field
relevance: 核实自然实例零样本模块上游框来源
paper_category: general-algo
problem_and_setting: SAM无目标掩膜训练，整套系统使用目标监督的ViTDet-H输出框
data_and_splits: COCO和LVIS v1验证集，分别有目标任务训练的检测器
method_summary: MAE预训练ViT-H和SA-1B，框提示后再输入高置信掩膜细化
practice: 固定同一检测器换掩膜生成方式
counterevidence: 补充表7两套AP均低于ViTDet，人评方向相反
key_findings: COCO mask AP 46.5对51.0，LVIS 44.7对46.6
read_depth: full-text
evidence_loc: 主文§7，补充E.4表7及图13
limitations: 上游接触B，不是全系统跨库直测。ViTDet本身不能当纯无预训练对照
```

### I3

```paper
title: EDAPS: Enhanced Domain-Adaptive Panoptic Segmentation
year: 2023
venue: ICCV
venue_type: conference-main
url: https://openaccess.thecvf.com/content/ICCV2023/papers/Saha_EDAPS_Enhanced_Domain-Adaptive_Panoptic_Segmentation_ICCV_2023_paper.pdf
doi: 10.1109/ICCV51070.2023.01762
arxiv: 2304.14291
code: https://github.com/susaha/edaps
track: protocol
relevance: 全景模型中单独报告的实例mAP和语义mIoU
paper_category: general-algo
problem_and_setting: SYNTHIA有标注，Cityscapes训练集无标签适应，验证集评测
data_and_splits: 9400合成图，2975真实训练、500验证图，16类交集含6个可数类
method_summary: MiT-B5共享编码器，实例和语义分头，加自训练、平均教师、特征距离和稀有类采样
practice: 表8同网依次增加训练组件，三种子
counterevidence: 表8全配方全景更优但实例mAP低于只加自训练与平均教师
key_findings: 源对照实例22.0到34.4，语义33.0到57.5，全景21.6到41.2
read_depth: full-text
evidence_loc: §4，表1、6、8
limitations: 源行的开发和挑轮日志未证，仅作适应的同表对照。mAP阈值实现未独立验证
```

### I4

```paper
title: A Multi-Organ Nucleus Segmentation Challenge
year: 2020
venue: IEEE Transactions on Medical Imaging
venue_type: journal
url: https://pmc.ncbi.nlm.nih.gov/articles/PMC10439521/
doi: 10.1109/TMI.2019.2947628
arxiv: unknown
code: https://monuseg.grand-challenge.org/
track: field
relevance: 2018年病理实例分割队伍分母与旧称generalized nucleus segmentation
paper_category: med-domain
problem_and_setting: 同挑战训练30图，盲测14图，按图均值AJI
data_and_splits: H&E组织，七器官训练与七器官测试中两种新器官。每患者切片取一个千像素方块
method_summary: 32队，综述颜色归一化、增强、U-Net及分水岭
practice: 以分实例的AJI惩罚合并、拆分与背景误检
counterevidence: 作者对前五名事后集成，未作为独立盲测方案
key_findings: 表III首位0.691，21队用U-Net变体，17队用分水岭
read_depth: full-text
evidence_loc: Dataset and Competition Rules，表II–III，Summary of Segmentation Techniques
limitations: 方案表不系统报告初始化，不能仅凭年代判定FM阴性。跨器官不能换成跨库
```

### N1

```paper
title: How well do frozen foundation models transfer? A calibration-focused benchmark for diabetic retinopathy grading
year: 2026
venue: Frontiers in Medicine
venue_type: journal
url: https://pmc.ncbi.nlm.nih.gov/articles/PMC13128382/
doi: 10.3389/fmed.2026.1815982
arxiv: unknown
code: https://github.com/opisthion06/diabetic_retinopathy ，归档 https://doi.org/10.5281/zenodo.19210682 ，视觉权重 https://huggingface.co/google/medsiglip-448 与 https://github.com/rmaphoh/RETFound ，任务头权重 unknown
track: neighbor
relevance: 在相同冻结与分类头方案下，医学图文和眼底自监督相对常规 ImageNet 得出相反方向。
paper_category: med-domain
problem_and_setting: 单源 APTOS 2019 训练二分类和五级分级头，锁定后外测 MESSIDOR-2，无目标调温和选模。
data_and_splits: 3,662 张源图按图五折，患者交叠未知。目标 874 人 1,744 张图。表 1 排除 EyePACS，MedSigLIP 预训练重叠仍未知。
method_summary: 冻结视觉分支，训练 512 单元 MLP。折内五种子平均概率，源验证早停和温度缩放。
practice: 作者用冻结特征对照迁移能力，并检验温度缩放及不同头。
counterevidence: 表 3 中 RETFound 二分类外测 AUC 低于 EfficientNet-B0，但外测 F1 更高。§4.5 源校准不保证转移。
key_findings: 表 3，MedSigLIP、RETFound、EfficientNet-B0 外测 AUROC .915/.697/.745，宏 F1 .450/.247/.291 为五级任务。
read_depth: full-text
evidence_loc: §§2.1–2.8、3.2–3.4、4.7–4.8，表 1–3。
limitations: 448 与 224 像素输入不同。表 2 与表 3 的差值略异，不能互套区间。未比较完整微调。
```

### N2

```paper
title: A foundation model for generalizable disease detection from retinal images
year: 2023
venue: Nature
venue_type: journal
url: https://www.nature.com/articles/s41586-023-06555-x
doi: 10.1038/s41586-023-06555-x
arxiv: unknown
code: https://github.com/rmaphoh/RETFound_MAE ，权重入口 RETFound_mae_natureCFP，预处理 https://github.com/rmaphoh/AutoMorph
track: neighbor
relevance: 眼底自监督预训练后单源微调的直接外测，不能和冻结二分类跨文相减。
paper_category: med-algo
problem_and_setting: APTOS 2019 等单库源监督五级分级，验证 AUROC 选择检查点，外测另库。
data_and_splits: 印度 APTOS、IDRiD，法国 MESSIDOR-2，按 ICDR 五级；患者去重和 AutoMorph 暴露 unknown。
method_summary: ImageNet-1k 自监督后用眼底照 904,170 张做 MAE 训练；保留 ViT-L/16 编码器并微调。
practice: 作者直接比较 ImageNet 监督、ImageNet 自监督、仅视网膜自监督与两阶段预训练。
counterevidence: 图 2a、b 显示内外差距，正文的 IDRiD 两处均值和区间完全相同，补表未核。
key_findings: 图 2 及正文，APTOS 域内 .943，转 IDRiD .822、转 MESSIDOR-2 .738，均为五级宏 AUROC，5 种子。
read_depth: full-text
evidence_loc: Results 眼病诊断，图 2，Methods 的 Image preprocessing、Adaptation to downstream tasks、Evaluation and statistical analysis。
limitations: 未控制全部数据规模和预训练成本。其他方向训练用过这些库，不能认证所有超参数均独立。
```

### N3

```paper
title: FAR-POLYP-SEG: A Prospective Single-Center Colonoscopy Dataset for Colorectal Polyp Segmentation with Patient-Level Metadata and Baseline Cross-Dataset Evaluation
year: 2026
venue: Journal of Imaging Informatics in Medicine
venue_type: journal
url: https://link.springer.com/article/10.1007/s10278-026-02268-5
doi: 10.1007/s10278-026-02268-5
arxiv: unknown
code: https://github.com/FAR-POLYP-SEG/Codes ，数据 https://doi.org/10.5281/zenodo.20284781 ，权重 unknown
track: neighbor
relevance: 常规分割强对照，明确排除目标选模和适应。
paper_category: med-domain
problem_and_setting: 单源阳性帧分割，五折模型固定直测 Kvasir-SEG。
data_and_splits: FAR 187 名阳性患者 432 帧，患者分折。目标 1,000 张阳性图，未核逐图上游排重。
method_summary: 比较 U-Net 系列、PraNet、nnU-Net 和 YOLO，统一 256²，概率恢复尺寸后固定 .5 阈值。
practice: 作者检验患者级分组下的外部 Dice，并单测正常黏膜假阳性。
counterevidence: 表 6 的源正常帧误检率与阳性 Dice 的优劣次序明显不同。
key_findings: 表 4–5，PraNet Dice .7552→.8288，U-Net MiT-B0 .7369→.8243，nnU-Net .7460→.8180；外部前三两两未显著。
read_depth: full-text
evidence_loc: Training and Evaluation Protocol、External Validation on Kvasir-SEG、表 4–6，仓库 README 的 E1/E4。
limitations: 未做反向迁移、FM 对照及外部阴性评估，模型训练预算不同。
```

### N4

```paper
title: Assessing generalisability of deep learning-based polyp detection and segmentation methods through a computer vision challenge
year: 2024
venue: Scientific Reports
venue_type: journal
url: https://pmc.ncbi.nlm.nih.gov/articles/PMC10805888/
doi: 10.1038/s41598-024-52063-x
arxiv: unknown
code: https://github.com/sharib-vision/EndoCV2021-polyp_det_seg_gen ，各队入口表 1，权重 unknown
track: neighbor
relevance: 相同赛制内的检测、分割和选择偏差，分开计算参赛队。
paper_category: med-domain
problem_and_setting: C1–5 白光训练，跨中心、窄带与序列测试。前两轮含 C6 样本并筛队。
data_and_splits: 训练 3,242 帧，测试 777 帧，患者未见；C6 的 432 序列帧第三轮才加入。
method_summary: 原表比较 FCOS、Mask R-CNN、YOLOv5、EfficientDet，另有语义分割级联、多尺度或集成。
practice: 作者将精度、偏差、运行时间分列。多队用集成，未用统一预算做因果消融。
counterevidence: 表 2 的平均检测分数最高队非综合排名第一，表 3 的各测试子集领先者不同。
key_findings: 表 2 的 HoLLYS_ETRI Avg_det .491，AIM_CityU .450 且综合第一；表 3 的 Aggcmab 在 C6 序列 Seg_score .788。
read_depth: full-text
evidence_loc: Methods 三轮及评价公式，表 1–3，图 4–5。
limitations: 同库目标中心用于选拔，不能把新序列解释为全流程新中心。表 1 未充分披露上游权重。
```

### N5

```paper
title: Microscopy Cell Segmentation: Review and Benchmarking of Task-Specific and Foundation Models
year: 2026
venue: Journal of Imaging
venue_type: journal
url: https://www.mdpi.com/2313-433X/12/7/297
doi: 10.3390/jimaging12070297
arxiv: unknown
code: https://github.com/diegomartiperezz/MicroscopyCellSegmentation ，权重 unknown
track: neighbor
relevance: 外测仅取非血液荧光和明场实例，训练含 T 细胞，单列边界。
paper_category: med-domain
problem_and_setting: DSB18、Aureus 及 T-cell 混合训练，作者称 Breast 与 Flow Chamber 仅测试。
data_and_splits: Breast 16 图，Flow Chamber 时序 57 帧。§3.3.2 作者称外部帧均未参与上游训练，未独立核实。
method_summary: YOLOv8n 框提示 SAM-B 只调掩膜解码器，StarDist 从头训练，Cellpose-SAM 再训，CellSAM 直接使用。
practice: 用自动框降低密集细胞的提示冲突，另对照不用人工提示的流场方案。
counterevidence: §3.2 承认无增强可能偏向预训练系统。表 A2 在 Breast AP90 上 YOLO-SAM 略高。
key_findings: 表 5，Breast/Flow 的掩膜 mAP .50:.05:.90，Cellpose-SAM .813/.766，YOLO-SAM .791/.643，StarDist .573/.047，CellSAM .770/.697。
read_depth: full-text
evidence_loc: §§3.1–3.5，表 4、5、A1、A2，局限。
limitations: 样本小，无区间，归一化及验证数据来源不全。无法纯化权重或非血液源训练效应。
```

### N6

```paper
title: OCELOT 2023: Cell detection from cell–tissue interaction challenge
year: 2025
venue: Medical Image Analysis
venue_type: journal
url: https://arxiv.org/abs/2509.09153
doi: 10.1016/j.media.2025.103751
arxiv: 2509.09153
code: https://github.com/lunit-io/ocelot23algo/tree/main/evaluation ，权重 unknown
track: neighbor
relevance: 点检测的可核参赛样本，不能充当跨库框检测。
paper_category: med-domain
problem_and_setting: 细胞点标签联合组织区域，验证榜可用，禁止额外训练集，公开预训练可披露后使用。
data_and_splits: TCGA 六器官按 WSI 随机分组，患者级重叠 unknown，非跨库。
method_summary: 分割图转细胞点，利用局部组织上下文。冠军 CellViT 变体用 SAM 初始化、LoRA 及集成。
practice: 表 3 逐队列权重及策略，前五中一个 SAM，三个 ImageNet，一个 N/A。
counterevidence: 表 4 常规 ImageNet SegFormer 队在平均 F1 只低 .23 点，不能归因或判等效。
key_findings: 表 4 按 3 μm 半径两类平均 F1，Li 72.44 [69.04,75.23]，Millward 72.21 [69.13,74.84]。
read_depth: full-text
evidence_loc: §§2.2–2.4、3.1–3.5，表 3–4。
limitations: 前五不代表全部参赛者，也没有测这些队的独立外库性能。
```

### N7

```paper
title: Impact of tissue staining and scanner variation on the performance of pathology foundation models: a study of sarcomas and their mimics
year: 2026
venue: The Journal of Pathology: Clinical Research
venue_type: journal
url: https://pmc.ncbi.nlm.nih.gov/articles/PMC12932120/
doi: 10.1002/2056-4538.70080
arxiv: unknown
code: https://github.com/cbhindex/path_foundation_variation ，权重 unknown
track: neighbor
relevance: 同片重扫、跨机构染色、目标标签混训三个条件能分开看。
paper_category: med-domain
problem_and_setting: 14 类软组织肿瘤与类似病变；来源 C1 训练，比较仅 C1 和再加入 C4 有标签样本。
data_and_splits: C1 分 835/279/280 片，C4 据表 1 分 121/813 片。C3 重扫对象部分取自 C1/C2。
method_summary: 图块表征加注意力 MIL 依验证损失早停，整片表征加逻辑回归。
practice: 作者用同标本控制扫描条件，测试染色和训练数据多样性。
counterevidence: 图 3 加入 C4 后部分模型 C1 下降；图 5 不同模型对设备变化反应不同。
key_findings: 图 1、3，六种病理 FM 均优于 ResNet50，但在多机构染色测试上都下降，加 121 张 C4 标注后图块 FM 回升。
read_depth: full-text
evidence_loc: 表 1，图 1–5，统计和队列说明，Results。
limitations: C4 正文有训练/测试措辞冲突，患者独立性及上游接触未知。不能将 1,243 张 C2 图当作同数独立病例。
```

### N8

```paper
title: CrossEarth-SAR: A SAR-Centric and Billion-Scale Geospatial Foundation Model for Domain Generalizable Semantic Segmentation
year: 2026
venue: arXiv
venue_type: preprint
url: https://arxiv.org/html/2603.12008v1
doi: unknown
arxiv: 2603.12008
code: https://github.com/VisionXLab/CrossEarth-SAR ，权重见仓库 Benchmarks Model Weights with Configs
track: neighbor
relevance: 跨区域及传感器语义分割，比较两类 FM 和同一权重配适配器。
paper_category: general-algo
problem_and_setting: 源标签训练解码器或另调适配器，目标测试。下游验证域与检查点选择未知。
data_and_splits: 六库 22 种划分，作者声明与新增预训练集不重叠。配准光学图、初始权重、地理邻接未核。
method_summary: DINOv2 加 SAR 持续预训练和物理信息路由的稀疏专家，光学图经教师模型生成部分训练标签。
practice: 冻结骨干训解码器，对照 Earth-Adapter。官方两份配置每 5,000 步验证。
counterevidence: 表 3，D2O 与 D2F 上未加适配器的 SAR-L 分别低 .5 和 .9 点；A2S 同分。
key_findings: 表 3，O2D 的 mIoU 由 DINOv2 17.8 到 SAR-L 23.7，加适配器 23.1；D2O 分别 10.1、9.6、11.3。
read_depth: full-text+code
evidence_loc: §§4–5，表 1、3、7、11–12，configs/CrossEarthSAR_dinov2 下 O2D、D2F 配置 train_cfg、default_hooks。
limitations: 预印本。表 11、12 个别类均值与主表有出入。未核实继承的验证配置，未见种子误差，无法确认纯源选模，架构和任务上游预算一起改变。
```

### N9

```paper
title: NucFuseRank: Dataset Fusion and Performance Ranking for Nuclei Instance Segmentation
year: 2026
venue: Bioengineering
venue_type: journal
url: https://www.mdpi.com/2306-5354/13/8/886
doi: 10.3390/bioengineering13080886
arxiv: unknown
code: https://github.com/masih4/NucleiAnalysis ，权重 unknown
track: neighbor
relevance: 核实例分割中的多源混训、染色处理与利用目标测试排名选源的反例。
paper_category: med-domain
problem_and_setting: 十库独立训练后按统一测试集表现逐次融合，另测 PanNuke 并将 CellSAM 作对照。
data_and_splits: 每库保留 14 个图块，源 8:2，PanNuke 与 MoNuSeg、CPM17 有已知构建关系。
method_summary: HoVerNeXt 与 CellViT 固定训练 300 轮，按 IoU>0.5 配对计算 PQ。
practice: 作者实测染色处理，用 MoNuSeg 七器官参考图作增强，比较单库和融合训练。
counterevidence: §4.3.1 染色处理平均 PQ 48.10 降到 47.49，各域方向不一。§4.3.2 警示派生图风险。
key_findings: 图 6、表 3，九库 HoVerNeXt、CellViT 的混合测试集 PQ 63.94、62.34，CellSAM 48.79，不能据此排名纯外测。
read_depth: full-text
evidence_loc: §§2.2、3.1–3.5、4.2–4.3，表 2–3，图 6。
limitations: 测试集决定了源库顺序及取舍，实际初始化和 CellSAM 的提示来源待查。
```

### N10

```paper
title: DeepDRiD: Diabetic Retinopathy—Grading and Image Quality Estimation Challenge
year: 2022
venue: Patterns
venue_type: journal
url: https://pmc.ncbi.nlm.nih.gov/articles/PMC9214346/
doi: 10.1016/j.patter.2022.100512
arxiv: unknown
code: https://github.com/deepdrdoc/DeepDRiD 为数据入口，参赛代码及权重 unknown
track: neighbor
relevance: 早期常规眼底分级前三队技术清单。
paper_category: med-domain
problem_and_setting: 常规双视野眼底分级，允许利用 Set-B 调整，在同库 Set-C 评估。
data_and_splits: 500 名患者四图，300/100/100 人分组，未核上游逐图排重。
method_summary: 前三均用 EfficientNet，前二同任务数据预训练，第三使用有标签和无标签数据。
practice: 作者讨论转移学习、增强和模型整合，原表未给单因素归因。
counterevidence: 表 6–8 可查的前三队不能代表全部 11 队，第三队预训练迁移范围不清。
key_findings: 第一赛道表 8，Xi Fang、Jiang Li、Jaemin Son 的加权 κ 分别 .9303、.9262、.9232。
read_depth: full-text
evidence_loc: Challenge setup、Model pre-training、表 6–8、Results 的 Sub-challenge 1。
limitations: 仅作早期采用证据，不能外推当前比例或当作跨库泛化。
```

### N11

```paper
title: Calibration failure and limited-label recalibration of retinal image classifiers under dataset shift
year: 2026
venue: Discover Artificial Intelligence
venue_type: journal
url: https://link.springer.com/article/10.1007/s44163-026-02520-5
doi: 10.1007/s44163-026-02520-5
arxiv: unknown
code: unknown
track: protocol
relevance: 目标小样本校准与源温度的直接对照
paper_category: med-domain
problem_and_setting: APTOS二分类固定EfficientNet-B0，原样、源温度和用目标标签后校准另列
data_and_splits: 源按图70/15/15，发现源跨划分重复。Messidor-2的523张校准池与1221张测试不交，患者级独立未证
method_summary: ImageNet初始化，五轮内按源验证损失选模型，温度、Platt、beta与保序回归
practice: 检验提升概率可靠性是否也能挽救区分能力
counterevidence: 固定100和200个目标标签的温度结果非单调，正标量温度不改变排序
key_findings: 表2–4等频ECE15原始0.262、源校准0.261、目标100张0.081，原始外测AUROC 0.665
read_depth: full-text
evidence_loc: §2.1–2.6及表1–5
limitations: 0对大于0与需转诊标签不同，图像级bootstrap对同患者的相关性未充分控制
```

### N12

```paper
title: Cross-Sensor and Cross-Population Generalization of Deep Learning Models for Digital Mammography: A Controlled Four-Country Benchmark of Five Backbone Architectures with Statistical Significance Testing
year: 2026
venue: Sensors
venue_type: journal
url: https://pmc.ncbi.nlm.nih.gov/articles/PMC13307299/
doi: 10.3390/s26123911
arxiv: unknown
code: https://github.com/sommossgl/paper-03-density-aware-mammography
track: neighbor
relevance: 放射分类三目标与常规监督起点反例
paper_category: med-domain
problem_and_setting: 美国CBIS-DDSM源验证AUC选轮，向CMMD、DMID、MIAS预测恶性风险，另有校准分析
data_and_splits: 源验证714图，外部1032图、509例、322图，读片和病理参考标准不同，源与目标上游去重未知
method_summary: 518方形，源训练集统计归一化，统一两层头与端到端训练，三种子
practice: 同配方比较ResNet-50、Mammo-CLIP、Mammo-FM、DINOv2，Rad-DINO未外测
counterevidence: 表5在中国DINOv2低于ResNet，英国三种相对差异均未获统计支持
key_findings: 源ResNet-50 0.867最高，外测Mammo-CLIP在中国和印度为0.612和0.644，英国Mammo-FM 0.681最高
read_depth: full-text
evidence_loc: §§3.1–3.6、4.2、表2、5a–c及§5.6，仓库README
limitations: 批量、模型与输入上游不同，验证集兼选模，三次预测同样本非独立。仅单篇补证
```
