# 血细胞显微图像的分类、检测与分割

**检索截止 2026-12-12**　｜　重点 2023 年以来　｜　最近 12 个月另检 2025-12-12 至 2026-12-12　｜　58 项去重论文记录

| 任务 | 反复采用 | 集内同条件领先实例 | 固定模型换库 | 近一年进展与基础模型（FM）证据 |
|---|---|---|---|---|
| 外周血单细胞分类 | CNN、ViT、集成，部分队伍加冻结表征或再微调 [F2–F4,C7] | WBCBench 原赛 13 类宏 F1 **0.777**，冠军用无标签测试图自训练 [F2]。发布版另测，三方案中 ResNet-50 **0.6466** [C1] | 发布版 → PBC / Raabin，五类宏 F1，ConvNeXt-Tiny **0.9650 / 0.7076**，两处均领先 [C1] | 12 月 9 日跨中心研究支持 DinoBloom-B 在两个目标胜通用 DINOv2-B [C2]。另有 5 种子排名反转与 RETFound 落后反例 [C6,C1]。没有统一冠军 |
| 视野检测与计数 | YOLO 系反复出现，亦有 Faster R-CNN、DETR [D1–D3,D9] | TXL-PBC 同一图级划分，BloodContourNet 的 mAP50 / mAP50–95 为 **99.08% / 87.78%** [D3] | 混合外周血与骨髓 B-ALL → 纯外周 AC1，NCA 点定位区域宏 F1 **0.90** [D1]。独立纯外周三类框 AP **无法排名** [D4–D7] | 10 月预印本的点定位没有用 FM。DinoBloom 实际参与后段分型。框检测 FM 净收益证据不足 [D1,D9,C3] |
| 外周血分割 | U-Net 系、Mask R-CNN、点或框提示 [S2,S6,S10] | CellaVision 小库三类语义，表6 加注意力卷积 **0.9611**，再加门控 0.9589 [S2] | Dicle → Raabin 端到端 Dice **0.0411**，定位成功子集 **0.3760**，掩膜来源和汇总待核 [S4]。另有高分但协议不同 [S13] | 11 月血小板工作以 SAM 造标签 [S11]。TransNet–SAM2 两目标有正面差异，选模和筛选存疑 [S3]。独立 FM 优势无法确定 |
| 骨髓单列 | 分类集成、区域检测与浆细胞实例分割 [F5,F6,F8,S7–S9] | DeepHeme 源平均 F1 **0.92**。DLBCL 同院验证 YOLOv5 mAP50 **0.937**。SegPC 冠军专用 IoU **0.9389** [F6,F8,S8] | UCSF → MSK 正常 **0.89**、混合 **0.84**，平均 F1，后者包含前者 [F6]。外部框和实例掩膜无法排名 | 2026 年另有冻结源原型和目标少样本对照 [D1]，四院浸润诊断不提供外测框 AP [F8]。未隔离 FM 效应 |

**证据强度。** 反复采用可以由不同团队的独立方案确认，领域普及率需要无偏分母。分类上，同头比较支持一些血液领域权重提高外测，但同一组权重换目标也可能落后。检测和分割上，严格直测、有强对照、上游暴露可排除三者在所核资料中未能同时满足。本文的“领先”只指旁列条件下数值最高，不保证统计显著或临床有效，不为研究方向排序。

## 检索覆盖与判读方法

四路同日独立建检索线索，学术搜索、出版社、作者公开稿、数据卡和代码互查，领域路先按任务找集合，再用模型和外测词专项补查。下列为实际检索串摘录和检索批次，年份以正式日期或预印本首次公开日期复核。时间未明的不称最新。最近一年列有明确时间的例子，不声称每行就是全网最后发表的一篇。

| 路线 | 实际检索式举例 | 站点、年份、追查锚点 | 排除与缺口 |
|---|---|---|---|
| field 任务样本 | `peripheral blood smear single white cell classification challenge blood cell morphology competition proceedings 2024 2025 classification erythrocyte platelet`、`blood film leukocyte differential count classification systematic review 2024 datasets deep learning`、`bone marrow cytomorphology differential count cell classification benchmark challenge 2024 2025`、`bone marrow smears nucleus and whole-cell instance segmentation benchmark 2025`、`bone marrow smears object detection cell localisation differential count benchmark 2025` | PMC、ISBI、MICCAI、CVF、PMLR、Nature、Frontiers、MDPI、数据卡和 GitHub。主查 2023–2026，追 2011 数据说明、2020–2022 原始基准及旧综述纳入年份。由 [F2] 追参赛稿和发布版，由 [D9] 追三队，由 [S7] 追提交与评测复核 | 不把病人诊断、单细胞二分类、图像流式当框检测。无同口径逐年全样本。检测和分割末尾列更多任务词 |
| field 专项 | `blood cell classification cross-dataset evaluation DinoBloom benchmark single cells Uni-Hema domain generalization`、`bone marrow aspirate cell classification foundation model cross dataset generalization Uni-Hema DinoBloom benchmark external validation 2026`、`"platelet" morphology classification smear cross-dataset generalization red blood cell classification RBC redDINO external validation foundation model` | CVPR、MICCAI 及卫星会、arXiv、Springer、Wiley、作者仓库。沿 [C4] 查 [C3,C6,C10,C11]，另核 CNN、ViT、图文特征、DINO-DETR 和 SAM 的真实角色 | 专项命中不进入采用率分母。派生包和多个版本合并，无法确认权重的单列 |
| protocol 跨集 | `white blood cells classification cross dataset evaluation PBC Raabin LISC train test generalization source only cross-domain BCCD`、`cross-dataset WBC differential classification blood cells unseen stain or microscope external validation unseen test set PBC train LISC`、`"ALL-IDB" classification PBC BCCD vice versa Raabin trained only source WBC domain test "leave-one-lab-out"` | 外测原表、PMC、arXiv、medRxiv、IEEE、MICCAI、GitHub。由 [C6] 反查 [C7] 和 [C5]，由 [D2] 追重标注与引用者，由 [S4] 回查 [S3] 和 [C5]。双向和换设备另列 | 分类探针不代替定位。不同库各训一次不算直测。LISC→Raabin、ALL-IDB 和血小板完整双向矩阵未核齐 |
| neighbor 邻域 | `non blood cytology leave one center out pap smear dataset microscopy nucleus segmentation different scanners`、`histopathology nuclei instance segmentation cross tissue generalization center scanner challenge microscopy cell benchmark cross laboratory stain` | MedIA、Nature Methods、PMC、期刊公开稿。核 CoNIC 早期协议到正式结果、CellSAM 原稿至 [N3,N4] 后续对照，另核 [N2]。2021–2026 | 仅核单位、匹配、跨中心、提示训练、聚合。排除为血片证据 |
| general 通用 | `frozen feature evaluation vs domain generalization pretraining overlap test sets benchmark source only domain shift model selection`、`prompted vs automatic segmentation ground truth box click benchmark oracle SAM 2024` | ICLR、TMLR、ICCV、IJCV、arXiv 与 GitHub。2021–2026，从 [G1] 到新基准 [G4]，查 [G2] 去重附录、[G3] 原文与补充，再核下游使用 | 自然图像及工具原型仅解释术语。没有核得所有互联网预训练集的成员清单 |
| 最近 12 个月独立补检 | `peripheral blood smear classification cross dataset domain generalization leukocytes 2026 after:2025-12-11`、`"blood cell detection" "cross-dataset" YOLO BCCD`、`"blood cell segmentation" leukocyte SAM cell segmentation blood smears generalization`、`after:2025-12-11 microscopy cell segmentation benchmark cross domain prompted automatic cell segmentation stain unseen scanner 2026`、`after:2025-12-11 frozen feature evaluation domain generalization pretraining data overlap benchmarks oracle domain shift model selection 2026` | 365 天窗口与日期过滤并用。[C1,C2,C6,D1,D3,F2,F8,S3,S4,S11,S13,N2,N4,G4] 为本窗内实例。区分期刊、会议、工作坊及尚未同行评审的 [D1] | 收录延时、日期不清、只见摘要者不用于新成绩推断。没有把后续卷期当作未来成果提前纳入 [F10] |

### 读表约定

- **样本和术语。** 单细胞分类从已裁图或给定位置开始，区分正常五类、异常亚型和患者诊断。视野中预测位置才算检测。图像或病人的总量、分类比例另列。分割区分核、胞质、整细胞和实例。没有逐实例真值不反推实例 AP 或 PQ。
- **固定跨库直测。** 可用 A 的标签、选择、早停、阈值、参考库及事先固定的单图处理。对独立 B 逐图直接推理。多源时只排除当次目标。同库留出中心、同片重拍、人工合成退化、同库随机划分各自列示。先按论文报告判定下游，再标记上游接触。未披露的调参环节保留未知，发现目标参与则降级，不能凭 “external” 认证。取给定真值裁图只能代表条件分类，真值点框辅助的掩膜不能代表自动流程。
- **使用 B 的层级。** 无标签分布统计、伪标签再训练、测试时更新、目标库归一化模板属于适应。B 标签建近邻库、学线性头、少样本、全量重训按监督量区分。看 B 测试成绩选变体为事后选择。仅作报告的逐列最优不能充当预先锁定的单模型。标签映射若参与开发，也不是无条件的未见类别识别。
- **FM 的操作定义。** 需能指明**实际使用的可迁移权重**，有广覆盖自然或领域语料预训练及复用于多任务或多数据集的依据 [G2,G3,C4]。从头、单任务 ImageNet/COCO 常规监督、通用视觉/图文 FM、领域 FM、权重谱系不明五类分开。允许大规模有监督提示预训练。仅凭 ViT、参数量、模型名字或检测器名 DINO 不能归类。只有最终主流程实际依赖才计主方案。制标、教师、构造划分、对照模型和纯文本生成单列。RETFound 采用眼底 CFP 检查点，[官方说明](https://github.com/RViMLab/RETFound_MAE/blob/main/README.md) 报整体约 160 万张视网膜预训练图，不能当作全是 CFP。未核到具体版本参数量的保留未知。
- **分数。** 准确率按细胞正确比例，平衡准确率通常按类平均召回，宏 F1 按类等权，加权 F1 依支持数加权。原文未说明就只写 F1。AP50 为 IoU 0.50 下的平均精度，.50–.95 指多阈值，点匹配 F1 取决于容差与一一配对。Dice、IoU 的类、图或全像素汇总会改变含义，PQ 另计错检。原分数保留原尺度。〔算〕高分为优时，外测差为 B(FM)−B(对照)，落差为同模型、同类、同指标的 A−B，比例乘 100 转百分点。不从平均 Dice 反推平均 IoU。
- **证据标记。** “述”指作者文字，“表”或带表图号的数值为原报，“算”或明确写差、重数和换算为本报告计算，“判”及协议分层为本报告根据方法所作判断。“未知”“未核”均不作否定。全文阅读深度指实际查阅公开全文中涉及本结论的方法、结果或局限，不表示逐句通读或运行过代码。只核摘要的标为 abstract-only。仅见仓库说明不据此标为已审源代码。
- **采用率。** 计数仅限具名样本，未知留在全部工作分母，确认数为下限。第三比只用确认直测的工作作分母，为零写不适用。不同清单重合不相加。后文的“外测最高”不参与抽样。

### 证据导航

| 代码 | 内容 | 判读要点 |
|---|---|---|
| F1–F13 | 外周血分类清单、比赛、骨髓与例外 | 同一竞赛的参赛论文和获奖队不合并 |
| C1–C12 | 单细胞直测、预训练与同源核查 | 先读 C1、C6、C2，再看 C7–C9 的反例与适应 |
| D1–D10 | 视野定位、框、计数 | 细胞中心和框分开。D1 的骨髓原型分类另列 |
| S1–S15 | 核、胞质、整细胞、提示条件及实例 | S2、S3 与 S4 都提到 Raabin，掩膜与筛选口径不同 |
| N1–N4，G1–G4 | 邻近领域与通用评测规则 | 不计血细胞采用率或成绩 |

论文、数据页及仓库的访问日均为上述检索截止日。原文链接按最近可核的表号或章节标注，文末每一篇的记录只出现一次。

## 外周血分类的采用证据与集内成绩

### 有清单的样本

先以任务词搜挑战赛与综述。可逐项审阅的两个小样本来自同一比赛，按资料来源分别封闭取样。把每队交给组织者的方案计一次，论文按工作去重。只按文中已报告的实验编码，未知不当成否。这里的“跨集”指独立目标集直测，不含同一库的合成退化和从其他库补充训练。表中分子、比例均为本报告按清单重新计数。

| 领域、时间与单位 | FM 参与主方案 | 固定模型跨库直测 | 直测中以 FM 为主方案组成部分 | 依据与限制 |
|---|---|---|---|---|
| 外周血白细胞 13 类，ISBI 2026，组织者逐项介绍的全部 5 支交代码队伍 | 4/5，80%，未决 0 | 0/5，0%，未决 0 | 不适用，分母 0 | [F2 §5.1、表3](https://arxiv.org/pdf/2604.10797#page=3)。所报比赛评测只有同院一库。前列队伍有选择偏差。 |
| 同赛，2026 年 10 月版数据卡列出并有代码的参赛论文全 4 篇 | 3/4，75%，未决 0 | 0/4，0%，未决 0 | 不适用，分母 0 | [F2b Participant code](https://huggingface.co/datasets/Xin-Tian/wbcbench2026#participant-code) 的 Nguyen [F3]、Le [F4]、Gitau [F11]、Srivastava [F12]，依次为是、否、是、是。代码自愿登记，前两者也在上行。 |

[F2](https://arxiv.org/pdf/2604.10797#page=3) 报 241 队注册、101 队有有效提交。**只按 §5.1**，全体 FM 采用的可证下界为 4/101（3.96%），1 队确认常规方案，其余 96 队该节未描述。101 队的**官方考题**均无独立外测，不能据此判定各队在比赛之外做过什么。不能相加两行分母，也没有同口径逐年变化证据。

[F1 历史综述，摘要、图6及表8–9](https://pmc.ncbi.nlm.nih.gov/articles/PMC11182552/) 原报 2006-01 至 2023-05 的 136 项研究有 74 项用过 CNN（54.4%）。这是包含对照模型的宽口径，表中混有检测，正文还涉及成像流式。**2026-07-07 编辑已发关注声明**，[F1a 正文四条问题](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0353227) 涉及所引研究遭撤稿、引文不能支撑论点及漏引。只保留为存疑的历史统计，不作现时采用率依据，也不从这 136 项反推 FM 或直测三比例。

### 同一榜单不等于同等训练条件

[F2 表1–4](https://arxiv.org/pdf/2604.10797#page=2) 的原赛制为泰国同院白细胞自动裁图，包含正常、异常、幼稚及原始细胞，13 类等权宏 F1，平衡准确率另计。原赛第二阶段 16,477 张测试图中 35% 为原始质量，其余用于模拟不同程度的成像扰动。原榜前十队对浆细胞平均 F1 仅 0.150（15 例），幼淋巴细胞 PLY 仅 2 例，各队 F1 范围 0–1。以下分数只有赛道与测试规则相同，训练预算、额外数据、是否利用无标签测试图不同，不能据榜单隔离 FM 效果。

| [F2 表3、§5.1](https://arxiv.org/pdf/2604.10797#page=3) 的原始队名和名次 | 实际方案及可见信息 | 宏 F1 | 平衡准确率 |
|---|---|---:|---:|
| 1 FDVTS WBC | DinoBloom-B、DINOv3 ConvNeXt-Base 与 ViT-B/16 集成，另做 PLY 二分类及样例比对。**在无标签测试图上生成伪标签并自训练** | 0.777 | 0.753 |
| 2 PathMedAI | 五折 Swin、MedSigLIP 表征核验、Pix2Pix 去噪、稀有类规则。各阈值的确定数据未全部核清 | 0.771 | 0.733 |
| 3 jht010312 | DinoBloom 加 LoRA，Cellpose 预处理，另用 APL/AML、BCCD、CellWiki 标签训练 | 0.740 | 0.742 |
| 6 AIO-MHIL | 常规 ImageNet 预训练 ResNet-50/152，先训练全网、再冻结重平衡分类头，Macenko 染色标准化和测试时增强。模板来源未知 | 0.708 | 0.693 |
| 10 smart lab | DINOv2/DinoBloom 加 LoRA，多折及近邻检索，另用 PBC、Raabin-WBC 训练，检索库构建细节未知 | 0.682 | 0.681 |
| 组织者基线 | ImageNet 预训练 ResNet-50 ／ Swin-Tiny，类别加权训练 | 0.635 ／ 0.643 | 0.624 ／ 0.629 |

[官网 Awards，2026-04-11](https://xudong-ma.github.io/WBCBench2026-Robust-White-Blood-Cell-Classification/) 列 AIO-MHIL 为三等奖，表3 列为第六名。这里用表3 的分数顺序。各方案预训练及自动裁图阶段对具体测试图的接触均未逐图排除。未见榜单多种子区间。

**重要版本修正。** [F2b 数据卡 v1.0，2026-10，Splits、Cases, not patients、Changes since the challenge、How the data were collected](https://huggingface.co/datasets/Xin-Tian/wbcbench2026) 更正 [F2 §3](https://arxiv.org/pdf/2604.10797#page=2) 所称患者隔离。493 个 `patient_hash` 各代表一张血片。能关联的 340 片来自 277 人，至少 24 人跨划分，约占第二阶段测试图的 14%，其余 153 片无法追溯。跨划分的是不同日采的片。两台 CellaVision DI-60 在同院用 100× 油镜自动裁图，Wright–Giemsa 染色，图像有 368×368 与 368×370 两种尺寸。赛后仅复核前十队全部预测错的 341 张，改 257 个标签、删 10 张，保留 74 张原标。发布版测试集 16,467 张原图和相应 16,467 张退化图是配对数据，不能按 32,934 个独立细胞计，也不与赛时表3 直接排位。[Zenodo](https://doi.org/10.5281/zenodo.23544488) 是同一批数据的另一入口，需申请。

### 原文中的收益和相反证据

下表均为集内结果。各行指标与版本独立，未给外院测试。加减为本报告按原报数换算，单位为百分点。折数与种子数分开，代码仅静态核对。

| 来源与样本 | 同条件数据 | 解释、作者动机与限制 |
|---|---|---|
| [F3 §3、表1–2](https://arxiv.org/pdf/2603.16249#page=3)，WBCBench 原赛私榜 | 五折 Swin 加逐图增强宏 F1 0.66585，加 MedSigLIP 核验为 0.71528（+4.943），再加形态约束为 0.77139（再 +5.611）。单折私榜 0.63857。单支内部五折宏 F1 0.7355±0.0237，未含图文分支 | 为区分稀有类，预提取图像表征后用标签训练对比头，未用开放词表。增量含头与规则。论文称 Swin-T，[实际配置 train_swin.py](https://github.com/trongduc-nguyen/WBCBench2026/blob/main/train_swin.py) 为 Swin-Small ImageNet-22K→1K、种子 1、按标签分层五折，未见患者分组。[generate_embedding.py](https://github.com/trongduc-nguyen/WBCBench2026/blob/main/generate_embedding.py) 指向 medsiglip-448，[submit.py](https://github.com/trongduc-nguyen/WBCBench2026/blob/main/submit.py) 调用额外参数文件。该图文模型的[官方卡片](https://huggingface.co/google/medsiglip-448) 记载自然和医学图文对，视觉与文本编码器各约 400M。 |
| [F4 §2.3、§3.1、表1](https://arxiv.org/html/2603.01976v1)，自留 20%，余下做五折，224×224 | 在作者划分内，解耦训练使 Swin 平衡准确率 69.0→80.9%，宏 F1 却 71.2→66.0%。三模型集成宏 F1 74.2±1.0%，平衡准确率 77.1±0.7% | 目的是重平衡少数类。上述 74.2% 的三模型含 Swin，[竞赛仓库](https://github.com/luulecmg/WBCBench2026) 推理说明和 [F2] 为双 ResNet，不能替换榜单的 0.708。 |
| [F11 图4、讨论](https://arxiv.org/html/2603.20383v1)，DinoBloom-Base 86M，384×384 | 同一库官方验证→隐藏测试，9 模型融合宏 F1 0.7400→0.67285，按分类头分工的组合 0.7217→0.67658。排名反转，落差各 6.715、4.512 点 | 验证强弱不能决定测试次序。两者都用 FM。[代码](https://github.com/Antony-gitau/msfit/blob/main/reproduce_best_submission.sh) 默认种子 42，混合全量微调与从微调检查点冻结后再训头，未证实多种子结果。 |
| [F12 §2、表1](https://arxiv.org/html/2603.20856v1)，WBCBench 训练和验证合并，三折折外预测 | 仅用比赛数据、逐图增强时，ConvNeXt 对 DinoBloom-S 的宏 F1 为 0.7557 对 0.7323，平衡准确率 0.7688 对 0.8166。三种模型集成在正式测试集宏 F1 0.6674，另加 Acevedo、Blood_dataset、CellWiki 训练为 0.6772 | 作者为补足长尾加数据。单模型无对应私榜分数。原文将染色写成 H&E，与 [F2b] 冲突。其外加数分项合计 10,312+2,895+18=13,225，与文称 13,045 不符。 |
| [F9 表4–5、局限](https://link.springer.com/article/10.1007/s44163-026-01211-5#Tab4)，2026-04-21 期刊，单个 [Kaggle 八类库](https://www.kaggle.com/datasets/unclesamulus/blood-cells-image-dataset)，含血小板、幼红细胞及未成熟粒细胞 | 224×224 中心单细胞，清近重复后按图分层五折。准确率均值±折间 SD 与宏 F1 依次为 Swin+DINOv2 注意力融合 98.61±0.21%、98.46%，Swin 98.27±0.33%、97.96%，DINOv2 97.96±0.38%、97.24% | 作者用 DINOv2 全局特征补局部结构。融合对 Swin 准确率多 0.34 点，原报 Welch 95% CI [−0.08, 0.76]，Holm 校正 p=0.0944。不能判定等效，折间训练集重叠。未确认患者隔离、裁图算法、融合分支具体权重或代码，不能仅凭类别确认其为独立于 PBC 的库。 |

[F3]、[F4]、[F11]、[F12] 竞赛论文均见 ISBI 2026 会录，数值按公开作者稿。代码入口见记录。[F11](https://github.com/Antony-gitau/msfit) 提供部分权重入口，未核齐所有队最终检查点。不能将一类“血小板”识别等同于正常、巨大、聚集等亚型分类。以这些任务词和 platelet clumps、giant platelets 补搜后，跨库直测未获可比单血小板亚型原表，图像流式及整图分组未纳入该任务。

### 红细胞专门边界与数据同源

[F10 公开稿方法及表1、4、6、7](https://pmc.ncbi.nlm.nih.gov/articles/PMC13081915/) 是两院 8 名镰状细胞病患者、密度分离后常氧离体显微成像，**不与常规染色血片合并**。原始 1920×1080，63× 油镜，497 张视野按 397/100 分，未证实患者分离。五类为盘状、棘突状、伸长或镰形、颗粒状、网织红细胞。训练框裁图经下采样和人工质控留 3,079 张。2026-04-06 预印本，已有[期刊页面](https://doi.org/10.1016/j.bspc.2026.111353)，卷期标 2027-01。

- 表4 的定位比较用 5,603 个真值框，计时输入 640×640。框 IoU≥0.75，YOLO26n 召回率 0.9830、YOLO11n 0.9795、RF-DETR Nano 0.9199。RF-DETR 的实际预训练检查点未核清。
- 表6 的 100 张测试视野按 IoU 0.5 匹配 6,664 个真值框。YOLO26n 有 6,303 真阳性、81 假阳性、361 漏检，检测 F1 0.9661。表7 仅对 6,303 个匹配框用原分类头或五折 DenseNet121 自动裁图集成，准确率 89.07% 对 97.06%，宏 F1 0.7696 对 0.9371，加权 F1 0.8903 对 0.9708。后者没有惩罚漏检。表4 与表6 的框总数不同，不能当同一组真值上的阈值曲线。匹配冲突处理、真实种子、代码权重未核清。
- [F-D1，Zenodo 数据说明 v1，2025-02-27，Description](https://zenodo.org/records/14936017) 明载从 Chula-RBC-12 裁取单红细胞并合并 ThalassemiaPBS 和阿尔及利亚样本。整合集与两个组成库不能仅按名称视为独立。

## 外周血单细胞分类的原始证据

### 先锁定训练版本和标签，再看同表名次

**[C1] 单源 WBCBench 2026 发布版。** [原文 §§2.1–2.6、表1–7、图2](https://www.mdpi.com/2076-3417/16/23/11876) ｜ [官方数据卡](https://huggingface.co/datasets/Xin-Tian/wbcbench2026/blob/main/README.md) ｜ [代码发布说明 v1.1](https://github.com/sara-altun/WBC-Transfer-Evaluation/releases/tag/v1.1)。2026-11-30 期刊论文，因明确锁模、给出匹配源分和两个目标而纳入。取二次核查后正确加载全局池化参数的外测结果。作者指出首次外测漏载 fc_norm，未重训。本研究不等于原竞赛榜。

已提供的单细胞裁图，未考察现场找细胞。源训练、验证、测试为 49,794 / 10,700 / 32,934 文件，均含同一底图的原图和合成退化图，独立底图数量减半。224²，固定 ImageNet 均值方差。3 个种子 42、1、7，各自按源验证宏 F1 选检查点，最多 12 轮、耐心值 3。三者全量微调，学习率和批量有别。无目标训练、模板、阈值、批量估计或选模。涂片隔离，病人未完全隔离，详 [F2]。源与两外库 SHA-256 及 dHash 距离 ≤12 未见命中，不能排除重拍或所有上游重叠。

| 集内原报，表4，13 类 | 宏 F1 | 平衡准确率 | 准确率 | 加权 F1 |
|---|---:|---:|---:|---|
| ResNet-50，ImageNet-1K V2 | **0.6466** | **0.6353** | 0.9486 | 未报 |
| ConvNeXt-Tiny，ImageNet-1K V1 | 0.6367 | 0.6254 | **0.9494** | 未报 |
| RETFound，视网膜 CFP 的 MAE 权重 | 0.6107 | 0.5977 | 0.9407 | 未报 |

原表第一与第二的宏 F1 差 +0.0099，图像重抽 95% CI [0.0018, 0.0185]。按 148 片重抽的敏感性分析为 +0.0101 [−0.0033, 0.0234]，1,500 次中 1,273 次含齐全部类别。不能据此宣布稳定胜出或等效。

**下表只比五类**。源的 29,610 个文件是事后按相同五类重算的留出子集。预定外测取嗜碱、嗜酸、淋巴、单核、分叶中性粒（对应目标中性粒）五个分量 argmax，其余八个不参与决策。事后另加杆状概率，未把真杆状加入源子集。PBC 正常细胞五类候选 10,299 张，剔除 1 张损坏的中性粒后余 10,298 张。Raabin 的 Train+TestA 合计 14,514 张，文件夹叫 Train 也全作测试。

| 固定直测，宏 F1，表7 → 图2、表5 | 模型 | A 五类 | B 五类 | A−B，百分点〔算〕 |
|---|---|---:|---:|---:|
| WBCBench → PBC | ConvNeXt-Tiny | 0.97526 | **0.9650** | 1.03 |
| WBCBench → PBC | ResNet-50 | 0.97509 | 0.9255 | 4.96 |
| WBCBench → PBC | RETFound | 0.96825 | 0.8734 | 9.49 |
| WBCBench → Raabin | ConvNeXt-Tiny | 0.97526 | **0.7076** | 26.77 |
| WBCBench → Raabin | ResNet-50 | 0.97509 | 0.6209 | 35.42 |
| WBCBench → Raabin | RETFound | 0.96825 | 0.4408 | 52.75 |

〔算〕以原报舍入均值相减，100×(0.96825−0.4408)=52.745，保留两位按十进制四舍五入。两外库最差均为 Raabin。RETFound−ConvNeXt 在 PBC 是 **−9.16** 点，表5 区间反号为 [−9.70, −8.62]。在 Raabin 为 **−26.68** 点，表5 用未舍入值报反向差 26.67，反号区间 [−27.84, −25.54]。区间为固定已训模型的分层配对图像 bootstrap，未按病人重抽。表6 的 Raabin 嗜酸、单核召回分别仅 0.0428、0.0482，ConvNeXt 也只有 0.4146、0.5979。可否定这套视网膜迁移方案在这两个目标上的优势，无法分离骨干和权重的因果作用。

**[C6] 同一冻结探针协议下换目标，名次反转。** [MICCAI 2026 HemaRAI 工作坊正式公开稿 §§3–5、表1](https://papers.miccai.org/miccai-2026-sat/paper/HemaRAI_001.pdf#page=5) ｜ [补充 A.5、A.8–16](https://papers.miccai.org/miccai-2026-sat/supp/HemaRAI_001_supp.pdf)。作者所称 zero-shot transfer 符合下游固定迁移。A 是经 BloodMNIST@224 的 Acevedo 10,298 张，按图分层 70/30，5 个源划分种子，源拟合标准化和 L2 逻辑回归，224²，另测源 1-NN。五种共有 WBC，具体细亚型映射、Raabin 版本及三个目标人数未充分披露。源是正常裁图，目标含病理队列中的共有类型，不能读成异常全谱。主表数值与附录平衡采样和先验变动实验分开，目标自然流行率不作假定。无证据显示基线用目标拟合头或统计，正则系数选择细节未知。

| 表1，A 均为 Acevedo | 源留出 A | → Matek | → MLL23 | → Raabin |
|---|---:|---:|---:|---:|
| RedDino (hema) | 0.994 | 0.544 / 45.0 | 0.704 / 29.0 | 0.450 / 54.4 |
| DinoBloom-S (hema) | 0.995 | 0.613 / 38.2 | 0.671 / 32.4 | 0.341 / 65.4 |
| DINOv2-B | 0.991 | 0.595 / 39.6 | 0.650 / 34.1 | 0.444 / 54.7 |
| DINOv2-S | 0.988 | 0.505 / 48.3 | 0.634 / 35.4 | 0.248 / 74.0 |
| Lunit-DINO (path) | 0.995 | 0.409 / 58.6 | 0.609 / 38.6 | 0.288 / 70.7 |
| DINOv2-L | 0.991 | 0.555 / 43.6 | 0.588 / 40.3 | 0.315 / 67.6 |
| ViT-B (IN) | 0.993 | 0.616 / 37.7 | 0.571 / 42.2 | 0.439 / 55.4 |
| CLIP-L/14 | 0.986 | 0.557 / 42.9 | 0.568 / 41.8 | 0.290 / 69.6 |
| DinoBloom-B (hema) | 0.997 | 0.635 / 36.2 | 0.553 / 44.4 | 0.448 / 54.9 |
| DinoBloom-L (hema)† | 0.997 | 0.648 / 34.9 | 0.552 / 44.5 | 0.385 / 61.2 |
| BiomedCLIP | 0.980 | 0.410 / 57.0 | 0.526 / 45.4 | 0.280 / 70.0 |
| EVA-02 (IN) | 0.991 | 0.486 / 50.5 | 0.486 / 50.5 | 0.378 / 61.3 |
| ResNet-50 (IN) | 0.980 | 0.357 / 62.3 | 0.416 / 56.4 | 0.304 / 67.6 |
| Phikon (path) | 0.995 | 0.448 / 54.7 | 0.410 / 58.5 | 0.265 / 73.0 |
| CLIP-B/16 | 0.981 | 0.387 / 59.4 | 0.386 / 59.5 | 0.337 / 64.4 |
| Sup. ResNet-18 (scratch) | 0.908 | 0.584 / 32.4 | 0.255 / 65.3 | 0.096 / 81.2 |

每个目标格为**原报宏 F1 / 自算 A−B 百分点**。末行从头训练且不冻结，未参加前 15 个排名。IN 在原表指 ImageNet 监督预训练。EVA-02 在该表标 IN，未锁定底层权重谱系，未用作纯监督对照。

| 单源方向，表1 | 该目标数值最高 | 对齐对照 ViT-B (IN) | 最高者外测差〔算，点〕 | DinoBloom-B 减同尺寸 DINOv2-B〔算，点〕 |
|---|---|---:|---:|---:|
| Acevedo → Matek | DinoBloom-L 0.648 | 0.616 | +3.2 | +4.0 |
| Acevedo → MLL23 | RedDino 0.704 | 0.571 | +13.3 | −9.7 |
| Acevedo → Raabin | RedDino 0.450 | 0.439 | +1.1 | +0.4 |

〔表与算〕若预先固定源第一 DinoBloom-L（† 表示按作者未舍入分数排名，展示值与 B 并列），三个差依次为 +3.2、−1.9、−5.4 点，最差域 Raabin 0.385。RedDino 的最差域也是 Raabin 0.450，ViT-B 为 0.439。不能把逐列挑出的冠军当成同一个部署模型。DinoBloom-B 在 Raabin 虽高 0.4 点，源落差 54.9 点比 DINOv2-B 的 54.7 点更大。ResNet-18 在 Matek 的落差 32.4 点小于 DinoBloom-L 的 34.9 点，但外测低 6.4 点。CLIP-L 在 Matek 和 MLL23 超过 CLIP-B，在 Raabin 则低 4.7 点，BiomedCLIP 在三域均低于 CLIP-L，都是图像特征加源监督头，未测纯文本零样本。

MLL23 的 3,816 个测试图重抽 4,000 次，附录 A.9 的 RedDino−DinoBloom-L 是 +15.1 点 [13.4, 16.8]，按表面值为 +15.2 点。图像相关性未消除。附 A.14 在另一同子集换到 518²，S 0.698 > RedDino 0.646 > L 0.628，故“第十”仅限 224²。**MLL23 的排名一致性弱不代表它是最低绝对分的域**。上表三目标均与 DinoBloom 的领域语料存在库级接触，见 [C4,C5,C11]。RedDino 也含 WBC 资料，无法逐图清除混杂。

| 附 A.15 双向核查，原报 15 个编码器线性探针的秩相关 ρ | ρ | 源第一被换掉 |
|---|---:|---|
| Acevedo → Matek | 0.62 | 否 |
| Matek → Acevedo | 0.68 | 否 |
| Acevedo → MLL23 | 0.27 | 是 |
| MLL23 → Acevedo | 0.20 | 是 |
| Acevedo → Raabin | 0.43 | 是 |
| Raabin → Acevedo | 0.53 | 是 |
| Matek → MLL23 | 0.24 | 是 |
| MLL23 → Matek | 0.46 | 是 |
| Matek → Raabin | 0.52 | 是 |
| Raabin → Matek | 0.67 | 否 |
| MLL23 → Raabin | 0.43 | 否 |
| Raabin → MLL23 | 0.31 | 是 |

附表提供秩相关，不能反推反向宏 F1。12 向中 8 向换冠军。另案 Fig.3 的 CBR 采用 B 批量伪标签和类别平衡统计，属无标签适应。18 种目标×先验情形平均增益 +0.059 [0.046, 0.073]，但细分 270 个编码器×情形有 29 个下降。普通目标标准化在偏中性粒的两种先验下降约 0.07 和 0.08。不能把无权重更新算成逐图独立推理。

### 异常细胞、不同中心和重拍

**[C2] 2026-12-09，Diagnostics。** [§§3.2–3.8、4.1–4.3、4.9，表1–3，图1–3](https://www.mdpi.com/2075-4418/16/24/4187)。这篇有单细胞裁图分类、原始细胞所占比例及检出分析。这里“原始细胞”指 blast。表中 blast detection 是给定单细胞后的识别，包含病人级分析，不能代替框检测。单细胞 224²，Park 每个对象从十个焦面自动选最清晰的一张。固定规则、不作染色归一化，每源每类至多 1,000 张，微调固定 10 轮用最后一轮，冻结用标准化特征、平衡加权逻辑回归 C=0.1。按站点使用 B 统计的分支另判适应。

| 单库或单源直测，表2、图1 | DinoBloom-B 微调 | 冻结 DinoBloom-B | 冻结 DINOv2-B | 从头 DenseNet-121 |
|---|---:|---:|---:|---:|
| KU → Bodzas | **0.83** | 0.78 | 0.36 | 0.14 |
| KU → DeepAPL | 0.44 | **0.47** | 0.30 | 0.26 |

各目标同 KU 的共有类宏 F1 中位数，未逐目标复原全部类别清单，不能互相相减。图1b 含官方图片划分与病人五折重复的多个模型，每系列 16 个点、DenseNet 11 个点，不能当同数独立随机种子。源端 13 类不可配对。〔算〕相同 ViT-B/14 线性头流程中，血液预训练相对通用 DINOv2 在两目标高 42、17 点，两个都是 FM。微调相对冻结为 +5、−3 点。相对从头 DenseNet 的微调整套差为 +69、+18 点。差异包含预算、架构和预训练，未给这四个中位数差的区间。

集内同一来源的划分反例。KU 13 类微调，按图宏 F1 0.859 [0.771,0.876]，按患者五折首轮 0.749 [0.710,0.770]，准确率仅 0.966 对 0.962。前者测试中可识别的 261 位患者也给训练提供图片。后者仍有 3,204 张无患者标识的图只入训练，不能保证完全隔离。两个协议测试图不同。

八库为 KU-Optofil、MLL23、Bodzas、DeepAPL、Park、Acevedo、Raabin、Matek。下表“余七库”指逐行去掉该目标，不是共用一个检查点。先统一最多 16 类，三种 blast 归并，非典型淋巴保留单独通道，核心八类为嗜碱、嗜酸、淋巴、单核、杆状及分叶中性粒、有核红细胞、原始细胞。非核心输出与只设八类的分类器不能等同。表3 和 §4.2 给基准点估计，图3 同时给三种子稳健性分析，不能将表3 每格统一当成三种子均值。

| 多源固定直测，DinoBloom-B 微调 | 核心八类宏 F1 | blast 召回 | 目标分组和领域预训练 |
|---|---:|---:|---|
| 余七库 → Bodzas | 0.927 | 0.922 | 无患者分组，作者列为领域预训练集外 |
| 余七库 → Park | 0.794 | 0.846 | 214 片，领域预训练集外，三种子召回均值另为 0.69 |
| 余七库 → MLL23 | 0.783 | 0.686 | 无患者分组，领域库级接触 [C11] |
| 余七库 → KU | 0.687 | 0.123 | 275 患者及无 ID 池，领域预训练集外 |
| 余七库 → DeepAPL | 0.684 | 0.948 | 106 人，领域预训练集外 |
| 仅 Matek → KU | 0.818 | 0.942 | 同口径单源对照 |
| 仅 Matek → Bodzas | 0.942 | 未核 | 同口径单源对照 |

〔表〕最差宏 F1 在 DeepAPL，最差原始细胞召回在 KU。多源微调 35 对比较中有 6 对更差，KU 合并训练的召回在 6 个种子间为 0.015–0.129。冻结特征的汇合收益不能照搬到微调。删除特定训练来源或类别有预定分析和看过外测后的探索分析，后者不重列为首次盲测的冠军。

**八库 → LeukemiaAttri，另一独立测试及同对象换设备。** 原文 §§3.2、3.11 及 4.9、补表 S13 的正文复述。47 位白血病患者，同一实验室四套 100× 采集，原始标注来自一套，映射到另三套。真值框长边 1.7 倍方形裁图，主采集 7,622 个白细胞中 4,282 个 blast。八库冻结 DinoBloom-B 加源逻辑回归，核心六类宏 F1 0.297，blast 召回 0.280 [0.218,0.351]，PPV 0.89。删除反应性淋巴类在主采集召回 +0.053 [0.019,0.094]，低成本镜头第一相机却 −0.162 [−0.198,−0.134]，另两套无显著改变。病人重抽。四套不能计四个独立中心。使用目标真值框只支持条件分类。LeukemiaData 则依靠看过该档案图像后定的规则自动裁图，不纳入独立全流程。

### 关键早期直测与带目标信息的对照

**[C7] Raabin → LISC。** [ICASSP 原工作和扩展版表1、2、4](https://arxiv.org/pdf/2303.01777#page=5) ｜ [源码 main.py](https://github.com/apple2373/wbc-benchmark/blob/main/main.py) ｜ [十次结果](https://github.com/apple2373/wbc-benchmark#accuracy-)。Raabin Train 10,175，Test-A 4,339，LISC 的二次整理裁图 257，普通五类。训练用 ImageNet 权重，100 轮，评测 Resize 256、中心裁 224、固定 ImageNet 统计。源码在完成训练保存后才 evaluate，首轮基线可算直接推理。根据 LISC 失败继续诊断 BN 和调结构，后续各臂是固定训练后的探索评测，不是新盲测。源内和外部均为准确率百分数，± 为 10 种子均值的 95% CI 半宽。

| 表4 版本，Raabin → LISC | Test-A | LISC | 落差〔算，点〕 |
|---|---:|---:|---:|
| ResNet-50 | 98.53±0.18 | 23.11±3.04 | 75.42 |
| VGG16 | 98.75±0.06 | **74.44±2.72** | 24.31 |
| ResNet-50，组归一化 | 98.24±0.14 | 73.07±2.07 | 25.17 |
| ResNet-50，冻结 BN | **98.94±0.06** | 51.48±7.14 | 47.46 |
| ResNet-50，冻结 BN，仅调末16层 | 98.67±0.12 | 74.24±2.46 | 24.43 |
| ViT-B/16 | 98.33±0.14 | 69.77±3.09 | 28.56 |
| ConvNeXt-Tiny | 98.83±0.09 | 67.35±2.51 | 31.48 |

表4 和仓库值优先。表3 的组归一化模型按 LISC 测试准确率接近均值选出，仅作事后误差分析。末16层配置正文为 74.28±2.48。加 BN 的 VGG 在表2、表4 分别 33.74±8.04 和 32.33±6.17，两个版本都不支持“同集接近就可互换”。LISC → Raabin 同版反向未核。仓库另有 BCCD 测试，未核明对应框图到五类的统一规则，不纳此榜。

**[C5] 同库换设备专项。** [Raabin 原始论文表7–9、图6](https://www.nature.com/articles/s41598-021-04426-x.pdf)。一种浅层特征方法在 Test-A 准确率 94.65%，低于 ResNeXt50 99.17%、VGG16 98.09%。换 Test-B 变为 90%、9%、66%。Test-B 仅 148 个淋巴和 1,971 个中性粒获双标。〔算〕若只预测中性粒准确率即 93.02%，不能把 90% 视为良好五分类泛化。没有证据表明 Test-B 全是同一细胞重拍。[C1] 另作条件二分类，ResNet-50 宏 F1 0.8913±0.0620，ConvNeXt 0.8794±0.0571，RETFound 0.7193±0.0902，三种子样本 SD。不能与其五分类作差。

**[C8] 四库之间的固定推理候选。** [J. Imaging §§3–4，表1–4](https://pmc.ncbi.nlm.nih.gov/articles/PMC12470409/pdf/#page=11)。各库按图分层 60/20/20，预训练为常规 ImageNet，五分类，AML 合并杆状与分叶、典型与非典型淋巴。Raabin 仅用 1,145 张，PBC 文中五类计数与 [C1] 有一张差异。基线单次推理，TTA+ 是原图加 14 个固定变换、三层源近邻库及训练距离第95百分位筛选、加权融合。方法本身不需 B 批统计。早停用验证集、曾比较 k=3/5/7，未能排除开发参考 B，故单列。下表只摘每方向每方案**加权 F1**最高的模型，格内分别为准确率 / 加权 F1（%），不是两指标分别最大。无配对源分与种子区间。

| 单源 → 目标测试子集 | 基线 | TTA+ |
|---|---|---|
| 表1 AML → Raabin | ViT 65.5 / 61.6 | ViT 67.2 / 64.9 |
| 表1 PBC → Raabin | ViT 68.1 / 63.9 | ViT 71.2 / 67.6 |
| 表1 LDWBC → Raabin | Swin 71.2 / 69.6 | Swin 71.6 / 69.9 |
| 表2 Raabin → AML | Res.152 76.8 / 77.1 | Den.121 79.9 / 78.0 |
| 表2 PBC → AML | VGG-19 83.5 / 83.6 | VGG-19 86.1 / 86.1 |
| 表2 LDWBC → AML | VGG-19 78.9 / 77.4 | VGG-19 80.4 / 78.9 |
| 表3 Raabin → PBC | ViT 59.9 / 54.5 | VGG-19 62.4 / 58.0 |
| 表3 AML → PBC | ViT 79.3 / 78.9 | ViT 85.5 / 85.4 |
| 表3 LDWBC → PBC | Den.121 82.2 / 81.2 | Den.121 89.7 / 89.4 |
| 表4 Raabin → LDWBC | VGG-19 58.2 / 59.7 | VGG-19 55.1 / 56.7 |
| 表4 AML → LDWBC | ViT 62.7 / 61.9 | ViT 68.0 / 67.4 |
| 表4 PBC → LDWBC | Res.152 79.1 / 78.2 | Res.152 78.7 / 77.7 |

反例同表1，PBC → Raabin 的 DenseNet-121 从 60.5 降至 58.6 加权 F1，LDWBC → Raabin 的 VGG19 从 45.6 降至 43.4。表4 的 Raabin → LDWBC，即使分别取两臂最高也从 59.7 降至 56.7。固定逐图增强不等于测试时训练。

**[C9] 真实的少样本适应。** [JPI 图1，表1、3、5，附表 C.1](https://pmc.ncbi.nlm.nih.gov/articles/PMC11648780/pdf/)。Barcelona + Munich 2019 源 EfficientNet-B0，六个输出为五类加有核红，目标只支持子集，图像级准确率。先小样本比较域外架构，来源未清，再用目标标注作 3 折 Optuna 选择和微调。未微调臂也不能自动认证为全流程未见。LISC 靠掩膜、Tianjin 靠真值框裁图。

| 源两库 → 目标 | 目标微调 / 其余张数 | 不微调 | 只调头 | 微调不转色 | 完整微调加转色 |
|---|---:|---:|---:|---:|---:|
| → Raabin（原表 Rabin） | 100 / 16,533 | 0.65 | 0.82 | 0.92 | 0.92 |
| → LISC | 20 / 222 | 0.46 | 0.67 | **0.93** | 0.89 |
| → BCCD 分类派生版 | 100 / 8,511 | 0.25 | 0.41 | **0.84** | 0.81 |
| → Munich 2021 骨髓 | 100 / 103,366 | 0.75 | 0.77 | **0.83** | 0.82 |

原表5 的跨库汇总准确率为不微调 0.59、微调不转色 0.84、完整 0.89。单库没有一致转色收益。表1 的总图数与筛选后、增强后的表2–3 不可互换，尤其 BCCD。JSLH 行为 0 / 72，类别不齐，不据此认定其余七库也从未用 B。

### 补充｜同篇分类和分割不可互换

[S14 原文 §§3–5、表5–6、图14–16](https://jimut123.github.io/publications/RV_PBS/rv_pbs_paper.pdf#page=33) 以 Xception 比较裁图，八个共有类为嗜碱、嗜酸、淋巴、中幼粒、晚幼粒、单核、中性粒、早幼粒，RV 的杆状核和原始细胞不再作为独立类。C-PBC 是 PBC 取样设 HSV 阈值、分水岭等裁出，CRV-PBS 来自 RV-PBS，同文描述用本库 Mask R-CNN 提取细胞。各约 80/20 分，分类器选择参考过两库 [表3–4、§5](https://jimut123.github.io/publications/RV_PBS/rv_pbs_paper.pdf#page=35)，目标参与上游或模型比较，不能证明严格源选模。

| 表5–6 方向 | 同一 Xception 留出 F1 → 换库 F1 | 加目标信息后 B 的 F1 |
|---|---|---|
| C-PBC → CRV-PBS | 94.79% → 7.45% | 无监督域适应 77.11%，混合有标签训练 84.34% |
| CRV-PBS → C-PBC | 81.74% → 28.29% | 无监督域适应 93.37%，混合有标签训练 95.37% |

F1 宏或加权口径未核。表6 逆向两行测试库同名，依据 §4.3.2 取目标 C-PBC 的 93.37%。域适应另有增强，不能把差值全归给适应。RV-PBS 共 727 幅视野图，1,000×、4032×3024，Mask R-CNN 本库约 80/10/10，检测置信阈值 0.7，图示与训练损失不提供上述两方向的实例 AP。代码和数据入口见 [cellseg](https://github.com/Jimut123/cellseg)、[RV-PBS](https://github.com/Jimut123/RV-PBS)。

## 基础模型的使用位置和数据来源审计

### 血液领域权重和多任务模型

| 原始依据 | 实际权重和作者理由 | 同条件证据与限定 |
|---|---|---|
| [C4 DinoBloom，MICCAI 2024，图1、表1–3、§3](https://papers.miccai.org/miccai-2024/paper/3584_paper.pdf#page=4) ｜ [权重与清单](https://github.com/marrlab/DinoBloom) | 希望在多库上学习可复用表征。汇集 13 库超过 38 万图，Acevedo 整库留出，不能把汇集总数当作实训数。以 LVD-142M 的 DINOv2 初始化，去局部裁图损失，224²。S/B/L/G 为 22/86/304/1,136 M，冻结后用于 KNN、逻辑回归和病人级 MIL。 | Acevedo 表2，G 的 1-NN 加权 F1 / 平衡准确率 89.1/83.5，20-NN 91.4/86.4，线性头 **91.8/86.6**。同尺寸原 DINOv2-G 线性头 90.1/84.5，差 +1.7/+2.1 点。BMC 骨髓 21 类表3，S 线性头 85.7 加权 F1、85.9 准确率、71.4 平衡准确率。未报这些单细胞行的种子区间。 |
| [C10 RedDino，MICCAI 2025，§§2–3、图2、表1–2](https://papers.miccai.org/miccai-2025/paper/4083_paper.pdf#page=5) ｜ [代码](https://github.com/Snarci/RedDino) | 为缓解红细胞精细形态标签不足，18 库 56,712 底图，含白细胞资料。比较经微调 Cellpose 单细胞与 224² 图块路线，DINOv2 S/B/L 改增强与正则化，最终强调图块。 | Elsafty 九形态，按正文轮流取一来源训浅层头，其余三来源测。RedDino-L 线性加权 F1 88.5±5.5、准确率 88.4±5.5。B 平衡准确率 89.3±4.7 最高。DINOv2-L 加权 F1 86.0±5.6，ResNet50 77.6±8.1。图2 已用来源1→2比较开发选项，表1称五折、正文四来源，不当作独立跨库或五种子。 |
| [C3 Uni-Hema，CVPR 2026，§§4.1–4.3、表1–2](https://openaccess.thecvf.com/content/CVPR2026/papers/Rehman_Uni-Hema_Unified_Model_for_Digital_Hematopathology_CVPR_2026_paper.pdf#page=7) ｜ [仓库](https://github.com/intelligentMachines-ITU/Uni-Hema) | 46 个公开库约 70 万图，ResNet-50 + 预训练 DINO-DETR + T5-base，六阶段先分类和语言、再联训和分任务调头。BioMistral 7B 与 Gemini 1.5 借已有形态标签生成问答和填空。把统一表征的再利用列为领域多任务迁移，视觉初始化不足以断言通用 FM，文本模型单列。 | 表1 Raabin 五类 F1 98.8 对 DinoBloom-S 98.0，BMC 21 类 86.2 对 85.0。BCCD 框 mAP50 为 DINO 89.5、YOLO 88.1、统一模型 87.8。高倍白血病 H_100x_C2 则为 43.7、44.2、49.8。见分割章节 [C3] 表1 的分割行。逐库监督基线与跨任务联训的总预算不同。 |

**[C4] 为什么不能把 91.8 写成五类跨库直测。** 作者把 Acevedo 称外部测试集，表2 评的是有监督的近邻参考和线性分类器。未交代能复核的 A 端共有类别参考库、Acevedo 头的具体训练索引与完全源端的选模记录。按下游表征评测单列，目标监督的确切划分未知。论文写 11 类，[仓库表](https://github.com/marrlab/DinoBloom#datasets) 列 10 标签，[原发布](https://data.mendeley.com/datasets/snkd93bnjr/1) 为 8 组。三者不能相互填空。表2 的 AML Hehr 五折是病人分型。BMC 在预训练已用其 80% 部分。Acevedo 的目标库留出不延及这些结果。

**[C3] “unseen”需要按任务拆解。** [代码 uni_hema_Scc.py](https://github.com/intelligentMachines-ITU/Uni-Hema/blob/main/uni_hema_Scc.py) 默认读 Raabin Train/TestA 的两个 JSON，对 train_feats、train_labels 拟合逻辑回归，再计算宏和加权 F1。Acevedo 训练和测试路径是注释选项。故可以确认 Raabin 分类有目标监督，尚不能由脚本断定表2 每一行的实际运行配置或 F1 的平均方式。表2 的 Acevedo F1 98.1 低于 DinoBloom-S 98.2，C-NMC 为 72.8 对 69.6。作者把 Bio-Net、Malaria 的框 mAP50 54.7、78.5 及 BBBC041Seg 的 Dice 86.2 列作未见。§4.1 数据集合中也出现相关库名或引文，仓库同时列训练和测试资料，且 TXL 有派生关系 [D2]。没有逐阶段清单可以排除同库及其派生图，亦不能据此断言一定训练过 B。表2 检测、分割没有同协议对照，**暂不纳入固定直测冠军**。

**[C10] 红细胞也有反例。** 表2 在 Chula 12 类、DSE 八类分别用本库标签五折。DSE 的 RedDino-L 加权 F1 86.6±1.0、准确率 86.6±1.0 高于 DinoBloom-L 86.2±0.8、86.2±0.9，平衡准确率 60.1±4.8 低于 60.7±3.6。不是两独立库直接互测。§2.1 预训练索引包含 [20]，§2.2 又以 [20] 指 DSE，需查图像级名单。不能仅据“out-of-distribution”排除重合。未核得同等级的血小板形态跨库 FM 对照。

**[C12] 血小板边界。** [2026-11-18 期刊全文，表5 前实验设置、图示与局限](https://pmc.ncbi.nlm.nih.gov/articles/PMC13779185/)。轻量 CNN 从头训练，224²，正常、低生成、高破坏及聚集四类共 200 张血片图，按图分层。论文称测试 20% 又称 50 张，按总数应为 40，且无患者标识。按图的形态或病因相关类别、血小板团和一个血小板的分类分开，排除出单细胞榜。

### 数据版本与非论文说明

下列均在 2026-12-12 查阅。版本日期能核实则随行注明。患者 → 涂片 → 视野 → 裁图或单细胞可能一对多。同一细胞还可能多焦面、多相机、多增强，改变文件名或像素无法证明换人。下表把**有依据排除、已接触、疑似、未知**限定到相应阶段。

| 入口与原文位置 | 单位与可做的任务 | 独立性判读 |
|---|---|---|
| [A1 PBC 原始数据 v1，2020-06-08，Description](https://data.mendeley.com/datasets/snkd93bnjr/1) ｜ [A2 MedMNIST info.py，bloodmnist](https://github.com/MedMNIST/MedMNIST/blob/main/medmnist/info.py) | Barcelona CellaVision DM96，17,092 张正常外周血单细胞，五类成熟白细胞、幼稚粒细胞、有核红细胞和血小板。 | Acevedo、此处的 PBC 和 BloodMNIST 同源，后者改尺寸与划分。[C6] 明示来源。不同于 KU-Optofil PBC，也不能凭仪器名称认定是另一 CellaVision 小库。没有从发布版推断逐人独立。 |
| [C5 Raabin 表3、7和图6](https://www.nature.com/articles/s41598-021-04426-x.pdf#page=4) ｜ [A3 供数方](https://raabindata.com/) | 73 片，20,936 张大图，40,763 框含伪影。两台显微镜及三星 S5、LG G3。五类双标训练与 Test-A，Test-B 只双标两类。分割真值共 1,145 个细胞。表3 及图9 前明确 218 个嗜碱粒仅标整细胞，余 927 个有核及胞质标注。 | 图去重算法不保证去尽。慢粒白血病片等构成特殊。按目标子集追溯，不把 1,145、10,175、14,514、16,633 或 11,200 当成同一版。DinoBloom 纳入 Train，遇 Test-A 只能说有库级接触，不能推出同一文件。 |
| [A4 LISC 供数方，Dataset details](https://vl4ai.erc.monash.edu.au/datasets/lisc/) | 德黑兰 8 名健康者、100 片、400 样本，720×576，五类，250 图提供专家核和胞质真值。 | [C7] 257 张整理裁图、[C9] 筛后 242、[C4] 仓库列 2,263。不同单位或衍生关系未完全复原。DinoBloom 的训练清单涉及此库。 |
| [A5 ALL-IDB 官方 v1.0，Annotation、ALL-IDB2](https://scotti.di.unimi.it/all/) | IDB1 的 108 图、300–500 倍，.xyc 是疑似淋巴母细胞中心坐标。IDB2 是从 IDB1 截取正常或 blast 区域。 | 1 与 2 互测不能充当独立外部医院。原标注不能直接替代稠密轮廓或所有血细胞的检测真值。 |
| [A6 BCCD 官方整理版 README，Dataset structure](https://github.com/Shenggan/BCCD_Dataset) ｜ [D2] | VOC 364 JPEG 与 XML，白细胞、红细胞、血小板。与四类白细胞的分类衍生包不同，BCDD 拼写另查。 | TXL-PBC 重新汇集多个库，和其中一库互测须核对成员。DinoBloom、RedDino 预训练列 BCCD，不能把它当两者明确的未见源。 |
| [C11 MLL23，2025-11-11，背景、Methods、参考16](https://www.nature.com/articles/s41597-025-06223-x.pdf#page=2) ｜ [数据](https://doi.org/10.5281/zenodo.14277609) | 41,906 个原图，删重复图后 41,621，288²，18 类，排除发育异常细胞。相同细胞仍可不同焦面、裁幅。 | 供数方将 DinoBloom 列为在先使用者，数量与 [C4] 的 INT 一致。[C2] 称可能，[C6] 判对应。本报告按**库级接触有证据，逐图交集未知**，不因 MLL23 正式发表更晚就判未见。 |
| [F2b WBCBench 发布版，Cases、Differences](https://huggingface.co/datasets/Xin-Tian/wbcbench2026/blob/main/README.md) ｜ [C2 §3.2](https://www.mdpi.com/2075-4418/16/24/4187) | 血片与人层级不等，原图与退化图成对。另例 LeukemiaAttri 是同一患者同一视野多设备、转移标注。 | 前者是同库不同片和合成变化，后者的四域不能数作四个独立队列。 |

**公开性。** [C1] 数据可申请或按条款访问，代码发行页和预测资料有入口，未确认九个最终检查点齐全。[C2] 数据有源链接，训练配置、预测和程序需联系作者。[C3] 有代码，完整训练清单、检查点与逐行指令未核齐。[C4] 有训练仓库和四种权重，缺外部探针精确复刻信息。[C6] 公共数据和具名模型，未查得完整分割索引或全部代码。[C7] 有脚本和独立按种子记录的汇总，未核全部权重。[C8]、[C12] 最终权重未知。[C9] 有代码，[C10] 有模型仓库。**未把任何一项认证为所有原图、精确划分、全量权重及评测脚本均可无条件公开复跑**。这是公开证据复核，没有执行训练或重新测图。

## 视野检测与计数的原始证据

### [D9] 可复核的采用分母与竞赛计分

样本是 [Trustii 官方完整获奖名单](https://github.com/Trustii-team/Cytologia#results--winners) 中 2024 年 11 月至 2025 年 1 月 CytologIA **私榜前三支队伍**。单位为一支队的最终提交，多折、多权重只算一次。外周血预选局部图，23 类含正常、异常、白血病和淋巴瘤细胞，也含有核红细胞、涂抹细胞及巨大血小板。[D9 正式文表 2、方法](https://pmc.ncbi.nlm.nih.gov/articles/PMC13433935/) 报 20 个中心、训练/测试 46,479/22,689 图、常见 370×368、500 倍。[法国数据门户](https://www.data.gouv.fr/datasets/cytologia) 写 19 个中心，冠军仓库推理写 20,751 图，单位或版本差异未解。未证实按患者或中心隔离。故归入集内，不能用来推断未见实验室表现。

| 队伍与原始材料 | 定位、分型和实际 FM 角色 | 私榜成绩与反例 |
|---|---|---|
| [MPWARE，Training 及 Models weights](https://github.com/MPWARE-TEAM/Cytologia) | YOLOX-S，常规 COCO 权重，512/640 单类定位。自动框外扩 16 像素，分类集成含 DinoBloom-B（86M、224 像素、血液多库自监督）及 CNN、ViT 等。冠军报告训练集去除 154 张重复图，4 折，固定种子 42 | [赛时展示，第 280–289 页](https://health-data-hub.fr/sites/default/files/2025-06/Support%20Journ%C3%A9e%20de%20l%27open%20science%20en%20sant%C3%A9%20-%20Health%20Data%20Hub%20-%204%20juin%202025.pdf#page=280) 的私榜 0.9371。23 类单模型内部 CV 列中，DinoBloom 0.9133 低于 EfficientNetV2m 0.9182，后者输入 512。没有移除 FM 的等预算消融 |
| [Xueer Chen，训练与推理](https://github.com/xueerchen1990/cytologia_2nd_place) | YOLOv9c 四模型检测，单实例再由 12 个 YOLO11 分类器处理，裁图、旋转和概率平均。按公开方案未用 FM | [展示第 264–279 页](https://health-data-hub.fr/sites/default/files/2025-06/Support%20Journ%C3%A9e%20de%20l%27open%20science%20en%20sant%C3%A9%20-%20Health%20Data%20Hub%20-%204%20juin%202025.pdf#page=269) 有补框、改选模指标的说明。私榜约 0.9361 |
| [Simon Thomine / VitaDX，Models and Inference、Filtering of Boxes](https://github.com/SimonThomine/Cytologia-Data-Challenge#filtering-of-boxes) | YOLO10/11 一阶段分型，384 像素，七模型集成。作者为推理时延采用此方案，报告 MixUp 未改善。按公开方案未用 FM | [展示第 260–262 页](https://health-data-hub.fr/sites/default/files/2025-06/Support%20Journ%C3%A9e%20de%20l%27open%20science%20en%20sant%C3%A9%20-%20Health%20Data%20Hub%20-%204%20juin%202025.pdf#page=260) 私榜约 0.9359。测试 CSV 预告每图应交框数，队伍用低阈值再取前 k 框 |

| 同一届获奖队提交范围 | 主方案实际含 FM | 固定跨库直测 | 直测中用 FM |
|---|---:|---:|---:|
| 仅定位器 | 0/3（0%） | 0/3（0%） | 不适用 |
| 定位并分型整套 | 1/3（33.3%） | 0/3（0%） | 不适用 |

按各队完整公布的构成判读，两个可计比例的判不清项均为 0，未逐个下载权重取证。定位均采用 YOLO 系（3/3）。这是同一批队伍的两种统计范围，不相加，亦不把稿件、参与者、提交次数或赛后新增实验放进分母。未查齐其余参赛队、同范围历届或无模型筛选的检测论文总体，不能估算领域采用率或趋势。

**计分冲突。** [D9 论文 Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC13433935/) 写 balanced accuracy，三队[同期报告第 255、269、约 285 页](https://health-data-hub.fr/sites/default/files/2025-06/Support%20Journ%C3%A9e%20de%20l%27open%20science%20en%20sant%C3%A9%20-%20Health%20Data%20Hub%20-%204%20juin%202025.pdf#page=255) 均给出框与分类混合，第二名明确为 0.2 × 平均 GIoU + 0.8 × 宏 F1。未核到服务端计分程序，保留“私榜分”。冠军称约 85% 测试图只有一个目标，另有多目标图。已知目标数时，漏检和多检不能按自由检测理解。论文单写的 mAP@0.95 也不擅改为 mAP@[.50:.95]。

**赛后外测另列待核。** [D9 正式文，2026-05-15，Results 结尾、讨论及引文 8](https://pmc.ncbi.nlm.nih.gov/articles/PMC13433935/pdf/#page=3) 为冠军方案换到 [AML-Cytomorphology_LMU](https://www.cancerimagingarchive.net/collection/aml-cytomorphology_lmu/) 的 1,000 倍图，12 类含五类成熟白细胞、早幼粒/中幼粒/晚幼粒、原始单核/粒细胞、有核红细胞和涂抹细胞。原报平均 F1 0.632，考虑失衡后 0.96，未明示两个公式、23→12 类输出处理、框失败与阈值。不标为宏/加权 F1，不与 0.9371 相减。[DinoBloom 训练清单及方法](https://papers.miccai.org/miccai-2024/paper/3584_paper.pdf#page=4) 包含 AML Matek。若外测沿用冠军全套，分型器上游有库级接触，逐图交集和赛后权重版本未知。

### [D1] 可核实的固定直测主表，白细胞点定位

[HemAutomaton，2026-10-26，medRxiv v1，方法第 14–16 页](https://www.medrxiv.org/content/10.64898/2026.10.23.26366335v1.full.pdf#page=14) 把标注统一为白细胞中心点，比较小型神经元胞自动机 NCA（约 3,300 参数，中心高斯热图）、随机初始化 Faster R-CNN（ResNet-50-FPN，约 41.4M，框转中心）和手工颜色斑点法 Blob。作者为低成本扫描和降低位置标注负担采用 NCA。三法各在源训练部分按 F1 校准阈值，模型训练 20 轮，同一折检查点原样用于两个外域，NCA 明确用末轮。按患者或采集组分 5 折，非 5 个种子。各域独立作源，无目标适应记录。8 倍下采样至约 1 μm/像素，512² 图块、步长 384，验证保留空块，回到原 ROI 后按欧氏距离 8 像素内一一匹配，未配预测计 FP、未配标注计 FN。每 ROI 算 F1 再宏平均，结果覆盖有标注区域，不能等同于对全片每个细胞的穷尽验证。

- **M 混合域**为 B-ALL。10 名患者各一张外周血和骨髓涂片，20 张片、40 个预截取的区域，各 100 个手标白细胞点。3DHISTECH P1000。
- **H 骨髓域**为 Höfener。226 个区域，框标注排除伪影、红细胞、血小板及聚集、巨核细胞、中性粒细胞胞外网、骨髓小粒等后 22,631 个目标。PANNORAMIC MIDI II 和 250 Flash。[原始数据页 Image data、Annotations](https://zenodo.org/records/17486627) 报 246 例儿童初诊 ALL/AML/CML，Pappenheim 染色，40×、0.11 μm/像素。发布版警示逐人标注记录有误，合议标签可用。
- **P 外周域**为 de Almeida 的 AC1。31 个采集组、158 个图块，从二值掩膜取连通域质心，去掉小于 16 像素的连通域，2,839 个目标。Hamamatsu NanoZoomer 2.0。[原始库索引 S-BIAD440](https://www.omicsdi.org/dataset/bioimages/S-BIAD440) 包括骨髓增生异常综合征、贫血及对照，H、P 的检测子集病种比例未核。掩膜相连可能合为一点，属本报告推断。

下表全部为 [D1 补表 1](https://www.medrxiv.org/content/10.64898/2026.10.23.26366335v1.full.pdf#page=25) 原报均值 ± 折间标准差，粗体只表示行内最高均值。前 3 行是 A 的留出结果，后 6 行按同源对应上方留出。没有只含外周血的源到另一纯外周血目标的组合。

| 单源→评测域 | Blob | Faster R-CNN | NCA | 口径 |
|---|---:|---:|---:|---|
| M→M | 0.50±0.11 | 0.83±0.06 | **0.86±0.04** | 集内混合 |
| H→H | 0.82±0.02 | **0.88±0.01** | 0.84±0.01 | 集内骨髓 |
| P→P | 0.45±0.12 | **0.89±0.03** | 0.85±0.08 | 集内外周 |
| M→P | 0.27±0.12 | 0.63±0.21 | **0.90±0.03** | 外周目标 |
| H→P | 0.34±0.24 | 0.84±0.06 | **0.89±0.03** | 外周目标，同时换材料 |
| M→H | 0.49±0.07 | 0.63±0.15 | **0.84±0.01** | 骨髓目标 |
| P→H | **0.80±0.01** | 0.29±0.14 | 0.71±0.05 | 骨髓目标，同时换材料 |
| H→M | 0.54±0.01 | **0.82±0.02** | 0.81±0.01 | 混合目标 |
| P→M | 0.61±0.11 | **0.70±0.09** | 0.59±0.25 | 混合目标 |

[D1 表 1](https://www.medrxiv.org/content/10.64898/2026.10.23.26366335v1.full.pdf#page=5) 按三种集内条件和六种跨域条件等权汇总，Faster R-CNN 0.87±0.02 与 0.65±0.18，NCA 0.85±0.01 与 0.79±0.11，Blob 0.59±0.16 与 0.51±0.18。此处 SD 是条件间差异。**同一外周源 P 换目标，从 M 的 Faster 领先变为 H 的 Blob 领先。** 按原表重算六向最差均值分别为 Faster 0.29（P→H）、NCA 0.59（P→M）、Blob 0.27（M→P）。P→H 的 A−B 依次为 0.89−0.29=0.60、0.85−0.71=0.14、0.45−0.80=−0.35。小落差与较高外测分不必一致。不能仅据点估计宣布差异显著。

**上游、公开性及边界。** 该定位基准有依据支持源域限定，Blob 无学习权重，Faster 随机初始化，NCA 为本文训练的小网络，低样本节明确从头训练。无上游学习裁图器，独立机构及分组见方法。最严格子集至少包括 Blob 与 Faster 的上述点定位，NCA 全量初始化未单独写明。未核到跨库逐图去重或全部运行日志。[D1 数据与代码声明](https://www.medrxiv.org/content/10.64898/2026.10.23.26366335v1.full.pdf#page=18) 列 [Zenodo](https://zenodo.org/records/17486627) 和 [BioImage Archive](https://www.ebi.ac.uk/biostudies/BioImages/studies/S-BIAD440)，B-ALL 受限，代码和训练权重称正式发表后公开。补表 2–3 中作者另尝试复用 12 个管线中的 3 个，比较含不同预训练来源和部署兼容性，不能与上述受控训练矩阵混排。该研究为预印本。

### 同文的骨髓单细胞分类与计数另计

[D1 图 3B、方法及补表 4、补图 4](https://www.medrxiv.org/content/10.64898/2026.10.23.26366335v1.full.pdf#page=27) 的冻结 DinoBloom-S（22M）只服务后段分类。两个已有标注单细胞库合为原始细胞、中性粒及前体、嗜酸/嗜碱、有核红系、单核类及前体、其他含伪影，共六组。作者称 zero-shot 时只用另一库有标签原型。少样本从目标五折中非测试折聚类，每簇标 20 个代表，目标 5 近邻与源原型合并。原始裁图生成和分类患者隔离未知。

| 骨髓 A→B | 仅源原型宏 F1 | 目标每簇 20 枚，宏 F1 / 加权 F1 | 解释 |
|---|---:|---:|---|
| Höfener→Matek BMC | 0.48 | 0.67 / 0.76 | BMC 21 簇，DinoBloom 预训练用过 BMC 训练部分。此处 1 枚/簇宏 F1 仅 0.43，低于仅源原型 |
| Matek BMC→Höfener | 0.37 | 0.67 / 0.80 | 48 簇，预训练重叠未知，报告称提升 0.31，展示值相减为 0.30，可能有舍入 |

零样本分数来自[图 3B](https://www.medrxiv.org/content/10.64898/2026.10.23.26366335v1.full.pdf#page=9)，无对应加权分、同口径源留出和强非 FM 对照，不能计算 FM 外测净收益。这里是源原型与加入 B 标注的比较。该文[图 4E](https://www.medrxiv.org/content/10.64898/2026.10.23.26366335v1.full.pdf#page=11) 另报 B-ALL 两位专家各标 4,000 个细胞后的同队列原始细胞比例误差，属于人工标注区域内的比例估计。

### 外周三类框检测，集内与重标注

| 原表及协议 | 输入、划分及监督 | 同表结果，依次为 mAP50 / mAP@[.50:.95] | 可核性 |
|---|---|---|---|
| [D2，2025-10-27，表 1–3、图 9](https://pmc.ncbi.nlm.nih.gov/articles/PMC12559723/) | TXL-PBC 1,260 图、18,143 框，图级混洗 882/252/126。320²，100 轮。WBC、RBC、血小板三类，不分病种 | YOLOv11s 0.984 / 0.858。YOLOv8s 0.978 / 0.864。YOLOv5s 0.980 / 0.857。RetinaNet 0.979 / 0.808。Faster R-CNN 0.969 / 0.798。SSD300 0.973 / 0.786。表后声称 v8s 两项均最高，与表中 AP50 冲突，采用原表 | 种子、离散度、具体匹配和漏框实现未知。[数据 v8](https://doi.org/10.6084/m9.figshare.27073186.v8) 与[仓库](https://github.com/lugan113/TXL-PBC_Dataset)，完整权重未核 |
| [D3，2026-07-27，表 3–10](https://pmc.ncbi.nlm.nih.gov/articles/PMC13464915/) | 同名库，**另生成**图级 882/252/126，划分种子 0，等比例填充 640²，三类。验证集选损失与曲线控制点。同一测试集，训练方案随框架变化 | 五种子 0–4，均值±SD，单位 %。BloodContourNet 99.08±0.09 / 87.78±0.21。DINO-DETR 98.00±0.16 / 87.08±0.27。YOLOv26-L 98.40±0.13 / 86.40±0.24 | 严格指标三类宏平均，IoU 步长 0.05，召回计漏检，图 7 在 0.5 计未配框。图像近重复筛查未命中，缺患者和涂片 ID。代码、权重与精确划分按申请 |

D2 的新名称容易误导。[数据整合与表 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC12559723/) 显示 BCCD 取 160/364 图，剔除 172 张严重重叠、25 张失焦和 7 张白细胞破损图，另取 Aslan BCDD 100 图、PBC 和 Raabin-WBC 各 500 张白细胞图。以表 1 和合计一致的 160 为准，正文一处另写 163。四源共 250 张初始人工标框，训练 YOLOv8n 辅助标其余图，再人工复核。模糊增强用于辅助标注模型，不能据此断言评测拆分含增强副本。原 BCCD 可见漏标红细胞。混合库和任一来源互测须排除同图，不能默认独立。[D3 §2.1–2.2](https://pmc.ncbi.nlm.nih.gov/articles/PMC13464915/) 指各图缺统一物理尺度，Raabin 来源 100×，其他不全。

[D3 表 7–10、13](https://pmc.ncbi.nlm.nih.gov/articles/PMC13464915/) 的 BloodContourNet（28.1M）严格指标 95% 种子区间 [87.52,88.04]%，比 47.5M 的 DINO-DETR 高 0.70 个百分点，配对 t 检验 p=0.013，精确双侧 Wilcoxon p=0.0625。三类红/白/板分别 89.9/87.3/86.2%。轮廓从框弱监督得到，只辅助抑制重叠候选，不提供细胞掩膜验证。DINO-DETR 是检测器名，无证据把它计作 DINO 自监督 FM。D2、D3 具体初始权重未全部披露。

### 外周框检测的跨集候选、反例与目标监督

| 证据等级与来源 | A→B、输入和原报分数 | 核查后的边界 |
|---|---|---|
| 跨库权重迁移，选模待核。[D4 MICCAI 2025，第 7–8 页表 1](https://papers.miccai.org/miccai-2025/paper/4658_paper.pdf#page=8) | BCCD→Aslan BCDD。YOLOv8，50 轮，3 种子均值，SD 未给，A 留出未知。B 的 mAP50 / mAP50–95（%）为原始 65.20 / 36.70、Reinhard 79.53 / 44.03、Macenko 65.43 / 35.27、Vahadane 57.57 / 31.30、StainGAN 89.60 / 53.97、LStainNorm 85.83 / 50.00、BeerLaNet 86.80 / 51.33 | 需要模板时从训练库随机抽图，BeerLaNet 为可训练染色分解，无目标模板。原表最高为 StainGAN，目标数据有无参与 GAN 训练不明。原表并非所有标准化均有效。B 只标红白两类，删板、尺寸、匹配、选模未交代完整，[公开训练](https://github.com/xutianyue/BeerLaNet/blob/main/train.py)与[测试脚本](https://github.com/xutianyue/BeerLaNet/blob/main/test.py)是分类逻辑，未复核到 YOLO 的运行配置和权重。不能认定严格直测冠军 |
| 明示直接应用，仅可视化。[D5 2024，表 6、图 9](https://www.researchgate.net/publication/378400816_DWS-YOLO_A_Lightweight_Detector_for_Blood_Cell_Detection) | BCCD 364 图，640×480→416²，图级 7/2/1，DWS-YOLO 1.56M，A 三类 mAP50 93.8%→Raabin-WBC 五个可视样例 | B 的全库框 AP、漏检和阈值锁定未知，无法量化。不能把截图中“全部白细胞”换算为召回 100% |
| 同名异版且标签不齐。[D6 2026-03-29，§3.1–3.2、表 6–7](https://link.springer.com/article/10.1007/s44163-026-01176-5) | 文中 BCCD 1,344 图，随机 7/2/1，640²，种子 42。YOLO-ECL（2.50M）/YOLO11n 在 A 的 mAP50 为 95.8/94.5%，另在 Roboflow LISC 为 86.2/84.4% | 其引用的 BCCD 官方仓 364 图。LISC 列 513/49/21 且为五种白细胞亚型。原三类头如何产生五类、是否逐库重训、扩增与原图隔离均待核，不能连为下降曲线 |
| 目标有监督且源库重合。[D7 2026-05-26，表 1–2、4–5、8](https://www.mdpi.com/1999-4893/19/6/428) | CRS-YOLOv5-ALT（基线 1.67M）。BCCD 640×480，随机 8/2，训练池 5% 有标注，其余半监督，验证集 3 种子 mAP50 / mAP50–95 为 91.97±0.13 / 59.73±0.16%。TXL-PBC 同样 5% 有标注单次跑出 96.16 / 72.95%，基线 94.58 / 70.42% | 作者称 cross-dataset applicability。目标另有 5% 标签，不能算直测。表 4–5 的 BCCD 血小板严指标反而低于 CSD，42.11% 对 47.86%。表 4 的类别值算术平均为 (59.29+68.41+42.11)/3=56.60%，与 All 59.73% 不符，聚合方法待核 |
| **感染红细胞单类框**，有权重直迁但目标择优。[D10 2024-04-16，表 3、7–9](https://pmc.ncbi.nlm.nih.gov/articles/PMC11022477/pdf/#page=14) | MP-IDB 210 张薄涂片图，2592×1944，图级 80/20，训练图增强到 1,000，输入 416²→MRC-UNIMAS 472 图，1,000×，新含诺氏疟原虫。原 YOLOv4 mAP 93.87→81.43%，剪枝 RC3_4 88.09→90.70%。B 召回 86→96% 为两模型间比较，RC3_4 命中 708/740，精确率 59% | 用各自最佳权重测 B，论文依据 B 表宣布最佳变体。A、B 排名反转，B 上领先 90.70−81.43=9.27 个百分点。固定候选预测与事后在 B 选赢家须分开。权重选择细节、IoU 匹配阈值、种子与区间未知，不能标为 AP50。A [公开](https://github.com/andrealoddo/MP-IDB-The-Malaria-Parasite-Image-Database-for-Image-Processing-and-Analysis)，B 需索取 |

[D4 的源链接](https://github.com/Shenggan/BCCD_Dataset#readme) 明列 VOC 364 张 JPG 和 364 份 XML、白/红/板三类，论文写 366。[目标仓库](https://github.com/draaslan/blood-cell-detection-dataset#readme) 明列 100 张 256²，2,237 个红细胞和 103 个白细胞，GitHub、Kaggle、Hugging Face 同库。以上库未知患者级交集。D5–D7 的官方训练权重和完整脚本未核实，D10 同样未核到权重。D4–D7、D10 无可归因于 FM 的外测增益。

### [D8] 同一视野换倍率重拍与计数

[PlasmoCount 2.0，npj Digital Medicine，2026-09-30，表 1–3、7](https://www.nature.com/articles/s41746-026-03307-9_reference.pdf#page=3) 在含人和动物疟原虫的薄涂片中先检测所有红细胞。按全视野 DINOv2 表征聚类分 5 折，同库框 AP50 / AP50–95（%，均值±折间 SD）为 YOLOv8n 98.77±0.82 / 77.71±6.73，s 99.02±0.35 / 79.29±4.69，m 98.91±0.71 / 79.31±4.92，l 98.98±0.49 / 78.95±5.20。作者未检出显著差异，非等效证明。初始表 1 与表 2 划分口径不混排。DINOv2 在此用于**划分**，不能算检测模型用了 FM。另选 Raabin 595 张显微图重标 813 个白细胞并为红细胞造伪框加入训练，属于目标信息参与。

[计数表 3、方法](https://www.nature.com/articles/s41746-026-03307-9_reference.pdf#page=8) 用 20 个同中心视野换 100×、40× 物镜拍摄，以人工中位数为参照。每图总细胞计数 MAE 分别为 100× 1.050、40× 原模型 14.950、40× 裁到同视野 1.400、40× 双峰尺度训练 2.000。后两者改变视野或训练，均未给跨库框 AP。框匹配漏检与误检可在总数中抵消。图像部分公开，其余按申请，权重开放情况未核实。

**检测专项检索补记。** 2026-12-12 先用 `peripheral blood smear blood film leukocyte object detection localisation benchmark competition review`、`erythrocyte platelet object detection blood smear blood cell counting systematic review`、`bone marrow cytomorphology cell detection localisation dataset benchmark`，再检索 `"trained on BCCD" "tested on" blood cell detection external validation`、`"white blood cell detection" "cross-dataset" smear`、`"BCCD" "without retraining"`、`LISC trained tested Raabin-WBC test ALL-IDB1 detection boxes external evaluation object detection`、`"red blood cell" "cross-dataset" "detection" generalization RBC YOLO malaria object detection BBBC041`、`"DinoBloom" "cell detection" object detector`、`"Uni-Hema" "object detection" blood cell counting object detection vision language YOLO SAM Mask R-CNN DINO CLIP cross dataset`，另限 365 天和 `after:2025-12-11` 搜 `"blood cell detection" "cross-dataset" YOLO BCCD`。PMC、Springer、MICCAI、medRxiv、GitHub、法国数据门户、Health Data Hub、ResearchGate 作者全文。由 TXL-PBC 追前身和后续引用、由 D1 追原始权重、由挑战追三队材料。排除只测血片诊断、寄生虫本体、感染单细胞分类和只报图像命中的“检测”。未核齐 ALL-IDB1、原版 LISC、PBC 反向框测试、严格多源或留一实验室框测试、独立血小板 AP、同头换 FM 权重后固定外测。可续查 `"BCDD" "trained" "tested on BCCD" AP50`、`"platelet localization" "leave-one-site-out" blood film`。公开数据与仓库页访问日期同上。

## 分割的标注、提示和成绩

**能支持的结论。** U-Net 及其变体反复用作基线或主干，Mask R-CNN 用于分离整细胞，SAM 家族既有直接参与推理，也有只用来造标签的情形。单看 Dice 会把已知中心的合成白细胞、真实裁图、先定位再切出的局部和计入漏检的整条流程混在一起。下面没有找到能核实全流程未见目标、只换 FM 预训练权重并在多个外部血库重复获益的比较。[S2–S8, S10–S14]

### 样本与采用

| 不带模型词先找到的集合 | 复核范围 | FM 为主方案 | 确认固定跨集 | FM 占已确认直测 |
|---|---|---|---|---|
| 白细胞，2014–2019，论文 [S1 表1](https://pmc.ncbi.nlm.nih.gov/articles/PMC10909159/) | 14 个不同作者年份条目，含骨髓混合研究 | 表中分割栏明确 FM 0/14（0%），未列权重清单 | 确认 0/14（0%），流程待核 14 | 不适用 |
| 红细胞，2014–2019，论文 [S1 表3](https://pmc.ncbi.nlm.nih.gov/articles/PMC10909159/) | 10 条，和白细胞表有交叉，不相加 | 表中分割栏明确 FM 0/10（0%），未列权重清单 | 确认 0/10（0%），流程待核 10 | 不适用 |
| 骨髓 SegPC-2021 比赛，前五队 [S7 摘要](https://doi.org/10.1016/j.media.2022.102677) [S8 表1](https://proceedings.mlr.press/v156/afshin21a/afshin21a.pdf#page=6) | 只计前五份提交，16 队交终测，41 队交验证 | 明确 0/5（0%），按完整权重口径至多 5 队待核 | 比赛指定测试属同库，0/5（0%），赛外未知 | 不适用 |

这些是**清单中可确认的下限**。旧综述列方法，未逐篇重读，若要求完整预训练溯源，FM 未核上限分别为 14 和 10。不能把未列出直测解释成没做。白细胞 14 条中 Shahin、Miao、Nikitaev、Liu 等明确涉及分水岭，红细胞有 Miao 和 Das 等同类实例。综述使用英文关键词及相关性筛选，表1、3并未覆盖到其发表年 2024。SegPC 前五队均用深度学习，第三、四名据 [S8 §4](https://proceedings.mlr.press/v156/afshin21a/afshin21a.pdf#page=7) 使用 Mask R-CNN，第三名有[官方实现说明](https://github.com/dsciitism/SegPC-2021)。2023 年后外周血专项补搜有 [S2–S6, S10–S11, S13–S14, C3]，缺同范围连续清单，无法给出现代采用率或时间趋势。

### 集内与使用目标标注的结果

下表“表”表示原表可见，“述”表示作者文字，“判”是本报告的判定。Dice 和 IoU 均按论文所用尺度，不从其中一项反推另一项。除另注外，未核实逐患者切分、按图还是按像素汇总、重复种子数或区间。只报告给定候选中的数字顺序。

| 对象、来源和协议 | 原报及同表对照 | 为什么用、可比边界 |
|---|---|---|
| 白细胞核、胞质、背景三类语义 [S2 §4、表4/6、附表A2/A4](https://pmc.ncbi.nlm.nih.gov/articles/PMC12653411/) | 表，自动，224²，按图。CellaVision 75/无验证/25，JTSC 225/无验证/75，Raabin 800/112/233。表6 的 Base→加注意力卷积→再加门控 Dice 分别为 0.9495→**0.9611**→0.9589，0.9621→0.9713→**0.9714**，0.9091→0.9112→**0.9119**。 | 述，双 U-Net 改善弱边界和噪声，完整版约 89.62M，初始化未核。判，CellaVision 去掉门控反而更高，但完整版 mIoU 0.9214 高于 0.9189。Raabin 表4 普通 U-Net 0.9068 仍接近，§4.3 说明混入文献数，优先信表6 自测。 |
| 红细胞整细胞实例 [S6 图2](https://pmc.ncbi.nlm.nih.gov/articles/PMC10250619/) | 述，CoMMiTMenT 健康对照，未染色 100× 明场，187 图 8,222 个红细胞，三次随机划分，每次从 150 训练图取 50，测 37。Mask R-CNN 平均 AP50 **0.98**、AP75 **0.95**。 | 述，需分离单细胞算形态特征。只训练 10 图时 AP50 仍 0.963±0.021，但图2D 有漏检和残缺。非标准染色涂片，非 AP@[.50:.95]。 |
| 血小板实例与计数 [S11 §3、§5.2、§6.4](https://link.springer.com/article/10.1007/s10791-026-10790-x)，2026-11-05 正式 | 表与述，BCCD 有血小板框的 201 图，PBC/Acevedo 的 2,348 张血小板图中按色斑候选留 1,977，合计 2,178 图、8,113 个实例。两库各按图 70/15/15 分开后纳入训练与评估。单次固定种子。 | 述，BCCD 用真值框提示 SAM，PBC 用自动候选框提示，只生成掩膜。预测用超分辨率、Mask2Former、密度头。判，含目标监督和 SAM 参考标签，排除无候选图。AP 口径未明确到框/掩膜及阈值序列，无法按实例 AP 排名。非登革热诊断验证。 |
| 模拟拥挤的白细胞整细胞实例 [S10 §4.1、4.3–4.5、表3/8](https://wrap.warwick.ac.uk/id/eprint/139218/1/WRAP-nuclick-Rajpoot-2020.pdf#page=8) | 表，NuClick 用**真值掩膜中心**做正负点图，256²。像素 Dice 0.983，AJI 0.954，PQ 0.958（IoU>0.5），LD 为 0.978、0.943、0.949。 | 述，11,000 张外周血单细胞经变形等合成 2,689 张，每图 10–30 个细胞。判，原细胞跨划分复用未排除，合成类似骨髓，未测真实骨髓外测。LD 负点规则不同。§4.3 将 DQ 写成 F1 除以二，与表中 PQ≈SQ 不符，只引原数。 |
| 单细胞和视野二值语义 [C3 表1、训练步骤3/5](https://openaccess.thecvf.com/content/CVPR2026/papers/Rehman_Uni-Hema_Unified_Model_for_Digital_Hematopathology_CVPR_2026_paper.pdf#page=7) | 表，Uni-Hema 联训再训分割头，TransNetR 逐库训练。Dice 百分数依次为 Uni-Hema / TransNetR，贫血 AneRBC 93.4/93.6，健康 94.1/95.2，Elsafaty 99.9/99.5，KRD 94.5/94.9，MD-2019 77.6/86.7。 | 判，各库允许训练，预算不同。表中六行直接算术平均，Uni-Hema 为 (93.4+94.1+99.9+90.5+94.5+77.6)/6=91.67，TransNetR 为 (93.6+95.2+99.5+92.1+94.9+86.7)/6=93.67。图文多任务没有在每库都赢。 |

[S2 附表A6](https://pmc.ncbi.nlm.nih.gov/articles/PMC12653411/) 另扫注意力头数，Raabin 8 头 Dice **0.9170**（原标 95% CI 0.9144–0.9194），4 头 0.9119（0.9099–0.9139）。JTSC 上 16 头 0.9720（0.9671–0.9770），4 头 0.9714（0.9689–0.9739）。这些是库内多配置结果，未明确区间重采样单位或另设无偏测试，不能把扫描最大值当独立确认的优势。

**骨髓另列。** [S7 主办者摘要](https://doi.org/10.1016/j.media.2022.102677) 与 [S8 第二名论文表1](https://proceedings.mlr.press/v156/afshin21a/afshin21a.pdf#page=6) 的 SegPC-2021 是多发性骨髓瘤浆细胞实例，核和胞质分标，两套设备，775 图中 277 图作终测。先后公布带标注图 298、200 张，S8 §4 却写 290、200。终榜 XLAB Insights **0.9389**、bmdeep 0.9385、DSC-IITISM 0.9382、507 0.9366、AIVIS 0.9276。按 [S9 评测复核，检索 SegPC](https://research.adfoucart.be/pub-html/FOUCART23-CMIG.html)，用每个真值实例的最大 IoU 再平均，额外假阳性不扣分。第一与第二仅差 0.0004，未见区间。[冠军团队技术说明，2021-05-04](https://xlab.si/blog/cell-segmentation-for-blood-cancer-diagnosis/) 列 SCNet、ResNeSt、集成投票，自报 0.9368 与上述两源不一致，取主办者结果。第二名用 U-Net 自动找核再以四尺度分胞质。[S2 表A2](https://pmc.ncbi.nlm.nih.gov/articles/PMC12653411/) 的 SegPC 重划 360/89/49，加和 498 与所列 493 不符，2,633 张裁图源自原图，两版本相测排除。

[S12 §3.2、附表4](https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2026.1856163/full)（2026-06-24 正式）为单院多发性骨髓瘤骨髓涂片，Wright–Giemsa，40×，0.25 μm/像素。Cellpose-SAM 用本院标注裁图微调，另 10 位患者 250 个细胞上每细胞 IoU 中位 0.87（四分位 0.81–0.91），IoU 0.5 匹配的检测 F1 0.92。分割后才用 DinoBloom-B 做形态表征。未核实分割权重版本和提示细节，不能据此称 DinoBloom 分割或外测获益。

### 下游固定后外测的原报结果

只列明确说明冻结、选模依据和测试对象的流程。均无可核实的全流程未见保证。外部参考掩膜和聚合方式有疑点时保留原数，**无法跨论文排名**。

| 流程、A 留出 | B 及目标信息 | 原报成绩及同时对照 |
|---|---|---|
| [S4 表2、5，§§2.2.2、2.5、2.9、3.7–8、图4](https://pmc.ncbi.nlm.nih.gov/articles/PMC13566365/)（2026-09-03 正式）。Dicle，原始细胞、淋巴、中性粒三类合为白细胞。记录级 10,305/2,208/2,208，45 组重复图与掩膜对未跨分区。A 条件 Dice/IoU 0.7188/0.5796，端到端 0.6705/0.5408。 | → Raabin-WBC，11,200 条，亚类无法恢复。A 验证集选两个模型、阈值及增强，早停、后处理锁定，B 不训练不校准。256² 输入，源专家掩膜转框训练 YOLOv13-N，自动框扩 25% 后 128²，分割学自动伪掩膜。 | ROI 可用 2,071/11,200（18.49%），条件 Dice **0.3760**，含定位失败的端到端 Dice **0.0411**、IoU **0.0253**。没有同口径外部 FM 对照。 |
| [S13 表1、8，§2.1–2.3](https://www.mdpi.com/2078-2489/17/3/262)（2026-03-05 正式）。AML-Cytomorphology LMU 18,365 单细胞图，75/15/10，验证准确率选模，源 Dice/Jaccard 97.53/95.87%，裸 U-Net Dice 92.50%。LMU 训练，另有 LISC 参与通道设计，视作辅助来源。 | → JTSC 300 张。作者称以下四库均不调参、不重训，固定着色 224² 后三类语义分割 128²。 | 表8，依次为完整方案 Dice/Jaccard、去着色 Dice、普通 U-Net Dice，均为百分数。**97.90/96.63**、96.78、93.30。 |
| 同 [S13 表8](https://www.mdpi.com/2078-2489/17/3/262)，LMU 加辅助来源 | → BASE CYTO 87 张，多细胞，CHU Tlemcen | **96.09/93.24**、94.88、91.43。是四个外部目标中完整方案的最低 Dice。 |
| 同 [S13 表8](https://www.mdpi.com/2078-2489/17/3/262)，LMU 加辅助来源 | → 作者称 CellaVision，表1及参考26 指向 **Acevedo 的 17,092**，不是 S2 的 100 图 | **97.47/95.63**、96.31、93.82。实际有掩膜的图数未知。 |
| 同 [S13 表8](https://www.mdpi.com/2078-2489/17/3/262)，LMU 加辅助来源 | → ALL-IDB2 260 张，表1 标核分割，掩膜来源未核 | **98.73/97.74**、96.92、93.56。§3.1 正文另写 Jaccard 95.87%，采用表7、8共同给出的数。 |

- **S4 复核。** 表3 检测器的 mAP50=0.9516、mAP50–95=0.7423 来自 Dicle **验证集**，不属于独立测试，也不能把外库 18.49% ROI 覆盖当 AP。表6 的内部配对只取 2,063 条专家阳性，完整扩散分割与不用扩散的差为 0.7188−0.7263=−0.0075，原报记录级 bootstrap 95% CI [−0.0083, −0.0066]，不能当患者级区间。检测器约 2.46M、yolov13n.pt 初始化、种子 42，分割器约 11M，未见主方案使用 FM。若同一评分区域、同一逐条均值，且只给漏检补零，自算 0.3760×2,071/11,200≈0.0695，与 0.0411 不合。可能有评域或有效样本不同，不自行改数。无阴性视野误报评估。B 掩膜问题见下文。未确认像素标签范围与分母一致，不算源减目标。
- **S13 复核。** 作者说全部外测，§2.2 在 LMU、LISC 查颜色直方图，§2.3.2 据此选通道，故 LISC 257 图的 97.48/96.06% 对普通 U-Net Dice 93.70% 归入**使用过目标信息**。其余四库保留为有辅助来源的固定外测。核、胞质、背景的权重及掩膜制作不明，难算可比落差。源码 [着色](https://github.com/Mostafa-EHD/Stain-Standardization/blob/main/image_colorization_transformer.py) 和 [另一实现](https://github.com/Mostafa-EHD/Stain-Standardization/blob/main/image_colorization.py) 冻结 VGG16，§2.3.1 却说全层可训练。[分割脚本](https://github.com/Mostafa-EHD/Stain-Standardization/blob/main/leukocyte_segmentation_module.py) 设增强 seed=2、验证准确率早停，[推理](https://github.com/Mostafa-EHD/Stain-Standardization/blob/main/inference_stain_standardized_deep_learning_framework_for_robust_leukocyte_segmentation.py) 加载两模型逐图算阈值后 argmax。代码可见，权重、训练图清单与评分复现未核。常规 ImageNet 权重，不列为视觉 FM。

### 跨集声称、排名反转和 FM 的边界

**核、胞质三类语义。** [S2 附表 A8](https://pmc.ncbi.nlm.nih.gov/articles/PMC12653411/) 称 leave-one-out，表是单源训练、逐个目标测试的矩阵。下列每格是 DSC / IoU。CellaVision 指博客裁图，JTSC 指江西特康，分割标签由专家描绘，[原始仓库 README](https://github.com/zxaoyou/segmentation_WBC) 另提示类别标签未全经专家复核。未核实早停、后处理或超参仅依 A，尤其两个库无验证列，归入**有外测矩阵但严格选模待查**。

| 单源 A → B | DCSAU-Net | GA2Net | GAAD-U-Net |
|---|---|---|---|
| CellaVision → JTSC | 0.3390 / 0.2569 | **0.4978 / 0.4109** | 0.4369 / 0.3611 |
| CellaVision → Raabin | 0.5521 / 0.4632 | 0.6583 / 0.5581 | **0.7839 / 0.7176** |
| JTSC → CellaVision | 0.3362 / 0.2790 | **0.3741 / 0.3275** | 0.3524 / 0.3043 |
| JTSC → Raabin | 0.3678 / 0.3214 | 0.3849 / 0.3507 | **0.3937 / 0.3592** |
| Raabin → CellaVision | 0.5567 / 0.4697 | 0.7162 / 0.6175 | **0.7822 / 0.6881** |
| Raabin → JTSC | 0.3563 / 0.2979 | **0.4374 / 0.3837** | 0.3575 / 0.3060 |

同表对角线按上述模型顺序，CellaVision 源 DSC 0.9460、0.8989、0.9589，JTSC 源 0.9592、0.9680、0.9714，Raabin 源 0.9102、0.9055、0.9119。**固定任一源，换另两个目标，GA2Net 和 GAAD-U-Net 的顺序都反转**。以 CellaVision 为源，GAAD-U-Net 发生更大落差的目标是 JTSC，0.9589−0.4369=0.5220，对 Raabin 为 0.9589−0.7839=0.1750。GA2Net 相应为 0.8989−0.4978=0.4011 和 0.8989−0.6583=0.2406。均为按表对角线与同一训练行重算，未核权重校验值。按表头，0.7839 是 CellaVision→Raabin，反向是 0.7822。未报告跨库重复区间。

**自动二值白细胞分割。** 以下按作者给出的同表数算整套方案之差，不把相同架构名称当成预训练消融。

| 流程 | 源内及目标原报 | 能说到哪一步 |
|---|---|---|
| [S3 图2、表3/5/6/8、§3.11](https://www.mdpi.com/2075-4418/16/11/1737)（2026-06-04 正式），Dicle → Raabin | Dice 按 TransNet–SAM2 / StarDist / U-Net / SAM2 排列。A 为 0.95/0.91/0.89/0.92，均标 ±0.01，B 为 **0.91**/0.87/0.85/0.88，B 的 IoU 为 0.84/0.79/0.76/0.81。 | 对 StarDist 外测高 (0.91−0.87)×100=**4 个百分点**，按同一白细胞二值目标和作者叙述配对，A−B 均 4 点。U-Net 也降 4 点，SAM2 提示条件未完全对齐。外测更高不等于落差更小，外表无区间。 |
| [S3 §2.1.3、表9](https://www.mdpi.com/2075-4418/16/11/1737)，Dicle → ALL-IDB | 100 张含 ALL 原始细胞图，版本未指明。A 同上，B 同序 Dice **0.89**/0.84/0.81/0.86，IoU 0.82/0.75/0.71/0.78。 | 相对 StarDist 外测高 (0.89−0.84)×100=**5 点**，是两目标中较低的 Dice。只测原始细胞，与源全白细胞前景范围不同，不算落差。 |
| [S5 §3–7、表1/2](https://ietresearch.onlinelibrary.wiley.com/doi/10.1049/ell2.70185)（2025-02-21），快速染色 300 图 → 作者称 Wright 100 图 | 按[数据仓库](https://github.com/zxaoyou/segmentation_WBC) 数量和来源推定 JTSC → CellaVision。去掉掩膜与点框输入的 SAM ViT-B，40 轮微调，阈值 0.5。目标像素 F1 / IoU，CLAHE+SAM **0.879/0.796**，SAM 0.850/0.762，Med-SAM 0.861/0.766，Guo 0.681/0.608，U-Net 0.627/0.546。 | 作者为增强边缘而加局部直方图均衡化，直接消融的 F1 差是 **+2.9 点**，这是 CLAHE 的效果。对 Guo 差 +19.8 点，但网络和处理同时变。Med-SAM 提示、原始检查点、目标是否参与选模、源留出、方差未知。 |
| [S6 图4](https://pmc.ncbi.nlm.nih.gov/articles/PMC10250619/)，CoMMiTMenT 187 图全训 → ThalassemiaPBS | 地中海贫血，视野缺完整掩膜，免重训只看图。 | 无外部 AP。 |
| [S6 图4](https://pmc.ncbi.nlm.nih.gov/articles/PMC10250619/)，同源 → Chula-RBC-12 | 原标注为点和形态类别，只看图。 | 无外部 AP。 |
| [S6 图4](https://pmc.ncbi.nlm.nih.gov/articles/PMC10250619/)，同源 → MP-IDB | 仅寄生虫感染细胞有对应标注，示例中黏连红细胞未分开。 | 无外部 AP。 |

**S3 为何只能作线索。** §2.1 和表3 称从 4 张 Dicle 全片重叠滑窗筛得 14,720 个 256² 块，按患者 10,304/2,208/2,208 划分，未提供归属表。主方案是 ImageNet-22K Swin-Tiny 加预训练 SAM2，图2 称冻结图像编码器，以多尺度特征驱动解码，无人工提示。对照 SAM2 接受微调。§3.8 表5 下方明确有提示的 SAM 基线在 Dicle 评测用**真值框**，表8、9 未分别重述外测框来源，故不能将它们与全自动方案按相同输入排名。表6 仅源内，加解码器 0.91→0.93，再加对齐、自训练至 0.95。实际检查点和种子未知。§3.11 明说仅 Dicle 训练，§2.1.2 说无目标调参，但表3 仍为 Raabin 列 7,840/1,680/1,680，未分清用哪个子集，弱标注自训练清单未知。筛掉白细胞面积不足 30% 的目标块也未解释前景从何得来。不可视为任意视野全自动测试。

更重要的是，[C5 原始数据论文](https://www.nature.com/articles/s41598-021-04426-x.pdf) 报 1,145 个分割样本（表3 中 218 个嗜碱粒只有整细胞标注，后续三类掩膜处理未知）、Galaxy S5 和 LG G3，[官方页面](https://raabindata.com/) 区分任务子集。S3 §2.1.2 写 iPhone 7、20×、5,000 幅，经步长 128 切到 11,200 块。块数与细胞数可以不同，但缺原始标识、成像差异解释和标注映射。S4 只核实 11,200 条掩膜非空、尺寸一致，无法推定两篇用了完全相同的块。S4 §2.3 明说与 S3 共用 Dicle 原材料，也不算独立复现。**不能拿 0.91 减 0.0411 估计 FM 增益**。

**其他提示或未见任务。** [S10] 的真值中心、[S11] 的真值框制标、[S4] 的自动检测框与 [S3] 无提示分开。[S12] 骨髓是目标微调。[S6] 可查[代码、数据和默认权重入口](https://github.com/marrlab/RedTell#segmentation-model)，[模型构造](https://github.com/marrlab/RedTell/blob/master/segmentation/segmentation_utils.py) 用 COCO_V1 Mask R-CNN ResNet50-FPN，[推理](https://github.com/marrlab/RedTell/blob/master/segmentation/predict.py) 转灰度 572²、阈值 0.5、保留面积大于 20 像素的掩膜。公开入口不等于逐表预处理和三次划分可精确复现。S2–S5 论文结果对应权重未核，S3–S4 的 Dicle 未见公开归档。S5、S3 都实际用到预训练分割模型，未见对应权重逐图排除目标来源的清单。S6 外测只定性，不作为确认的定量直测。

[S15 CVPR 2024 §4.1–4.4、表1](https://openaccess.thecvf.com/content/CVPR2024/papers/Wu_One-Prompt_to_Segment_All_Medical_Images_CVPR_2024_paper.pdf#page=6) 留出 WBC 作为**新任务**。人工提示目标模板、逐张模拟理想提示、模板自动网格三种情况分别评估。自动网格每图约 50 个掩膜，WBC Dice 百分数 One-Prompt 72.5、MedSAM 67.8、SAM-Med2D 52.6、TransUNet 49.1。模板选取、对齐哪种前景及如何汇总候选未充分核定，不能当作训练过血细胞同任务的 A→B。

[C3 表2](https://openaccess.thecvf.com/content/CVPR2026/papers/Rehman_Uni-Hema_Unified_Model_for_Digital_Hematopathology_CVPR_2026_paper.pdf#page=8) 把 BBBC041Seg 列为 unseen，Dice 86.2。正文分割数据清单同时列该库，[项目清单](https://github.com/intelligentMachines-ITU/Uni-Hema#dataset) 未逐项标训练或测试，WBC Image Dataset 和 SSL Seg 还链接同一仓库。[BBBC041Seg 作者说明](https://github.com/Deponker/Blood-cell-segmentation-dataset) 列 1,328 图及对应掩膜，[项目所链目录](https://datasetninja.com/blood-cell-segmentation) 说明是 BBBC041v1 检测原图的分割标注，含红白细胞与感染细胞。不能只凭 “unseen” 排除同图跨任务接触，也不能凭清单直接认定泄漏。

### 分割补充检索记录

以下论文、数据页与仓库均于 2026-12-12 联网检索，先查任务、再专项检索。首轮式含 `peripheral blood smear cell segmentation systematic review leukocyte nucleus whole cell segmentation benchmark`、`blood film instance segmentation erythrocyte platelet competitions annotated datasets`、`bone marrow cytomorphology cell instance segmentation challenge microscopy blood smear`。近 365 天单查 `"blood cell segmentation" leukocyte SAM cell segmentation blood smears generalization` 和 `"blood smear" segmentation blood cell instance external detection segmentation foundation model "Dice" white blood cells`。接着用 `"white blood cell segmentation" "cross-dataset" Raabin LISC ALL-IDB WBC validation`、`ALL-IDB → LISC and LISC → ALL-IDB segmentation trained on one dataset and tested on the other blood film leukocyte nuclei`、`"cross-dataset" blood smear segmentation BCCD PBC trained on BCCD tested PBC PBC to BCCD red blood cell segmentation`、`"RBC segmentation" "external datasets" cellpose blood smear SAM DINO panoptic`、`"platelet segmentation" "cross-dataset" BCCD Acevedo smear`。另查 source only、leave one lab out、unseen stain or microscope、DINOv2、DinoBloom、Uni-Hema、SAM、SegPC、NuClick、RV-PBS。通过 PMC、PMLR、CVF、Wiley、Springer、MDPI、作者站、GitHub 对照。由 S4 追到 S3，反向查 Raabin 原始掩膜，由 C3 追 S10、S14，由 SegPC 回查榜单和后续评测审计。SegPC 主办论文仅核摘要，原站未能打开，补以参赛论文及技术说明。没核到血小板、骨髓或染色红细胞同规则强 FM 对照直测，也没核到上述各库完整互测。反向或逐实验室留出仍有缺口，不等于没有研究。

## 骨髓涂片单列

### 固定模型跨院与缺失的对照

| 任务与来源 | 训练、独立性与决策 | A 留出与 A→B（原报） | 结论边界 |
|---|---|---|---|
| 单细胞分类，[F6 DeepHeme，2025-06-11 刊印全文图2B–C、图3](https://www.researchgate.net/publication/392611802_DeepHeme_a_high-performance_generalizable_deep_ensemble_for_bone_marrow_morphometry_and_hematologic_diagnosis) | UCSF 形态正常骨髓，400× 等效，专家定中心 96×96，23 类含红系、粒系、血小板团、伪影等。40 人 30,394 图内部五折早停选参，另 10 人 8,507 图留出。ImageNet 初始化 ResNeXt-50，五次快照取平均概率 | UCSF→MSK normal（10 人 2,694 图，Leica AT2），23 类平均 F1 0.92→0.89，按展示值差 3 点。源内单模型 0.89、各快照单用平均 0.86 | 作者明确训练、验证和调参限于源院，MSK 仅供外测。五折和五次快照均不表示独立种子。无同表 FM 外测或患者级置信区间，上游未逐图排重。 |
| 单细胞分类，[F6 同图2C](https://www.researchgate.net/publication/392611802_DeepHeme_a_high-performance_generalizable_deep_ensemble_for_bone_marrow_morphometry_and_hematologic_diagnosis) | 同一源、输入、标签与规则。混合队列含异常骨髓，如淋巴系肿瘤、急性白血病、骨髓增殖性肿瘤和骨髓增生异常综合征 | UCSF→MSK mixed（655 人 11,076 图），平均 F1 0.92→0.84，按展示值差 8 点，嗜碱粒细胞降幅最大 | **混合队列包括上述正常队列**，另加 645 片、8,382 图，增加了 Hamamatsu S360 扫描。两项外测相关，不能单独归因于设备或病种。 |
| 分类计数，[F5 §2.3–2.4、图6–7](https://www.frontiersin.org/journals/medicine/articles/10.3389/fmed.2025.1624683/full#F7) | 重庆大学附属肿瘤医院 40 片训练和验证，另 13 片多病种同院测试→西南医院 5 片均为弥漫大 B 细胞淋巴瘤（DLBCL），均 Wright–Giemsa。明说直接推理，完整阈值决策历史未知 | 22 类去除凋亡、非典型淋巴、未成熟淋巴、幼淋巴、涂抹细胞及其他，取 16 类比例与每片人工 300 个计数对照。逐片跨类别 Pearson 及一致性相关系数的均值同院约 0.8、外院约 0.73 | 计数相关不能提供外院框、像素或单细胞分数。无外院非 FM 同表对照，不能拆出 SAM 的贡献。 |

[F6 正式论文及数据声明](https://www.science.org/doi/10.1126/scitranslmed.adq2162) 提供[示例及演示](https://hemepath.ai/deepheme.html)和[训练代码](https://github.com/GoldgofLab/DeepHeme)，未核定完整权重和全量原图。按正式版图2C及结果段分目标报告。早期[2023 预印本表2、图3b](https://pmc.ncbi.nlm.nih.gov/articles/PMC9979993/) 尚未采用上述快照集成，UCSF→MSK 正常队列平均 F1 0.89→0.85，血小板团召回率 0.97→0.59。两版属一项工作，早期成绩只解释版本差异，不计作独立复现。

### 集内验证、目标信息及待查的高分

[F5，2025-09-24，§2.2.3–4、表3–4](https://www.frontiersin.org/journals/medicine/articles/10.3389/fmed.2025.1624683/full#T3) 的骨髓有核细胞来自 100× 油镜、0.1 μm/像素、1600×1600 图块，分割缩放到 1024×1024。通用 SAM（SA-1B，ViT-H 骨干 632M）用 800 张图的 800 个真值掩膜中心点微调解码器，冻结图像及提示编码器。验证为 200 张、2,274 个掩膜，SegEvery 自动出掩膜。未证实患者或玻片隔离，逐实例一对一处理未核清。表3 算的是**掩膜外接框召回率**。

| 方法 | Recall50（%） | Recall75（%） |
|---|---:|---:|
| Faster R-CNN | 96.52 | 93.35 |
| YOLOv3 | 97.60 | 92.39 |
| U-Net | 96.14 | 93.18 |
| Mask2Former | 86.86 | 68.55 |
| SAM 原权重 | 99.77 | 98.37 |
| SAM 微调 | 99.77 | 99.01 |

微调在 Recall75 比原 SAM 多 0.64 点，比表中最高非 SAM 方案 Faster R-CNN 多 5.66 点，Recall50 对原 SAM 无增量。此召回无法约束多检，作者讨论也指出会分出无关红细胞。表1 的 Dice 63.19% 测的是可阅片区域。为省标注，分类阶段对 83,957 张自动裁图继续自监督 MAE 重建，以 2,389 张标签图微调，608 张验证。表4 的 22 类准确率 MAE 77.92%、ResNeXt-101 77.16%、ViT-B 66.75%。§2.2.4 同时写 ViT-B 和加载 ViT-H，不能将 MAE 明确编码成某一 FM。全量数据、代码、权重、重复次数未核实。

[F8，2026-07-17 首发，10-19 正式版本，方法及结果](https://www.nature.com/articles/s41598-026-59908-7) 在同院 40 人中抽取 643 个 1600×1600 区域，100× 油镜、0.1 μm/像素，三位专家一致标注 12,164 个 DLBCL 细胞与 20,083 个其他有核细胞，区域数据随机 8∶2，按该验证集选模。[出版方在刊稿表2](https://www.nature.com/articles/s41598-026-59908-7_reference.pdf) 两类框 AP50 平均值为 YOLOv5 0.937、YOLOv8 0.934、YOLOv3 0.929、Faster R-CNN 0.900、Cascade R-CNN 0.893、CornerNet 0.303。**作者综合选 YOLOv8，单看 mAP50 最高的是 YOLOv5**。二者分类准确率分别为 0.890 与 0.740。框召回计漏检，分类分母及冲突匹配未核清。四院 77 人只有浸润诊断且用该批标签按 Youden 指数选 2.12% 阈值。按 95−40 算还有 55 名开发中心患者，不能视为全体留院测试。数据需申请，代码、权重、种子及框指标区间未知。与 [F5] 有相同医院、病种和部分重合的取材时段，未确认或排除样本重叠。

[F7，2026-06-03，§3.2、表4、6、13–16](https://www.frontiersin.org/journals/medicine/articles/10.3389/fmed.2026.1787948/full#T13) 称为 external validation，按以下疑点单列。主方案为 ResNet-18 与 MobileNetV3 的 boosting 集成，预训练出处、外测前是否锁定全部步骤及公开训练代码、权重均未核清。

| 方向 | 原报 | 复核和处理 |
|---|---|---|
| MLL 训练→同库留出 | 21 类准确率、宏 F1、加权 F1 均 0.96，软投票准确率 0.94 | §3.2 说 171,374 张先按图留 20% 原图再增强训练，约应 34,275 张测试图，表4 的支持数却为 84,000。不能据此认定无增强副本污染，也不能据冲突断定存在泄漏。 |
| MLL→浙江 BMCD-FGCD | 表14 软投票与 boosting 准确率均 0.93。表13 声称宏 F1 0.93 | 先称 73,877/18,458 训练测试，又列 92,305 张。映射 7 类直接、10 类合并、4 类缺失，其中 NIF 支持数为零。按表13 余下 16 个显示值重算 14.65/16=0.915625，常规两位小数舍入不足以解释 0.93。 |
| MLL 骨髓→Bodzás 外周血 | 9 类中两种原始细胞合并成一类，余 8 类，表15–16 boosting 准确率和宏 F1 均报 1.00，其他集成准确率 0.99 | 表16 报原始细胞约 4,300，而 [F13 原库 Data Records](https://www.nature.com/articles/s41597-023-02378-7.pdf#page=4) 有 5,091 个。表16 杆状核与有核红细胞约 1,800+1,227，原库按 16,027−10,426−5,091 仅余 510。缺可审计映射，不据此排名。 |

[F13，2023，Methods、Technical Validation](https://www.nature.com/articles/s41597-023-02378-7.pdf#page=3) 的 78 人、81 张外周血片、12,986 张视野、16,027 张 1200×1200 手工单细胞裁图分属不同层级。含 AML、ALL 及无白血病样本。作者所称 CNN detector 实际把裁图降至 64×64 后九分类，Xavier 初始化，随机训练/测试 40/60，准确率 94.49%，无患者隔离证明。可取得 [Figshare v1](https://doi.org/10.6084/m9.figshare.c.6612970.v1) 和标注工具。该结果与 [F7] 并非同一标签集。

## 邻近领域与通用评测依据

这些资料仅限定哪些指标可以比较，未加入血细胞成绩、技术采用比例或分母。

| 证据 | 原始流程、对照或反例 | 本报告据此核查的条件 |
|---|---|---|
| [N1 CoNIC，图1、§2.1.2](https://pages.up.pt/~up367235/publications/journals/2024GRAHAM2024103047.pdf#page=4) | H&E 结肠组织核。五中心训练，允许在一个外部中心做预提交，正式隐藏终测有 13 个中心。核 IoU >0.5 一一配对，按类跨图累计 TP/FP/FN 和重叠再平均为 mPQ+。计数在 256² 图中央 224²。 | 中心数量不直接代表未用过的域数。组织切片的细胞核没有涂片整细胞的边界，逐图 PQ 和汇总 PQ 不互换。 |
| [N2 UniCAS，2026-01-20，图6、Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC12866161/) | 宫颈细胞学，外部机构更换制片和扫描仪。整片无微调诊断看 AUC，区域的检测与分割用 ViTDet 结合 Mask R-CNN，方法写训练 10 万步。 | 整片诊断没有再训不能转述成每个区域任务头没有再训，异常细胞标注和 WBC 也不通用。 |
| [N3 CellSAM，2025-12-08，图1、扩展图4–5、Methods](https://www.nature.com/articles/s41592-025-02879-w.pdf) | 十个来源训练，源掩膜转框教 CellFinder。推理以单图框置信度做动态门限并自动提示 SAM。留出 LIVECell 另报 few-shot，样本先有质量筛选。掩膜 IoU ≥0.5，遗漏和多余实例均计入 F1。 | 活细胞相差像与染色涂片不同。固定的逐图算法可以是直接推理。估计 B 全批均值或用真值挑掩膜则另列。 |
| [N4 显微基准，2026-07-02，图4、表5、附表 A1–A2](https://pmc.ncbi.nlm.nih.gov/articles/PMC13412841/pdf/) | DSB18、Aureus、T-cell 联训 YOLOv8n 自动提示 SAM-B，调掩膜解码器。外部乳癌荧光核与流动腔明场目标，作者明确声明目标帧未入预训练或微调。表5 的 YOLO-SAM 与 CellSAM 在两域次序相反。 | 采用 .50 至 .90 的阈值均值，不套 .95 的标签。作者的排除声明与第三方权重的逐图审计仍有差距。 |
| [G1 DomainBed，§3.1](https://arxiv.org/pdf/2007.01434#page=4) ｜ [官方选模定义](https://github.com/facebookresearch/DomainBed#model-selection-criteria) | 分为源验证、轮流留一训练域验证、使用目标域验证的 oracle。受控条件普通 ERM 有竞争力。 | 以 B 验证集选早停已经引入目标标签，以 B 测试标签再选更会污染最终评价。[C7] §4 从 10 次中按 LISC 测试准确率最接近均值选 74.31% 的模型，表3 仅作事后错例分析。 |
| [G4 单源基准，2026-08-14，§4.2](https://link.springer.com/article/10.1007/s11263-026-02985-y) | 按源验证准确率选检查点，分报外域正确率和域差，重复三次。部分目标另有类别聚合。 | 若换了标签映射、输入条件或指标，落差只按重新对齐的留出集算。目标上最高一行是描述性事后排序。 |
| [G2 DINOv2，§3、附 A.3、B.3](https://arxiv.org/pdf/2304.07193#page=29) | LVD-142M 对其评测集有相似图去重。冻结线性探针仍训练、搜索学习率和特征组合，并用验证分数。 | 没有更新编码器不能推出没看 B。未点名的未来数据集、别名和派生图不因去重声明自动获得排除证明。 |
| [G3 SAM，§6.1、图7](https://openaccess.thecvf.com/content/ICCV2023/papers/Kirillov_Segment_Anything_ICCV_2023_paper.pdf) ｜ [附 E.1、E.4、表7](https://openaccess.thecvf.com/content/ICCV2023/supplemental/Kirillov_Segment_Anything_ICCV_2023_supplemental.pdf) | 单点默认取真值轮廓内部距离最大处。额外 oracle 在多个掩膜中按真值取最佳。实例测试可由充分监督的 ViTDet-H 出框，SAM 的掩膜 AP 仍落后于 ViTDet。 | 自动提示仍需查提示器训练集。真值框、真值中心、人工点击、自动框和自动网格分开。完全免源训练、开放词汇和新类别属于另一条轴。 |

## 证据的适用范围、反例和检索缺口

| 问题 | 能从原表支持到哪里 | 还无法回答什么 |
|---|---|---|
| 反复采用的理由 | 〔述〕WBCBench 方案为长尾引入表征核验或重平衡 [F2–F4]，NCA 减少标注需求 [D1]，UNet 变体处理弱边界 [S2]，交互点便于分开细胞 [S10]。〔表〕多项不同团队的研究把 DinoBloom 当作主干或基线 [C2,C3,C6,F11,F12,D1]，YOLO 多队共用 [D9]。 | 未取得按同一抽样框逐年重编码的全体论文。无法估计总体 FM 采用率、跨库直测率及直测中的 FM 占比。不能以参数或引用量代替。 |
| 分类 | [C6] 有同探针异权重和反向排序，[C2] 两个目标支持领域表征，[C1] 两个目标支持常规 CNN，[F9] 融合的集内准确率差区间跨零。 | 尚无覆盖这些目标、证实所有上游未见且架构、分辨率、调参预算完全相同的独立复核。RBC 形态跨来源不等于独立 B，血小板单体亚型更缺证据。 |
| 检测 | [D1] 在明确点距规则下有实际跨库矩阵，含从头与传统方法。[D2–D4,D10] 补框级成绩。[D8] 同视野重拍时计数误差可升高。 | 缺两独立外周血库同分型、多种子、源端锁模且 FM 与强非 FM 只换初始化的框 AP。MP-IDB 结果不能替代正常三类。 |
| 分割 | [S4] 同流程外部漏检影响很大，[S2] 换目标可反转。[S3,S5] 提供相对正面信号，[C3] 统一训练并未处处领先。 | [S3,S4,S13] 需还原实际测试掩膜与成员索引、提示和聚合。[S11] 只用 SAM 制标。未核得血小板、染色红细胞或骨髓拥挤视野全流程未见的强 FM 配对结果。 |
| 全流程未见 | 最明确的无外部预训练子集为 [D1] 源端校准的 Blob 与随机初始化 Faster 点定位，按作者公开流程成立。[C2] 从头 DenseNet 也无预训练，但裁图来源链未完整核清。 | 无一项可声明经本报告逐图证明所有上游零接触。对 [C2] 四目标可按领域训练清单分层，对 [C6] 不能忽略 MLL23、Matek、Raabin 既往接触。 |
| 没有源任务训练或开放类别 | [G3,S10,S15] 展示不同提示条件，[C6,F3] 图文模型多数取图像特征再拟合源头。 | 未核到同类同图、固定文本及阈值、完全无源任务监督的三任务跨库对照。不得由此声称没有这种工作。 |

**尚未覆盖。** 本次为定向证据审计，未穷尽所有付费附录、非英文数据库、撤稿库、每篇论文的全部引用者或每个仓库的历史提交。作者摘要、作者稿和正式版本冲突按正文所标的版本取数。复核仅用公开文献与代码，未重跑模型、下载全库做哈希或从原始预测复算统计检验。可供续查的检索串仅为检索记录，未推定命中结果。

- 分类补缺可用 `"LISC" "trained" "Raabin-WBC" "source-only" classification`、`"giant platelet" "external cohort" single platelet classification blood film`、`"RedDino" "held-out" erythrocyte morphology source-only calibration`。
- 检测补缺可用 `"BCDD" "BCCD" transfer "without retraining" mAP`、`"platelet" "external validation" "blood film" bounding boxes single source`。
- 分割补缺可用 `"Raabin-WBC" "11200" masks annotation correspondence`、`"BBBC041Seg" "Uni-Hema" held out annotations`、`"SegPC" "external test" cross-laboratory average precision`。
- 暴露审计补缺可用 `"DinoBloom" "LabAnonymous" MLL23 train manifest`、`"Uni-Hema" "Bio-Net" split supplementary JSON`、`"DINOv2" evaluation overlap derived crops image retrieval`。

## 论文记录

58 条。按 F、C、D、S、G、N 分组。每项仅一块，编号位于 relevance。无可核信息用 unknown。官方数据卡、赛会榜单、编辑声明及仓库按所在正文列示，不额外计作论文。

### [F1] Classification of white blood cells (leucocytes) from blood smear imagery using machine and deep learning models: A global scoping review

```paper
title: Classification of white blood cells (leucocytes) from blood smear imagery using machine and deep learning models: A global scoping review
year: 2024
venue: PLOS ONE
venue_type: journal
url: https://pmc.ncbi.nlm.nih.gov/articles/PMC11182552/
doi: 10.1371/journal.pone.0292026
arxiv: unknown
code: unknown
track: field
relevance: [F1] 历史 CNN 使用报告，有编辑关注声明。
paper_category: med-domain
problem_and_setting: 白细胞相关算法范围综述，不是统一重评。
data_and_splits: 2006-01 至 2023-05 英文，原报 136 项，检索 Google Scholar、Web of Science、Scopus。
method_summary: 按模型、数据与论文结果归类。
practice: CNN、传统机器学习和混合特征并见，未统一输入或划分。
counterevidence: 表8 可见检测器，涉及成像流式。2026-07-07 编辑声明 https://doi.org/10.1371/journal.pone.0353227 指出引文问题。
key_findings: 摘要原报 74/136（54.4%）含 CNN，只作历史旁证。
read_depth: full-text
evidence_loc: 摘要、§2–3、图6、表8–9，另核编辑声明全文。
limitations: 无法从模型名称反推具体权重和独立外测。未逐篇重审所引文献。
```

### [F2] WBCBench 2026: A Challenge for Robust White Blood Cell Classification Under Class Imbalance

```paper
title: WBCBench 2026: A Challenge for Robust White Blood Cell Classification Under Class Imbalance
year: 2026
venue: IEEE International Symposium on Biomedical Imaging (ISBI), challenge paper
venue_type: conference-main
url: https://arxiv.org/pdf/2604.10797
doi: 10.1109/ISBI61048.2026.11515899
arxiv: 2604.10797
code: https://xudong-ma.github.io/WBCBench2026-Robust-White-Blood-Cell-Classification/ 及 https://huggingface.co/datasets/Xin-Tian/wbcbench2026 的 Participant code，比赛权重未核齐
track: field
relevance: [F2] 组织者汇总比赛、规则和五支队方案。
paper_category: med-domain
problem_and_setting: 外周血白细胞 13 类同院留出，训练标签可用，隐藏测试含合成扰动。
data_and_splits: 原始 55,012 张，phase2_test 16,477 张。2026-10 数据卡更正为 493 片、至少 24 人跨划分，删 10 个测试样本，修订 257 个标签。
method_summary: 统一主指标宏 F1，另报平衡准确率。可用额外数据及多模型。
practice: 长尾类别等权。设 ImageNet 初始化 ResNet-50 及 Swin-Tiny 作基线。
counterevidence: §5.1 第一名用未标注测试图自训练。表4 稀有 PLY 仅两张。
key_findings: 表3 第一名 FDVTS WBC 宏 F1 0.777，平衡准确率 0.753。以 §5.1 五份方案重数 FM 4/5，官方比赛无独立库。
read_depth: full-text
evidence_loc: 作者稿 §3–5、表1–4。发布版见数据卡 Cases, not patients 及 Changes since the challenge。
limitations: 不能把挑战赛审查子样本外推到 101 队，赛后标签版不可混排。
```

### [F3] Synergizing Deep Learning and Biological Heuristics for Extreme Long-Tail White Blood Cell Classification

```paper
title: Synergizing Deep Learning and Biological Heuristics for Extreme Long-Tail White Blood Cell Classification
year: 2026
venue: IEEE International Symposium on Biomedical Imaging (ISBI), challenge paper
venue_type: conference-main
url: https://arxiv.org/pdf/2603.16249
doi: 10.1109/ISBI61048.2026.11515386
arxiv: 2603.16249
code: https://github.com/trongduc-nguyen/WBCBench2026 及 https://huggingface.co/google/medsiglip-448 ，未核齐提交权重
track: field
relevance: [F3] 医学图文预训练特征在集内分类的分步增量。
paper_category: med-algo
problem_and_setting: WBCBench 标签训练，图像嵌入另训有监督投影头，私榜测试。
data_and_splits: 原赛同院 13 类，Swin 五折按标签分层，代码未见按患者分折。
method_summary: Swin-Small、Pix2Pix、MedSigLIP-448 预提取表征及 PC、PLY 形态筛选。
practice: 为区分罕见类追加表征与形态核验，表2 逐步比较。
counterevidence: §3 称 Swin-T，训练与提交代码均指定 swin_small_patch4_window7_224.ms_in22k_ft_in1k。
key_findings: 表2 宏 F1 0.66585→0.71528→0.77139，内部五折 0.7355±0.0237 不含语义分支。
read_depth: full-text+code
evidence_loc: §2–3、算法1、表1–2。train_swin.py、generate_embedding.py、submit.py。
limitations: 种子配置 1，阈值和参数文件如何选定未尽知。未做独立跨库。
```

### [F4] Robust White Blood Cell Classification with Stain-Normalized Decoupled Learning and Ensembling

```paper
title: Robust White Blood Cell Classification with Stain-Normalized Decoupled Learning and Ensembling
year: 2026
venue: IEEE International Symposium on Biomedical Imaging (ISBI), challenge paper
venue_type: conference-main
url: https://arxiv.org/html/2603.01976v1
doi: 10.1109/ISBI61048.2026.11515472
arxiv: 2603.01976
code: https://github.com/luulecmg/WBCBench2026 ，最终权重可得性 unknown
track: field
relevance: [F4] 比赛中采用常规监督预训练的强对照。
paper_category: med-algo
problem_and_setting: WBCBench 13 类，先全量训练再冻结特征重训分类头。
data_and_splits: 作者留出 20% 并对其余数据五折，官方榜分另见 F2。患者隔离未证。
method_summary: Macenko 标准化，224×224，ImageNet ResNet-50、152、Swin，重平衡与测试时增强。
practice: 应对染色与长尾，表1 有单支、重平衡及集成对照。
counterevidence: 表1 Swin 解耦后平衡准确率升、宏 F1 降。提交仓库说明用两个 ResNet。
key_findings: 三模型集成自留测试宏 F1 74.2±1.0%，官方双模型宏 F1 0.708，分数不混用。
read_depth: full-text
evidence_loc: 作者稿 §2.1–3.2、表1，另核仓库 README 的推理说明。
limitations: 标准化参考模板来源和独立种子数未知。同库模拟域偏移。
```

### [F5] VFM-SSL-BMADCC-Framework: vision foundation model and self-supervised learning based automated framework for differential cell counts on whole-slide bone marrow aspirate smears

```paper
title: VFM-SSL-BMADCC-Framework: vision foundation model and self-supervised learning based automated framework for differential cell counts on whole-slide bone marrow aspirate smears
year: 2025
venue: Frontiers in Medicine
venue_type: journal
url: https://www.frontiersin.org/journals/medicine/articles/10.3389/fmed.2025.1624683/full
doi: 10.3389/fmed.2025.1624683
arxiv: unknown
code: unknown
track: protocol
relevance: [F5] 骨髓外院分类计数及内部分割转框召回。
paper_category: med-algo
problem_and_setting: 同院微调 SAM 解码器并训练 MAE 分类器，西南医院仅对照每片比例。
data_and_splits: 院内 40 片开发及另 13 片测试，外院 5 片 DLBCL。细胞分支按图划分，未证实患者独立。
method_summary: 区域筛选，SAM ViT-H 源真值中心点训练，SegEvery 自动推理，MAE 22 类取 16 类计数。
practice: 作者旨在省标注。表3 比较原 SAM、检测网络与微调 SAM。
counterevidence: §3.3 以外接框算召回，讨论承认多分红细胞。§2.2.4 骨干规格自相冲突。
key_findings: 表3 微调 SAM 框 Recall75 99.01%，原 SAM 98.37%，Faster R-CNN 93.35%。表4 MAE 准确率 77.92%。图7 外院平均相关约 0.73。
read_depth: full-text
evidence_loc: §2.2.3–2.4、表3–4、图4–7、讨论及数据声明。
limitations: 外院无逐细胞检测、分类或掩膜评价，完整规则锁定和预训练接触未知。
```

### [F6] DeepHeme, a high-performance, generalizable deep ensemble for bone marrow morphometry and hematologic diagnosis

```paper
title: DeepHeme, a high-performance, generalizable deep ensemble for bone marrow morphometry and hematologic diagnosis
year: 2025
venue: Science Translational Medicine
venue_type: journal
url: https://www.science.org/doi/10.1126/scitranslmed.adq2162
doi: 10.1126/scitranslmed.adq2162
arxiv: unknown
code: https://github.com/GoldgofLab/DeepHeme 及 https://doi.org/10.5281/zenodo.15481744 ，演示 https://hemepath.ai/deepheme.html ，完整权重 unknown
track: protocol
relevance: [F6] 固定模型骨髓跨医院直测，正常队列被混合队列完整包含。
paper_category: med-domain
problem_and_setting: UCSF 正常骨髓 23 类专家裁图训练、验证和早停，MSK 标签只用作评价。
data_and_splits: UCSF 40 人开发、10 人留出。MSK 正常 10 人 2,694 图，混合 655 人 11,076 图含前者，另加 645 片。
method_summary: 96×96 中心裁图、ImageNet 初始化 ResNeXt-50，50 轮分五个周期按源验证表现取快照，平均概率。开发集五折。
practice: 作者为降低集成训练成本采用快照，图3 比较三种投票和多个骨干。
counterevidence: 图2C 混合人群外测下降更多，嗜碱粒细胞尤甚。扫描仪、染色、疾病谱共同变化。
key_findings: 正式版图2B–C 平均 F1 从 UCSF 0.92 到 MSK 正常 0.89、混合 0.84。UCSF 独立训练单模型 0.89。
read_depth: full-text
evidence_loc: 刊印全文 https://www.researchgate.net/publication/392611802_DeepHeme_a_high-performance_generalizable_deep_ensemble_for_bone_marrow_morphometry_and_hematologic_diagnosis 图2–3、结果及方法 Image library annotation、Snapshot ensemble、Neural network structure, training, and testing。旧版 https://pmc.ncbi.nlm.nih.gov/articles/PMC9979993/ 表2及图3b。
limitations: 快照和折数均非随机种子数，无同协议 FM 比较。预印本结果未套用到正式版。
```

### [F7] Automated bone marrow cell classification using ensemble learning: performance, generalization, and clinical interpretability

```paper
title: Automated bone marrow cell classification using ensemble learning: performance, generalization, and clinical interpretability
year: 2026
venue: Frontiers in Medicine
venue_type: journal
url: https://www.frontiersin.org/journals/medicine/articles/10.3389/fmed.2026.1787948/full
doi: 10.3389/fmed.2026.1787948
arxiv: unknown
code: unknown
track: protocol
relevance: [F7] 原称外部验证，标签、分母与锁定程序待核。
paper_category: med-algo
problem_and_setting: MLL 21 类分类，另评 BMCD-FGCD、Bodzás。预训练权重与目标决策链不清。
data_and_splits: 图级 80/20，无患者标识。§3.2 所报原图 171,374 的 20% 与表4 支持数 84,000 不符。
method_summary: 比较 ResNet18 与 MobileNetV3 的投票、bagging、boosting、stacking。
practice: 作者强调轻量互补与解释性，做了不同集成对比。
counterevidence: 表13 有值 16 类 F1 算术均值 0.915625 与报告 0.93 不符。表16 数量与 Bodzás 原文不合。
key_findings: 表4 boosting 集内准确率、宏 F1 和加权 F1 为 0.96。表14、15 所报准确率 0.93、1.00 仅作待查。
read_depth: full-text
evidence_loc: §3.1–3.3、§5.1–5.2、表4、6、13–16。
limitations: 未证实目标从未参与选模或训练，不能判定污染，也不能按严格直测排名。
```

### [F8] Development and multicenter validation of an AI-driven detection system for DLBCL cells in bone marrow smears

```paper
title: Development and multicenter validation of an AI-driven detection system for DLBCL cells in bone marrow smears
year: 2026
venue: Scientific Reports
venue_type: journal
url: https://www.nature.com/articles/s41598-026-59908-7
doi: 10.1038/s41598-026-59908-7
arxiv: unknown
code: unknown
track: protocol
relevance: [F8] 骨髓有核细胞框检测与患者级外院诊断须区分。
paper_category: med-algo
problem_and_setting: 重庆大学附属肿瘤医院 40 人开发，按验证框指标综合选择，四院患者浸润判断另估阈值。
data_and_splits: 单院 643 个 1600×1600 区域随机 8∶2，患者隔离未知，四院另 77 人含原中心。
method_summary: 100× 油镜，MobileNetV2 选区，YOLOv8 检 DLBCL 和其他有核细胞。
practice: 作者比较六种检测器与五种选区方法，目标为快速搜寻异常细胞。
counterevidence: 表2 在刊稿中 YOLOv5 的两类 mAP50 略高，正文综合择 YOLOv8。
key_findings: 表2 YOLOv5 对 YOLOv8 的 mAP50 为 0.937 对 0.934，分类准确率 0.740 对 0.890。77 例用于估计 2.12% 浸润阈值。
read_depth: full-text
evidence_loc: 方法、结果、https://www.nature.com/articles/s41598-026-59908-7_reference.pdf 在刊稿表2、图2及表3。
limitations: 未提供按外院分开的细胞框分数。数据需申请，权重和匹配细则未知。
```

### [F9] Attention-guided fusion of swin transformer and DINOv2 features for peripheral blood cell classification across eight classes

```paper
title: Attention-guided fusion of swin transformer and DINOv2 features for peripheral blood cell classification across eight classes
year: 2026
venue: Discover Artificial Intelligence
venue_type: journal
url: https://link.springer.com/article/10.1007/s44163-026-01211-5
doi: 10.1007/s44163-026-01211-5
arxiv: unknown
code: unknown
track: field
relevance: [F9] 八类细胞内测，FM 加入后相对 Swin 的差异不确定。
paper_category: med-algo
problem_and_setting: Kaggle 单图分类，五种成熟白细胞、幼红细胞、未成熟粒细胞、血小板。
data_and_splits: 中心裁图 224×224，先筛近重复再图级分层五折。未核清原始患者和裁图算法。
method_summary: Swin 与预训练 DINOv2 表征拼接后通道注意力加权。
practice: 整合局部与全局信息。五折复用分割，比较单分支、ViT、Inception-ResNet-v2。
counterevidence: 表5 较 Swin 准确率差 +0.34 点，95% CI [−0.08, 0.76]，Holm p=0.0944。
key_findings: 表4 融合、Swin、DINOv2 的五折平均验证准确率 98.61%、98.27%、97.96%，宏 F1 为 98.46%、97.96%、97.24%。
read_depth: full-text
evidence_loc: §3.1–3.6、结果表4–5、局限与数据声明。
limitations: 五折不等于独立种子。未测独立目标，DINOv2 权重版本、冻结范围未核清。
```

### [F10] Decoupling detection and classification to improve morphological phenotype analysis of sickle red blood cells in full-scope microscopy

```paper
title: Decoupling detection and classification to improve morphological phenotype analysis of sickle red blood cells in full-scope microscopy
year: 2026
venue: Biomedical Signal Processing and Control, online article 111353 (January 2027 issue)
venue_type: journal
url: https://www.sciencedirect.com/science/article/pii/S1746809426019075
doi: 10.1016/j.bspc.2026.111353
arxiv: unknown
code: unknown
track: field
relevance: [F10] 常氧离体镰状细胞病红细胞显微成像，分开审计框检出与匹配后分类。
paper_category: med-algo
problem_and_setting: 先检测再自动裁图，五类含镰形、网织等，用原始标签建检测器，人工质控裁图训练分类器。
data_and_splits: 8 人两医院 497 幅视野 397/100。63× 油镜 1920×1080，未证患者或院级隔离。
method_summary: 比较多个 YOLO、DETR 变体，YOLO26n 后接五折 DenseNet121。
practice: 为减少稀有类混淆而分开定位和分类，表7 固定同组匹配框。
counterevidence: 表6 计 361 个漏检，表7 分类仅用 6,303 个匹配框。表4、6 的真值框数不同。
key_findings: 表6 IoU 0.5 框 F1 0.9661。表7 内置头与独立分类器宏 F1 0.7696 对 0.9371，加权 F1 0.8903 对 0.9708。
read_depth: full-text
evidence_loc: 2026-04-06 公开稿 https://pmc.ncbi.nlm.nih.gov/articles/PMC13081915/ 方法、结果、表1、4、6、7与局限的索引全文片段，正式版仅摘要和卷期。
limitations: 密度分离离体成像，不能当常规血片外测。逐框冲突处理、权重和分辨率对齐未全核。
```

### [F11] Multi-Stage Fine-Tuning of Pathology Foundation Models with Head-Diverse Ensembling for White Blood Cell Classification

```paper
title: Multi-Stage Fine-Tuning of Pathology Foundation Models with Head-Diverse Ensembling for White Blood Cell Classification
year: 2026
venue: IEEE International Symposium on Biomedical Imaging (ISBI), challenge paper
venue_type: conference-main
url: https://arxiv.org/html/2603.20383v1
doi: 10.1109/ISBI61048.2026.11515495
arxiv: 2603.20383
code: https://github.com/Antony-gitau/msfit 及 https://huggingface.co/AntonyG/msfit-dinobloom-v4-mlp-s3
track: field
relevance: [F11] 同赛验证与隐藏测试排名反转，非跨院。
paper_category: med-algo
problem_and_setting: 同一 WBCBench 分组，带标签全量微调并结合冻结后的新任务头。
data_and_splits: 原赛 55,012 张，官方验证与测试。作者以 384×384 标准化，八视图逐图增强。
method_summary: DinoBloom-B 86M 多阶段微调，MLP 主预测加两个头一致时有限覆写。
practice: 针对形态相近的类别，比较多种头与更广集成。
counterevidence: 讨论指出没有等预算一次微调对照。九模型验证最佳，私榜反落后。
key_findings: 图4 和讨论报宏 F1，多头验证 0.7217、测试 0.67658，九模型验证 0.7400、测试 0.67285。
read_depth: full-text+code
evidence_loc: §2–4、图4、仓库 README 及 reproduce_best_submission.sh。
limitations: 复现脚本默认种子 42，未核实独立重复数。多次榜单比较不可认定完全无测试反馈。
```

### [F12] Ensemble of Small Classifiers For Imbalanced White Blood Cell Classification

```paper
title: Ensemble of Small Classifiers For Imbalanced White Blood Cell Classification
year: 2026
venue: IEEE International Symposium on Biomedical Imaging (ISBI), challenge paper
venue_type: conference-main
url: https://arxiv.org/html/2603.20856v1
doi: 10.1109/ISBI61048.2026.11515933
arxiv: 2603.20856
code: https://gitlab.com/siddharthsrivastava/wbc-bench-2026 分支 isbi-final，权重 unknown
track: field
relevance: [F12] 同库加外部训练数据与多模型比较。
paper_category: med-algo
problem_and_setting: WBCBench 13 类，同库训练与验证合并，另加外部数据再测原榜。
data_and_splits: 分层三折，在扩展版引入 Acevedo、Blood_dataset、CellWiki。
method_summary: SwinV2-Tiny、DinoBloom-Small、ConvNeXt V2 Tiny 各三折全量微调。
practice: 为长尾补样本，同时比较不扩充训练与逐图增强。
counterevidence: §2.1 额外样本分项数与总数不合。表1 折外宏 F1 和平衡准确率选出的单架构不同。
key_findings: 表1 测试时增强，未扩充下折外 ConvNeXt 与 DinoBloom 宏 F1 0.7557 对 0.7323，平衡准确率 0.7688 对 0.8166。
read_depth: full-text
evidence_loc: 作者稿 §2–4、图3、表1。
limitations: 折外分数不代表测试分数，缺单架构私榜结果。接触其他库做训练，不属于换库直测。
```

### [F13] A high-resolution large-scale dataset of pathological and normal white blood cells

```paper
title: A high-resolution large-scale dataset of pathological and normal white blood cells
year: 2023
venue: Scientific Data
venue_type: journal
url: https://www.nature.com/articles/s41597-023-02378-7
doi: 10.1038/s41597-023-02378-7
arxiv: unknown
code: https://github.com/AlexandraBodzas/Supporting-Material-for-Blood-Cells-Dataset 标注工具，分类器权重 unknown
track: field
relevance: [F13] 核查 F7 的外部数据来源、标签与样本数。
paper_category: med-domain
problem_and_setting: 九类手工中心裁图，不输出位置。包含髓母、淋巴母、杆状与分叶核中性粒细胞、有核红细胞等。
data_and_splits: 78 人、81 张血片、12,986 个视野、16,027 张裁图。图级随机训练测试 40/60，患者独立性未知。
method_summary: 1200×1200 裁图降采样至 64×64，Xavier 初始化 CNN，人工核查错误。
practice: 以技术验证核查标签。分类器虽称 detector，但输出九类。
counterevidence: Data Records 原始细胞为 5,091，不能无解释地对应 F7 估计约 4,300。
key_findings: Technical Validation 报本库准确率 94.49%，人工审查 530 个错分样本。
read_depth: full-text
evidence_loc: 原文 Methods、Data Records、Technical Validation、图3、Code availability，数据 https://doi.org/10.6084/m9.figshare.c.6612970.v1 。
limitations: 无跨库实验。增强副本与患者的跨划分关系未核清。
```

### [C1] Evaluating Cross-Domain Transfer and Adaptation-Free External Generalization of Retinal- and ImageNet-Pretrained Models for White Blood Cell Classification

```paper
title: Evaluating Cross-Domain Transfer and Adaptation-Free External Generalization of Retinal- and ImageNet-Pretrained Models for White Blood Cell Classification
year: 2026
venue: Applied Sciences
venue_type: journal
url: https://www.mdpi.com/2076-3417/16/23/11876
doi: 10.3390/app162311876
arxiv: unknown
code: https://github.com/sara-altun/WBC-Transfer-Evaluation/releases/tag/v1.1 代码与预测说明，完整最终权重 unknown
track: protocol
relevance: [C1] 检验异医学领域 FM 迁移与两种 ImageNet CNN。
paper_category: med-domain
problem_and_setting: WBCBench 13 类，锁模外测五种正常白细胞，源验证选宏 F1。
data_and_splits: Phase 2 血片级，退化图成对，发布版有跨分区同人。PBC 10298、Raabin Train+TestA 14514，哈希未见直接重复。
method_summary: 224²，全部微调，锁定五输出，另以分叶加杆状复算。
practice: 按类等权对抗大类支配。设同口径源子集和重抽。
counterevidence: §3.2 RETFound 在 Raabin 把大量嗜酸、单核归淋巴。§3.1 细胞和按片重抽结论强度不同。
key_findings: 表4 源宏 F1 ResNet 0.6466 居首。图2 PBC/Raabin 上 ConvNeXt 0.9650/0.7076，RETFound 0.8734/0.4408。
read_depth: full-text
evidence_loc: §§2.1–2.6、3.1–3.5，表1–7、图2、发行说明 v1.1
limitations: 3 个种子，目标区间按图条件化。结构、优化和权重同时变。未核实最终权重包。
```

### [C2] A Novel Harmonization-Aware Framework for Cross-Center Blast Detection in Peripheral Blood Leukocyte Classification

```paper
title: A Novel Harmonization-Aware Framework for Cross-Center Blast Detection in Peripheral Blood Leukocyte Classification
year: 2026
venue: Diagnostics
venue_type: journal
url: https://www.mdpi.com/2075-4418/16/24/4187
doi: 10.3390/diagnostics16244187
arxiv: unknown
code: unknown
track: protocol
relevance: [C2] 裁图分类、源标签冲突、重拍和跨库名次。
paper_category: med-domain
problem_and_setting: 单源 KU 和八库轮流留出，另八源对有标注的 LeukemiaAttri。适应分支单列。
data_and_splits: KU 等八源，五个可测目标，MLL23 上游接触，KU 有无 ID 图。另 47 位白血病患者四采集。
method_summary: DinoBloom-B、DINOv2-B 线性探针和微调，DenseNet 从头。224²，末轮。
practice: 按共有类别做核心宏 F1，另算原始细胞召回。核查删类与训练池。
counterevidence: 图2 余七库→KU 原始细胞召回 0.123，单源 Matek 0.942。§4.9 换设备后删类效果可反转。
key_findings: 表2 两目标 DinoBloom-B 探针 0.78/0.47 对 DINOv2-B 0.36/0.30。表3 五域核心八类宏 F1 0.684–0.927。
read_depth: full-text
evidence_loc: §§3.2–3.11、4.1–4.3、4.9，表1–3、图1–3，数据声明
limitations: 代码需索取，补表 S13 以正文交叉核实，未取得全部样本清单。探索性改动与主分析分列。
```

### [C3] Uni-Hema: Unified Model for Digital Hematopathology

```paper
title: Uni-Hema: Unified Model for Digital Hematopathology
year: 2026
venue: CVPR
venue_type: conference-main
url: https://openaccess.thecvf.com/content/CVPR2026/papers/Rehman_Uni-Hema_Unified_Model_for_Digital_Hematopathology_CVPR_2026_paper.pdf
doi: unknown
arxiv: 2511.13889
code: https://github.com/intelligentMachines-ITU/Uni-Hema 权重完整性 unknown
track: field
relevance: [C3] 统一模型覆盖三任务，unseen 解释存疑。
paper_category: med-algo
problem_and_setting: 46 库联合训练、多阶段微调。检测和语义分割按任务提示。分类有监督线性头代码。
data_and_splits: 训练资源总列与表2 目标名相交。未见可核的逐阶段排除清单。
method_summary: ResNet-50、DINO-DETR 与 T5-base，多任务查询、掩膜和单细胞特征，图文数据部分合成。
practice: 作者希望共享表征并降低逐库重训需求，表1 比各任务独训。
counterevidence: 表1 BCCD mAP50 不及 DINO，分割平均不及 TransNetR。表2 没有检测和分割同协议对照。
key_findings: 表2 作者称未见 Bio-Net 54.7、Malaria 78.5 mAP50，BBBC041Seg Dice 86.2，不作独立外测排名。
read_depth: full-text+code
evidence_loc: §§4.1–4.3、表1–2，README、uni_hema_Scc.py 的 train_json、clf.fit 和两种 f1_score
limitations: 无法由默认脚本确定每行实际分类平均方式。DINO-DETR 名称不证明自监督预训练。
```

### [C4] DinoBloom: A Foundation Model for Generalizable Cell Embeddings in Hematology

```paper
title: DinoBloom: A Foundation Model for Generalizable Cell Embeddings in Hematology
year: 2024
venue: MICCAI
venue_type: conference-main
url: https://papers.miccai.org/miccai-2024/paper/3584_paper.pdf
doi: 10.1007/978-3-031-72390-2_49
arxiv: 2404.05022
code: https://github.com/marrlab/DinoBloom 及 https://huggingface.co/MarrLab/DinoBloom
track: field
relevance: [C4] 白细胞、骨髓细胞表征和预训练暴露核查。
paper_category: med-algo
problem_and_setting: 领域自监督留出 Acevedo，评估 KNN 与线性头，另做 AML 病人亚型。
data_and_splits: 13 库汇集，含 Raabin 训练部分、Matek、INT 等。BMC、Hehr 划分 80/20。
method_summary: 在 DINOv2 权重上以血细胞继续训练，去局部裁图损失，训练 S 至 G。
practice: 利用冻结表征应对标注需求，对比 ImageNet、通用和病理预训练。
counterevidence: §3 近邻和线性分类器有监督。图3 的 PCA 可视化不等于像素分割准确率。
key_findings: 表2 Acevedo G 线性加权 F1 91.8，平衡准确率 86.6。表3 BMC S 线性平衡准确率 71.4。
read_depth: full-text
evidence_loc: 图1和3、表1–3、§§2–4、作者 README 数据清单及权重卡
limitations: Acevedo 类别口径和探针划分无法完整复原。未证实源分类器直接跨库。
```

### [C5] A large dataset of white blood cells containing cell locations and types, along with segmented nuclei and cytoplasm

```paper
title: A large dataset of white blood cells containing cell locations and types, along with segmented nuclei and cytoplasm
year: 2022
venue: Scientific Reports
venue_type: journal
url: https://www.nature.com/articles/s41598-021-04426-x.pdf
doi: 10.1038/s41598-021-04426-x
arxiv: unknown
code: unknown
track: field
relevance: [C5] Raabin 标注、分区、换设备反例。
paper_category: med-domain
problem_and_setting: 大视野框、双人分类标注与精选轮廓。训练集拟合后分别测 Test-A/B。
data_and_splits: 73 张片，1145 个分割样本中 218 个嗜碱粒仅标整细胞。大图、框、单细胞、分割子集多种单位，处理了重复但仍可能残留。
method_summary: 手机显微镜采集，图方法去重，专家与工具生成轮廓。
practice: 分别测相似及不同成像条件，检验深网和特征基线。
counterevidence: 表7 Test-B 只有淋巴和中性粒双标，表3 嗜碱只给整细胞。
key_findings: 表8–9 VGG16 准确率 98.09% 与 66%，传统法 94.65% 与 90%，不能算同标签落差。
read_depth: full-text
evidence_loc: 表3、7–9，图6、9，Data cleaning 及 Ground truths
limitations: Test-B 小类缺失且失衡。目标不是另一个独立数据库。
```

### [C6] Can You Trust Frozen Hematology Foundation Models under Acquisition Shift?

```paper
title: Can You Trust Frozen Hematology Foundation Models under Acquisition Shift?
year: 2026
venue: MICCAI HemaRAI
venue_type: workshop
url: https://papers.miccai.org/miccai-2026-sat/paper/HemaRAI_001.pdf
doi: unknown
arxiv: 2608.25148
code: unknown
track: protocol
relevance: [C6] 冻结 FM 跨域排名和预训练重叠的直接对照。
paper_category: med-domain
problem_and_setting: 源端标准化和拟合逻辑回归或 1-NN，五类直测。目标重标准化和无标签选模另测。
data_and_splits: BloodMNIST@224 的 Acevedo 10298，图级分层 70/30，另有 Matek、MLL23、Raabin，DinoBloom 三目标有上游接触。
method_summary: 同一 224 分辨率比较 15 个编码器和从头 ResNet-18。CBR 重估目标统计。
practice: 用域内排名选模型是否可靠，原文按多目标、分辨率、类别先验直接查。
counterevidence: 附 A.15 线性探针 8/12 方向换冠军，A.12 适应有逐编码器负例。
key_findings: 表1 DinoBloom-L 宏 F1 0.997→Matek 0.648、MLL23 0.552、Raabin 0.385。RedDino 在后两者 0.704/0.450。
read_depth: full-text
evidence_loc: §§3–6，表1、图3，https://papers.miccai.org/miccai-2026-sat/supp/HemaRAI_001_supp.pdf A.5、A.8–16
limitations: 5 源划分种子，配对重抽按图。工作坊，未能将训练暴露、制片和设备分离。
```

### [C7] Benchmarking White Blood Cell Classification Under Domain Shift

```paper
title: Benchmarking White Blood Cell Classification Under Domain Shift
year: 2023
venue: ICASSP
venue_type: conference-main
url: https://arxiv.org/pdf/2303.01777
doi: 10.1109/ICASSP49357.2023.10097167
arxiv: 2303.01777
code: https://github.com/apple2373/wbc-benchmark 权重 unknown
track: protocol
relevance: [C7] 早期五分类基准，简单非 FM 对照。
paper_category: med-domain
problem_and_setting: Raabin Train 训练，Test-A 集内及 LISC 外测，代码末轮测试。
data_and_splits: 10175 / 4339 / 257 裁图。LISC 取二次整理版本，未按人划分验证。
method_summary: ImageNet 权重，比较 VGG、ResNet、归一化和追加模型。
practice: 作者选择五类齐全的 LISC 代替两类 Test-B，10 次种子报告区间。
counterevidence: §§3–4 已看过目标误差后再试结构，表3 按目标分数接近均值取单一模型。
key_findings: 表4 准确率 VGG16 98.75→74.44%，ResNet50 98.53→23.11%，组归一化 98.24→73.07%。
read_depth: full-text+code
evidence_loc: §§2–4、扩展版 §6.3 表4，main.py 训练后 evaluate，README Accuracy
limitations: 正文、表2与扩展表的部分 BN 数字不同。后验分析不充当独立选模。
```

### [C8] Test-Time Augmentation for Cross-Domain Leukocyte Classification via OOD Filtering and Self-Ensembling

```paper
title: Test-Time Augmentation for Cross-Domain Leukocyte Classification via OOD Filtering and Self-Ensembling
year: 2025
venue: Journal of Imaging
venue_type: journal
url: https://pmc.ncbi.nlm.nih.gov/articles/PMC12470409/pdf/
doi: 10.3390/jimaging11090295
arxiv: unknown
code: unknown
track: protocol
relevance: [C8] 推理时单图增强与目标批适应的界线，双向外测。
paper_category: med-algo
problem_and_setting: 按图分层 60/20/20，源训练五类，目标测试。
data_and_splits: Raabin 1145 子集、PBC、AML、LDWBC，未验证患者分组。
method_summary: ImageNet 预训练七骨干，14 增强，源近邻和训练距离第95百分位过滤，融合。
practice: 标准推理、普通增强和过滤增强直接对照。
counterevidence: 表1 PBC→Raabin DenseNet-121 加权 F1 60.5 降至 58.6，表4 VGG19 有负例。
key_findings: 表1 PBC→Raabin ViT 67.6，表3 反向 VGG19 58.0，均为增强后加权 F1 百分数。
read_depth: full-text
evidence_loc: §§3–4、算法1、表1–4
limitations: 近邻数初试数据及早停来源不够明确，不认证严格盲测。
```

### [C9] Improving the generalizability of white blood cell classification with few-shot domain adaptation

```paper
title: Improving the generalizability of white blood cell classification with few-shot domain adaptation
year: 2024
venue: Journal of Pathology Informatics
venue_type: journal
url: https://pmc.ncbi.nlm.nih.gov/articles/PMC11648780/pdf/
doi: 10.1016/j.jpi.2024.100405
arxiv: unknown
code: https://github.com/mc2295/WBC_Generalization 权重 unknown
track: protocol
relevance: [C9] 目标监督、转色消融和分类版 BCCD。
paper_category: med-algo
problem_and_setting: 双源 Barcelona、Munich 2019，另八库使用 0–100 标注及三折调参。
data_and_splits: 六输出，目标部分只有子集，LISC 和 Tianjin 用标注裁图。
method_summary: EfficientNet-B0、Lab 转色与微调。
practice: 模拟新中心少量标注，表5 和附 C.1 拆分头、整网、转色。
counterevidence: 附 C.1 的 LISC 和 BCCD 微调不转色更高。
key_findings: 原表5 准确率无微调 0.59，头 0.71，不转色微调 0.84，完整 0.89。
read_depth: full-text
evidence_loc: 图1、表1–5、附表 C.1、Training strategy
limitations: 域外初选数据不明，BCCD 总数与筛选后不一致。不能混入源端锁模榜。
```

### [C10] RedDino: A foundation model for red blood cell analysis

```paper
title: RedDino: A foundation model for red blood cell analysis
year: 2025
venue: MICCAI
venue_type: conference-main
url: https://papers.miccai.org/miccai-2025/paper/4083_paper.pdf
doi: 10.1007/978-3-032-04965-0_42
arxiv: 2508.08180
code: https://github.com/Snarci/RedDino
track: field
relevance: [C10] 红细胞形态表征与同库跨来源。
paper_category: med-algo
problem_and_setting: 冻结红细胞表征加浅层头，Elsafty 跨来源，Chula 与 DSE 逐库五折。
data_and_splits: 18 库 56712 底图含白细胞资料，与 DSE 有引文重叠。
method_summary: 比较单细胞和图块，DINOv2 改增强和正则。
practice: 应对标注缺乏和成像变化，表1 对照 ResNet50、DinoBloom、DINOv2。
counterevidence: 图2 源1→2 参与方法开发。表2 DSE 平衡准确率 RedDino-L 低于 DinoBloom-L。
key_findings: 表1 线性加权 F1 RedDino-L 88.5±5.5，DINOv2-L 86.0±5.6。
read_depth: full-text
evidence_loc: §§2.1–3、图1–2、表1–2、参考20、26
limitations: 四来源轮换与表注五折未对齐。不能视为四个独立外部库。
```

### [C11] A large expert-annotated single-cell peripheral blood dataset for hematological disease diagnostics

```paper
title: A large expert-annotated single-cell peripheral blood dataset for hematological disease diagnostics
year: 2025
venue: Scientific Data
venue_type: journal
url: https://www.nature.com/articles/s41597-025-06223-x
doi: 10.1038/s41597-025-06223-x
arxiv: unknown
code: unknown
track: field
relevance: [C11] MLL23 和 DinoBloom 匿名库的源头证据。
paper_category: med-domain
problem_and_setting: 专家标注单细胞数据说明，无跨库任务训练要求。
data_and_splits: 41906 采集，去重后 41621，18 类，Metafer，单中心。
method_summary: 五专家赋类，去掉重复图和发育异常细胞。
practice: 供数方列出早期用途，可交叉验证 C4 的匿名库。
counterevidence: Methods 仍有同一细胞的不同焦距或裁图。
key_findings: 背景将文献16 DinoBloom 列为此前使用者，故不能按发表先后推未见。
read_depth: full-text
evidence_loc: 背景、图1、Methods、Data Records、参考16
limitations: 没有逐图预训练索引。
```

### [C12] Reliability-Aware Morphology-Based Automated Platelet Analysis for Identification of CBC Unreliability From Peripheral Blood Smear Images

```paper
title: Reliability-Aware Morphology-Based Automated Platelet Analysis for Identification of CBC Unreliability From Peripheral Blood Smear Images
year: 2026
venue: International Journal of Biomedical Imaging
venue_type: journal
url: https://pmc.ncbi.nlm.nih.gov/articles/PMC13779185/
doi: 10.1155/ijbi/9770162
arxiv: unknown
code: unknown
track: field
relevance: [C12] 血小板形态图像分类的对象与分母边界。
paper_category: med-domain
problem_and_setting: 血片图像四分类与 CBC 可靠性，非逐个血小板的框检测。
data_and_splits: 200 张按图分层，未提供患者 ID。
method_summary: 从头训练轻型 CNN，图像 224²。
practice: 以形态图辅助可靠性评估，只留作任务边界。
counterevidence: 表5 前写 20% 测试与共 50 张不吻合。
key_findings: 四类含低生成、高破坏和聚集，排除出单细胞或外部榜。
read_depth: full-text
evidence_loc: 实验设置、表5前、表10、局限
limitations: 样本数自相矛盾，未核实独立患者外测。
```

### [D1] Exhaustive white blood cell extraction and profiling across whole-slide images of blood and bone marrow smears

```paper
title: Exhaustive white blood cell extraction and profiling across whole-slide images of blood and bone marrow smears
year: 2026
venue: medRxiv
venue_type: preprint
url: https://www.medrxiv.org/content/10.64898/2026.10.23.26366335v1.full.pdf
doi: 10.64898/2026.10.23.26366335
arxiv: unknown
code: unknown
track: protocol
relevance: [D1] 六个有向跨库白细胞点定位，含外周、骨髓及混合域，另有冻结特征的骨髓分类。
paper_category: med-algo
problem_and_setting: 统一单类中心检测，单源训练和阈值校正，同折权重直接用于另外两域。另以 DinoBloom-S 建源类原型或增加目标标注。
data_and_splits: B-ALL 10 人共 40 个骨髓及外周区域，Höfener 骨髓 226 区域，de Almeida 外周 AC1 158 图块。检测按患者或采集组五折。分类另用 Matek BMC 和 Höfener，BMC 部分进入 DinoBloom 预训练。
method_summary: 约 3,300 参数的神经元胞自动机拟合高斯热图并取峰值。比较随机初始化 Faster R-CNN 和颜色斑点法。冻结 FM 在后续分类环节。
practice: 以点减轻标注工作量，直接对照框转中心与传统斑点法。8 像素一对一匹配，漏检计 FN，逐区域算 F1。
counterevidence: 补表 1 的外周 AC1→骨髓 Höfener 由 Blob 以 0.80 领先，转到混合 B-ALL 则 Faster 以 0.70 领先。补表 4 的 Matek 每簇 1 枚不及仅源原型。
key_findings: 表 1 的跨域平均区域宏 F1 为 NCA 0.79、Faster 0.65、Blob 0.51。B-ALL→AC1 为 0.90、0.63、0.27。图 3B 两个分类目标宏 F1 为 0.48/0.37，每簇 20 枚目标标注后均 0.67。
read_depth: full-text
evidence_loc: v1，2026-10-26，表 1、图 3B、方法第 14–17 页、补表 1–4、补图 4、数据与代码声明。
limitations: 预印本，只在标注区域验证。未提供纯外周到纯外周跨库方向。B-ALL 受限，声明正式发表后才发布系统权重。
```

### [D2] A Curated and Re-annotated Peripheral Blood Cell Dataset Integrating Four Public Resources

```paper
title: A Curated and Re-annotated Peripheral Blood Cell Dataset Integrating Four Public Resources
year: 2025
venue: Scientific Data
venue_type: journal
url: https://pmc.ncbi.nlm.nih.gov/articles/PMC12559723/
doi: 10.1038/s41597-025-05980-z
arxiv: unknown
code: https://github.com/lugan113/TXL-PBC_Dataset
track: field
relevance: [D2] 外周红细胞、白细胞、血小板框基准及异名重发关系。
paper_category: med-domain
problem_and_setting: TXL-PBC 混合来源重新标框，同库训练与评估六种检测器。
data_and_splits: BCCD 160、BCDD 100、PBC 500、Raabin-WBC 500 张混洗重命名。按图 882/252/126，患者和载玻片隔离未知。https://doi.org/10.6084/m9.figshare.27073186.v8
method_summary: 人工标 250 图后用 YOLOv8n 预标，人工复核。六模型以 320×320 输入、100 轮作基线。
practice: 作者结合实时需求和单双阶段覆盖选择 YOLO 系、SSD300、RetinaNet 和 Faster R-CNN，并列出分类别指标。
counterevidence: 表 1 排除较多严重重叠图，图 9 有 BCCD 原漏标。表 3 后文字对若干最高值的叙述与表冲突。
key_findings: 表 3 总体 mAP50 为 YOLOv11s 0.984 最高，mAP50–95 为 YOLOv8s 0.864 最高。
read_depth: full-text
evidence_loc: Methods 的 Data Integration、辅助标注步骤，Data Records、Technical Validation，表 1–3，图 9。
limitations: 图级混合划分不保证跨来源独立。多种子、权重和物理标尺信息不完整。
```

### [D3] BloodContourNet: A YOLO-Based Density-Aware Bézier Refinement Framework for Peripheral Blood Cell Detection

```paper
title: BloodContourNet: A YOLO-Based Density-Aware Bézier Refinement Framework for Peripheral Blood Cell Detection
year: 2026
venue: Diagnostics
venue_type: journal
url: https://pmc.ncbi.nlm.nih.gov/articles/PMC13464915/
doi: 10.3390/diagnostics16152362
arxiv: unknown
code: unknown
track: field
relevance: [D3] 三类框检测的同一划分、多种子比较，DINO-DETR 名称不能证明用了 DINO 自监督预训练。
paper_category: med-algo
problem_and_setting: 仅在 TXL-PBC 上训练、验证调参与最终测试。
data_and_splits: 1,260 图按种子 0 重新划为 882/252/126，非数据原文的文件划分。三种相似度规则未检出近重复，患者身份未知。
method_summary: YOLOv26-L 加混合注意、密度重加权、弱监督 Bézier 辅助抑制，28.1M。输入 640×640，检测器家族保留各自训练配置。
practice: 针对重叠红细胞、小血小板兼报两种 IoU 标准，35 个基线，主模型和两个强基线用五种子配对。
counterevidence: §4.3、局限。DINO-DETR 与主方案配对 t 检验 p=0.013，精确双侧 Wilcoxon p=0.0625。轮廓没有像素真值评测。
key_findings: 表 7 的 mAP50 / mAP50–95 为 BloodContourNet 99.08 / 87.78%，DINO-DETR 98.00 / 87.08%，YOLOv26-L 98.40 / 86.40%。主方案严格指标种子 SD 0.21 个百分点。
read_depth: full-text
evidence_loc: 2026-07-27，§2.1–2.2、§3–4、表 3–10 与 13、图 7、Data Availability Statement。
limitations: 单一混合库，未测外部诊断或检测。配置、代码、权重与划分文件按申请。
```

### [D4] Adaptive Stain Normalization for Cross-Domain Medical Histology

```paper
title: Adaptive Stain Normalization for Cross-Domain Medical Histology
year: 2025
venue: MICCAI
venue_type: conference-main
url: https://papers.miccai.org/miccai-2025/paper/4658_paper.pdf
doi: 10.1007/978-3-032-04981-0_3
arxiv: 2510.06592
code: https://github.com/xutianyue/BeerLaNet
track: protocol
relevance: [D4] BCCD 到 BCDD 框测试，可比较作者所报标准化结果，严格协议待核。
paper_category: med-algo
problem_and_setting: BCCD 训练，Aslan 的 BCDD 测试。凡需模板则从训练库随机抽取一图。
data_and_splits: 论文和代码 README 写 366 张 BCCD，原仓列 364。目标 100 张 256×256，仅红白两类。患者级独立未知。
method_summary: BeerLaNet 借 Beer-Lambert 分解和展开优化学习染色表示，接 YOLOv8。检测 50 轮，三个种子。
practice: 作者为缓解染色差异，比较固定模板方法、GAN、可学习标准化与无处理。
counterevidence: 表 1 的血细胞任务上 StainGAN 更高，Vahadane 比基线更低。无法确认 GAN 是否见过目标图像。
key_findings: 表 1 Whole Blood Cells 的 mAP50 / mAP50–95 基线 65.20 / 36.70%，BeerLaNet 86.80 / 51.33%，StainGAN 89.60 / 53.97%。不与寄生虫列混用。
read_depth: full-text+code
evidence_loc: 第 7–8 页表 1；官方仓 README、train.py 的 train_model 与 test.py 的 inference 和 main。
limitations: 所查公开脚本是分类训练推理，未核到 YOLO 选模、三类到两类映射、框匹配、权重与离散度。
```

### [D5] DWS-YOLO: A Lightweight Detector for Blood Cell Detection

```paper
title: DWS-YOLO: A Lightweight Detector for Blood Cell Detection
year: 2024
venue: Applied Artificial Intelligence
venue_type: journal
url: https://doi.org/10.1080/08839514.2024.2318673
doi: 10.1080/08839514.2024.2318673
arxiv: unknown
code: unknown
track: protocol
relevance: [D5] 另一库直接推理仅给图示的反例。
paper_category: med-algo
problem_and_setting: BCCD 三类框训练，再把模型直接应用到 Raabin-WBC 图。
data_and_splits: BCCD 364 张 640×480，7/2/1 图级，输入 416²。Raabin-WBC 作者引用 14,514 张，实际定量测试数未知。
method_summary: YOLOv5-Nano 加轻量卷积、注意、SIoU 与改进软抑制。
practice: 资源受限动机，部分模块在 VOC 消融，血细胞另报测试。
counterevidence: Cross-domain experiment 的图 9 仅五张示例，不提供全库 TP、FP、FN。
key_findings: 表 6 BCCD mAP50 为 93.8%，目标定量结果未知。
read_depth: full-text
evidence_loc: 数据、表 6、Cross-domain experiment、图 9，作者公开全文 https://www.researchgate.net/publication/378400816_DWS-YOLO_A_Lightweight_Detector_for_Blood_Cell_Detection
limitations: 目标标签、阈值、漏检、种子与权重不可核。不能确定总体泛化水平。
```

### [D6] YOLOECL a lightweight model for blood cell detection in intelligent medical testing equipment

```paper
title: YOLOECL a lightweight model for blood cell detection in intelligent medical testing equipment
year: 2026
venue: Discover Artificial Intelligence
venue_type: journal
url: https://link.springer.com/article/10.1007/s44163-026-01176-5
doi: 10.1007/s44163-026-01176-5
arxiv: unknown
code: unknown
track: protocol
relevance: [D6] 作者称跨域，存在同名异版和标签错位。
paper_category: med-algo
problem_and_setting: BCCD 作为主实验，另测 Roboflow LISC，是否同一权重未知。
data_and_splits: 文称 BCCD 1,344 图，随机 70/20/10。LISC 五亚型 513/49/21。来源 BCCD 仓仅 364 图。
method_summary: 在 YOLO11n 上改卷积、上下文下采样及共享头，约 2.50M，640×640，200 轮，种子 42。
practice: 作者围绕嵌入式延迟和小目标设计，做模块消融与血小板漏检分析。
counterevidence: §3.1 中三类框与五类白细胞框无法按现有说明对齐。
key_findings: 表 6–7 及正文分别报 YOLO-ECL 与 YOLO11n 的 mAP50，BCCD 95.8% 和 94.5%，LISC 86.2% 和 84.4%。
read_depth: full-text
evidence_loc: 2026-03-29，§3.1–3.2、表 6–7、Data availability。
limitations: 未能确认逐库重训、类别头、增强图隔离或患者独立性，不计算域差。
```

### [D7] Consistency Regularization and Semi-Supervised Blood Cell Detection Algorithm Based on YOLOv5-ALT

```paper
title: Consistency Regularization and Semi-Supervised Blood Cell Detection Algorithm Based on YOLOv5-ALT
year: 2026
venue: Algorithms
venue_type: journal
url: https://www.mdpi.com/1999-4893/19/6/428
doi: 10.3390/a19060428
arxiv: unknown
code: unknown
track: protocol
relevance: [D7] 第二库有标注的半监督训练，验证标题术语和实际流程的差别。
paper_category: med-algo
problem_and_setting: 红、白、板三类框。各库 5% 有标注条件，另用无标注样本，非冻结直测。
data_and_splits: BCCD 按图 8/2 训练与验证。TXL-PBC 自身混有 BCCD，具体训练图重叠数未知。
method_summary: YOLOv5-ALT 加双阈值伪标签筛选、一致性约束和 Mixup。
practice: 为减少人工框开销，用较少标签训练，实施多轮次和模块消融。
counterevidence: 表 4–5 的 5% 血小板 mAP50–95 低于 CSD，表 4 三类别值算术平均与 All 行不符。
key_findings: 表 1–2 BCCD 种子 0–2 的 mAP50–95 为 59.73±0.16%。表 8 TXL-PBC 单次 72.95%，同库基线 70.42%。
read_depth: full-text
evidence_loc: 2026-05-26，实验设置、表 1–2、4–5、7–8 及结论。
limitations: 报验证集成绩。第二库仅一次，不能据此声称未接触目标的泛化收益。
```

### [D8] Rapid multi-species malaria parasite detection using deep learning

```paper
title: Rapid multi-species malaria parasite detection using deep learning
year: 2026
venue: npj Digital Medicine
venue_type: journal
url: https://www.nature.com/articles/s41746-026-03307-9
doi: 10.1038/s41746-026-03307-9
arxiv: unknown
code: unknown
track: field
relevance: [D8] 红细胞框与计数区别、同视野重拍及 DINOv2 在划分而非部署的用法。
paper_category: med-algo
problem_and_setting: 首先检测所有红细胞，感染分类另作。同一位置换两种物镜并对照人工计数。
data_and_splits: 五种疟原虫含动物来源，3,102 图、286,264 细胞。按视野嵌入聚为五折，同位重拍 20 组。另加入 Raabin 595 张重标与伪标图。
method_summary: 比较 YOLOv8 系和 DETR 等，选 v8n。DINOv2 特征用于构造折。40×试验含原模型、裁图及双峰尺度增强训练。
practice: 为兼顾计算和成像倍率，比较小模型与大模型以及尺度增强。
counterevidence: 表 2 未检出大小模型显著差异，未证等效。表 3 不改模型时切换倍率明显恶化。
key_findings: 同库 5 折 YOLOv8n 的 AP50 为 98.77±0.82%。相对人工中位数的细胞计数 MAE 在 100× 为 1.050，40× 原方法为 14.950，40× 双峰增强为 2.000。
read_depth: full-text
evidence_loc: 2026-09-30，表 1–3、7，图 2，Methods 中物镜、聚类及白细胞辅助训练。
limitations: 非独立测试库之间的框 AP 比较。训练数据部分受限，未核到部署权重。
```

### [D9] Multicentric data challenge for artificial intelligence-based classification of leukocytes: results from the CytologIA consortium

```paper
title: Multicentric data challenge for artificial intelligence-based classification of leukocytes: results from the CytologIA consortium
year: 2026
venue: npj Precision Oncology
venue_type: journal
url: https://pmc.ncbi.nlm.nih.gov/articles/PMC13433935/
doi: 10.1038/s41698-026-01484-0
arxiv: unknown
code: https://github.com/Trustii-team/Cytologia 及 https://github.com/MPWARE-TEAM/Cytologia#models-weights
track: field
relevance: [D9] 获奖团队采用分母、真值数量辅助的局部图分型检测、冠军外部分类。
paper_category: med-domain
problem_and_setting: 正常和异常细胞共 23 类，定位加分型。赛后用 AML-Matek 12 类外测，完整冻结规则未知。
data_and_splits: 论文报 20 中心、46,479 训练图和 22,689 测试图。数据门户写 19 中心，冠军仓称推理 20,751 图。患者和中心隔离未明。
method_summary: 冠军以 YOLOX-S 定位，CNN、ViT 和 DinoBloom-B 在分型中集成。其余两队为 YOLO 系。
practice: 作者以两阶段细分相似形态，冠军按内部四折表现调集成。第三名明确使用测试表中每图的真实目标数。
counterevidence: 论文 Results 提及平衡准确率，三队同期报告说明赛分为 GIoU 与 F1 混合。DinoBloom 上游清单含 AML Matek。
key_findings: 冠军私榜 0.9371。赛后 12 类平均 F1 为 0.632，作者校正为 0.96，但权重与计算方法未披露。无同条件 FM 消融。
read_depth: full-text
evidence_loc: 2026-05-15，Results、表 1–2、Methods、Discussion、文献 8。另核官方与前三队 README 及 Health Data Hub 2025-06-04 报告第 255、260–262、269、280–289 页。
limitations: 公开报告能核方案及权重入口，服务端评分脚本与外测版本未核。前三队不足以推断全部队伍。
```

### [D10] An optimised YOLOv4 deep learning model for efficient malarial cell detection in thin blood smear images

```paper
title: An optimised YOLOv4 deep learning model for efficient malarial cell detection in thin blood smear images
year: 2024
venue: Parasites & Vectors
venue_type: journal
url: https://pmc.ncbi.nlm.nih.gov/articles/PMC11022477/
doi: 10.1186/s13071-024-06215-7
arxiv: unknown
code: unknown
track: protocol
relevance: [D10] 感染红细胞框的集内与跨库排序反转，需区分固定权重预测和看目标结果择优。
paper_category: med-algo
problem_and_setting: 在整幅薄血膜中定位感染红细胞，所有虫种统一为一类。对部署候选用各自最佳权重测试独立 B 库。
data_and_splits: MP-IDB 210 图按 80/20，训练增强至 1,000 张。MRC-UNIMAS 472 图，1,000 倍，增加 P. knowlesi。无患者级审计。
method_summary: YOLOv4 对比不同残差模块剪枝、ResNet-50 替代，输入 416²。
practice: 为减轻计算比较剪枝模型，报告精确率、召回和单类 mAP。
counterevidence: 表 7–9 原模型集内领先，B 上 RC3_4 最高，但精确率只有 59%，按 B 结果评选最佳。
key_findings: 单类 mAP，原版 93.87→81.43%，RC3_4 88.09→90.70%。B 上 RC3_4 检出 708/740 个感染细胞。
read_depth: full-text
evidence_loc: 2024-04-16，Methods、表 3 及表 7–9、图 7、Discussion。
limitations: 操作阈值、最佳权重选择细节与方差未知，文中他人的 IoU=0.5 不能套用。B 数据需索取。
```

### [S1] Blood cell image segmentation and classification: a systematic review

```paper
title: Blood cell image segmentation and classification: a systematic review
year: 2024
venue: PeerJ Computer Science
venue_type: journal
url: https://pmc.ncbi.nlm.nih.gov/articles/PMC10909159/
doi: 10.7717/peerj-cs.1813
arxiv: unknown
code: unknown
track: field
relevance: [S1] 白细胞与红细胞旧分割论文清单
paper_category: med-domain
problem_and_setting: 英文综述，无统一模型训练或测试
data_and_splits: 按表1、3分别计14和10个作者年份条目，有交叉
method_summary: Google Scholar 关键词后依摘要及相关性筛选
practice: 汇总手工分割、增强、分类组件和数据来源，未作统一复测
counterevidence: 表1、3多列传统方法，方法名不能确认是否同一权重跨集
key_findings: 表1、3可见阈值、分水岭多次出现，所列工作集中于2014至2019年
read_depth: full-text
evidence_loc: Survey methodology，Segmentation，表1至4
limitations: 不能估计2023年后FM或直测总体比例
```

### [S2] Gated Attention-Augmented Double U-Net for White Blood Cell Segmentation

```paper
title: Gated Attention-Augmented Double U-Net for White Blood Cell Segmentation
year: 2025
venue: Journal of Imaging
venue_type: journal
url: https://pmc.ncbi.nlm.nih.gov/articles/PMC12653411/
doi: 10.3390/jimaging11110386
arxiv: unknown
code: unknown
track: protocol
relevance: [S2] 核及胞质语义分割，同源换目标的排名变化
paper_category: med-algo
problem_and_setting: 单库训练，按训练行和测试列列出跨库矩阵，未核实源外选模隔离
data_and_splits: CellaVision 75/25，JTSC 225/75，Raabin 800/112/233，SegPC及其裁图同源
method_summary: 双U-Net加注意力卷积和门控，约89.62M，初始化未知
practice: 沿用Dice、IoU，加HD95和ASSD，表6直接消融
counterevidence: 表6 CellaVision去门控Dice 0.9611高于完整0.9589，附表A2两库无验证集
key_findings: 附表A8，CellaVision→Raabin GAAD与GA2为0.7839和0.6583，→JTSC为0.4369和0.4978
read_depth: full-text
evidence_loc: §§4.1–4.7，表4–6，附表A2–A4、A8
limitations: 部分比较沿用文献值，患者独立性与跨域重复未核
```

### [S3] TransNet–SAM2: A Transformer–Foundation Model Framework for Prompt-Free Segmentation of White Blood Cells in Microscopic Blood Smear Images

```paper
title: TransNet–SAM2: A Transformer–Foundation Model Framework for Prompt-Free Segmentation of White Blood Cells in Microscopic Blood Smear Images
year: 2026
venue: Diagnostics
venue_type: journal
url: https://www.mdpi.com/2075-4418/16/11/1737
doi: 10.3390/diagnostics16111737
arxiv: unknown
code: unknown
track: protocol
relevance: [S3] 无人工提示的白细胞二值分割和外测FM线索
paper_category: med-algo
problem_and_setting: §3.11称Dicle独训到Raabin直测，ALL-IDB另测原始细胞
data_and_splits: Dicle 4张全片重叠裁14,720块，作者称按患者分，Raabin 11,200块，ALL-IDB 100图
method_summary: Swin-Tiny与预训练SAM2解码融合、尺度对齐、弱监督伪标签，图2标图像编码器冻结
practice: 沿用Dice、IoU，表6依次加模块，未只换预训练权重
counterevidence: 表3列Raabin训练验证，§2.1.2按白细胞面积筛块，表8适用子集不明
key_findings: 表5、8、9，主方法Dice为0.95、0.91、0.89，StarDist为0.91、0.87、0.84
read_depth: full-text
evidence_loc: §§2.1–2.3、3.1、3.11、3.13，图2，表3、5、6、8、9
limitations: 设备与Raabin原论文不符，§3.8对照用真值框，外测提示及目标选模未完全核实
```

### [S4] Detection-Guided ROI-Constrained Diffusion for Weakly Supervised White Blood Cell Segmentation: A Retrospective Internal and External Dataset Evaluation

```paper
title: Detection-Guided ROI-Constrained Diffusion for Weakly Supervised White Blood Cell Segmentation: A Retrospective Internal and External Dataset Evaluation
year: 2026
venue: Journal of Clinical Medicine
venue_type: journal
url: https://pmc.ncbi.nlm.nih.gov/articles/PMC13566365/
doi: 10.3390/jcm15176846
arxiv: unknown
code: unknown
track: protocol
relevance: [S4] 检测失败对固定外测的影响
paper_category: med-algo
problem_and_setting: Dicle开发并锁定检测、分割、阈值及增强，Raabin只测试
data_and_splits: Dicle与TransNet–SAM2同源，记录级10,305/2,208/2,208，重复组不跨分区，Raabin 11,200条
method_summary: 源真值掩膜转框训练YOLOv13-N，预测框加边，伪掩膜监督扩散辅助分割
practice: 表5分局部和端到端，表6配对bootstrap
counterevidence: 表6加入扩散的内部Dice差−0.0075，95%区间−0.0083至−0.0066，仅记录级
key_findings: 表5及§3.7内外端到端Dice 0.6705和0.0411，外部有效ROI 2071条，条件Dice 0.3760
read_depth: full-text
evidence_loc: §§2.2–2.5、2.9–2.10、3.4–3.8，表2、5、6，图4
limitations: 目标亚类、掩膜出处、条件与全体具体聚合分母未对齐，未评阴性场景
```

### [S5] Enhanced Segment Anything Model for Accurate White Blood Cell Segmentation

```paper
title: Enhanced Segment Anything Model for Accurate White Blood Cell Segmentation
year: 2025
venue: Electronics Letters
venue_type: journal
url: https://ietresearch.onlinelibrary.wiley.com/doi/10.1049/ell2.70185
doi: 10.1049/ell2.70185
arxiv: unknown
code: unknown
track: protocol
relevance: [S5] 跨染色SAM及同模型增强消融
paper_category: med-algo
problem_and_setting: 快速染色训练，Wright测试，未给源验证和独立选模记录
data_and_splits: 300→100，按作者数据链接推断JTSC→CellaVision，患者标识未知
method_summary: CLAHE加移除显式提示输入的SAM ViT-B，40轮微调，阈值0.5
practice: 以局部对比度增强边缘，表2直接去除CLAHE
counterevidence: 表2去增强仍有F1 0.850，未测同架构随机初始化
key_findings: 表1目标像素F1及IoU 0.879和0.796，Med-SAM 0.861和0.766，U-Net 0.627和0.546
read_depth: full-text
evidence_loc: §§3–7，表1–2，Data Availability
limitations: Med-SAM提示、源分、方差和预训练重叠未知
```

### [S6] RedTell: an AI tool for interpretable analysis of red blood cell morphology

```paper
title: RedTell: an AI tool for interpretable analysis of red blood cell morphology
year: 2023
venue: Frontiers in Physiology
venue_type: journal
url: https://pmc.ncbi.nlm.nih.gov/articles/PMC10250619/
doi: 10.3389/fphys.2023.1058720
arxiv: unknown
code: https://github.com/marrlab/RedTell ，默认权重 https://drive.google.com/file/d/1UfKeFnJQ7IcOdklVDj6ViadcF6U72Blf/view
track: field
relevance: [S6] 红细胞实例AP与未重训的定性外测
paper_category: med-algo
problem_and_setting: 健康未染色明场训练，对外部染色涂片不重训
data_and_splits: 187图8222细胞，随机150/37三次，外测模型以全部187图训练
method_summary: COCO初始化Mask R-CNN ResNet50-FPN，默认推理灰度572²
practice: 按实例分离再算形态特征，直接测试标注数变化
counterevidence: 图2D少量训练仍漏分，图4 MP-IDB黏连分离失败
key_findings: 图2用50张训练，平均AP50为0.98、AP75为0.95，图4三外库无全面真值
read_depth: full-text+code
evidence_loc: Datasets、Cell segmentation、图2–4，redtell.py、segmentation/segmentation_utils.py、predict.py、train.py、engine.py
limitations: 外部结果定性，原始三次划分和全程上游接触未知
```

### [S7] SegPC-2021: A challenge & dataset on segmentation of Multiple Myeloma plasma cells from microscopic images

```paper
title: SegPC-2021: A challenge & dataset on segmentation of Multiple Myeloma plasma cells from microscopic images
year: 2023
venue: Medical Image Analysis
venue_type: journal
url: https://doi.org/10.1016/j.media.2022.102677
doi: 10.1016/j.media.2022.102677
arxiv: unknown
code: unknown
track: field
relevance: [S7] 骨髓浆细胞比赛，提交分母与终测最佳
paper_category: med-domain
problem_and_setting: ISBI 2021多发性骨髓瘤骨髓涂片浆细胞核、胞质分标
data_and_splits: 两套设备775图，终测277图，同库
method_summary: 竞赛组织者汇总前五队
practice: 前五采用深度学习，非跨库协议
counterevidence: 摘要未说明跨中心留出或完整预训练来源
key_findings: 验证41队提交，终测16队提交，最高mIoU 0.9389
read_depth: abstract-only
evidence_loc: Abstract、Highlights
limitations: 未读到主办论文完整方法，以参赛论文和独立评测审计补核
```

### [S8] Multi-scale Regional Attention Deeplab3+: Multiple Myeloma Plasma Cells Segmentation in Microscopic Images

```paper
title: Multi-scale Regional Attention Deeplab3+: Multiple Myeloma Plasma Cells Segmentation in Microscopic Images
year: 2021
venue: MICCAI Computational Pathology Workshop, PMLR 156
venue_type: workshop
url: https://proceedings.mlr.press/v156/afshin21a/afshin21a.pdf
doi: unknown
arxiv: 2105.06238
code: https://github.com/bmdeep/SegPC2021
track: field
relevance: [S8] 骨髓SegPC前五方案同终测比较
paper_category: med-algo
problem_and_setting: 使用竞赛训练及验证集，对终测自动找核再分胞质
data_and_splits: SegPC终测277图，训练数文中290与其他来源298有出入
method_summary: U-Net分核，四尺度注意力DeepLabv3+按比例选输出
practice: 直接测试多尺度策略对胞质非刚性边缘的帮助
counterevidence: §4分数相近，不能据此建立架构优越性
key_findings: 表1 XLAB 0.9389、bmdeep 0.9385、DSC-IITISM 0.9382、507 0.9366、AIVIS 0.9276
read_depth: full-text
evidence_loc: §§3.4–4、表1、Acknowledgments
limitations: 竞赛同库，不提供独立外库比较
```

### [S9] Shortcomings and areas for improvement in digital pathology image segmentation challenges

```paper
title: Shortcomings and areas for improvement in digital pathology image segmentation challenges
year: 2023
venue: Computerized Medical Imaging and Graphics
venue_type: journal
url: https://research.adfoucart.be/pub-html/FOUCART23-CMIG.html
doi: 10.1016/j.compmedimag.2022.102155
arxiv: unknown
code: unknown
track: neighbor
relevance: [S9] 核对SegPC评分是否计入额外预测，只作指标审计
paper_category: med-domain
problem_and_setting: 多项数字病理挑战赛的评分、报告和复查条件
data_and_splits: 按比赛分析，不训练新模型
method_summary: 比较匹配方法和聚合单位
practice: 检查公开协议及评分实现，提示同名指标异义
counterevidence: SegPC按最大IoU匹配，额外假阳性被忽略
key_findings: 按真值实例取平均，不能等同惩罚误报的实例评估
read_depth: full-text
evidence_loc: 指标讨论及Basic metrics and variations汇总表SegPC行
limitations: 只用论文正文，不用网页未同行评议旁注
```

### [S10] NuClick: A deep learning framework for interactive segmentation of microscopic images

```paper
title: NuClick: A deep learning framework for interactive segmentation of microscopic images
year: 2020
venue: Medical Image Analysis
venue_type: journal
url: https://wrap.warwick.ac.uk/id/eprint/139218/1/WRAP-nuclick-Rajpoot-2020.pdf
doi: 10.1016/j.media.2020.101771
arxiv: 2005.14511
code: https://github.com/navidstuv/NuClick ，页面所列核分割权重不等同于WBC权重
track: field
relevance: [S10] 白细胞实例真值中心提示的旧基准
paper_category: med-algo
problem_and_setting: 交互式卷积网络，白细胞评估用真值质心生成正负点图
data_and_splits: 外周血五类11,000个不黏连细胞变形合成2,689张，每图10至30个，训练中留20%验证
method_summary: RGB和包含、排除点图输入多尺度编码解码器，细胞块256²
practice: 表8扰动中心点检验交互敏感性，表3对照多个交互方法
counterevidence: §4.1模拟骨髓拥挤，非真实骨髓，§4.3的DQ文字与表数有矛盾
key_findings: 表3白细胞Dice 0.983、AJI 0.954、PQ 0.958，IoU大于0.5匹配
read_depth: full-text
evidence_loc: §§3、4.1–4.5，表3、8，官方README
limitations: 未论证原始细胞跨合成划分独立，不能等同自动发现
```

### [S11] A hybrid deep learning framework for platelet detection and counting in blood smear images toward dengue-relevant applications

```paper
title: A hybrid deep learning framework for platelet detection and counting in blood smear images toward dengue-relevant applications
year: 2026
venue: Discover Computing
venue_type: journal
url: https://link.springer.com/article/10.1007/s10791-026-10790-x
doi: 10.1007/s10791-026-10790-x
arxiv: unknown
code: unknown
track: field
relevance: [S11] 血小板制标用SAM，预测用Mask2Former
paper_category: med-algo
problem_and_setting: 两库均分训练验证测试，目标监督，血小板实例、定位、计数
data_and_splits: BCCD筛201图，PBC筛1,977图，各按图70/15/15，派生块随原图
method_summary: 分别用真值框和色斑候选框调SAM生成参考掩膜，超分辨率、Mask2Former、密度头预测
practice: 作者为小目标和密集计数加入模块，§6.3消融
counterevidence: §3.1去掉无候选图，§6.4明确未重复训练
key_findings: §3.2合并2,178图8,113实例，AP及小目标AP不能核为指定阈值的纯掩膜指标
read_depth: full-text
evidence_loc: §§3.1–3.2、5.1–5.3、6.1–6.4、Data availability
limitations: 未见独立跨库或与专家像素真值逐例核验的完整测试，表6详细数值未提取
```

### [S12] Cross-modal fusion of cytomorphology and 18F-FDG PET/CT for non-invasive bone marrow immune microenvironment decoding in multiple myeloma

```paper
title: Cross-modal fusion of cytomorphology and 18F-FDG PET/CT for non-invasive bone marrow immune microenvironment decoding in multiple myeloma
year: 2026
venue: Frontiers in Immunology
venue_type: journal
url: https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2026.1856163/full
doi: 10.3389/fimmu.2026.1856163
arxiv: unknown
code: unknown
track: field
relevance: [S12] 骨髓实例分割中的Cellpose-SAM与后端DinoBloom分工
paper_category: med-domain
problem_and_setting: 骨髓标注裁图微调，患者留出，非外测
data_and_splits: 宁波单院多发性骨髓瘤，40×，微调排除10位患者，留出250细胞
method_summary: Cellpose-SAM产生实例后再用128²裁图和DinoBloom-B做表征
practice: 按细胞统计IoU，另测下游对掩膜膨胀腐蚀敏感性
counterevidence: §3.2未提供同设置非FM分割对照
key_findings: 每细胞IoU中位0.87，四分位0.81至0.91，IoU 0.5检测F1为0.92
read_depth: full-text
evidence_loc: §§3.1–3.2，Appendix Table 4对应正文，Data availability
limitations: 单中心，分割检查点、训练规模和具体提示未核实
```

### [S13] Stain-Standardized Deep Learning Framework for Robust Leukocyte Segmentation Across Heterogeneous Cytological Datasets

```paper
title: Stain-Standardized Deep Learning Framework for Robust Leukocyte Segmentation Across Heterogeneous Cytological Datasets
year: 2026
venue: Information
venue_type: journal
url: https://www.mdpi.com/2078-2489/17/3/262
doi: 10.3390/info17030262
arxiv: unknown
code: https://github.com/Mostafa-EHD/Stain-Standardization ，权重未知
track: protocol
relevance: [S13] 常规监督预训练的多目标固定语义分割，核查辅助域信息
paper_category: med-algo
problem_and_setting: 作者称LMU开发后对五库固定推理，通道设计另查看LISC
data_and_splits: LMU 75/15/10，CellaVision引Acevedo 17,092图，另有JTSC、LISC、ALL-IDB2、BASE CYTO
method_summary: ImageNet VGG16着色，三路编码器并入颜色及逐图阈值，输出三类
practice: 验证准确率选模，表8同时去着色和比较U-Net，表7异协议不排名
counterevidence: §2.2及§2.3.2分析LISC选通道，§2.3.1全层可训练与公开脚本冻结不一致
key_findings: 表8 Dice百分数LMU 97.53、JTSC 97.90、BASE CYTO 96.09、Acevedo 97.47、ALL-IDB2 98.73、LISC 97.48
read_depth: full-text+code
evidence_loc: §§2.1–2.3，表1、7–8，image_colorization.py、image_colorization_transformer.py、leukocyte_segmentation_module.py、inference脚本
limitations: 掩膜来源及汇总不清，ALL-IDB2 Jaccard正文与表不一致，BASE CYTO非公开
```

### [S14] Advancing instance segmentation and WBC classification in peripheral blood smear through domain adaptation: A study on PBC and the novel RV-PBS datasets

```paper
title: Advancing instance segmentation and WBC classification in peripheral blood smear through domain adaptation: A study on PBC and the novel RV-PBS datasets
year: 2024
venue: Expert Systems with Applications
venue_type: journal
url: https://jimut123.github.io/publications/RV_PBS/rv_pbs_paper.pdf
doi: 10.1016/j.eswa.2024.123660
arxiv: unknown
code: https://github.com/Jimut123/cellseg ，数据 https://github.com/Jimut123/RV-PBS
track: protocol
relevance: [S14] 八类跨库裁图分类及适应，用于排除误记为跨库分割
paper_category: med-algo
problem_and_setting: Xception在八个共有类对比单库、混合监督、无监督域适应
data_and_splits: PBC的HSV和分水岭裁图，RV-PBS本库分割提取CRV-PBS，分类约80/20，视野分割80/10/10
method_summary: Mask R-CNN作上游，域分类器学习跨域特征，目标图另有增强
practice: 表5直接比较方向，表6再用目标图适应
counterevidence: §5已知两库模型表现后用Xception，上游接触本库，不能认作全程未见
key_findings: 表5 C-PBC到CRV-PBS分类F1为7.45%，反向28.29%，表6适应后77.11%和93.37%
read_depth: full-text
evidence_loc: §§3–5、表5–6、图14–16、22，仓库README
limitations: F1聚合未知，表6逆向行标重复据正文释读，未给对应跨库掩膜AP
```

### [S15] One-Prompt to Segment All Medical Images

```paper
title: One-Prompt to Segment All Medical Images
year: 2024
venue: CVPR
venue_type: conference-main
url: https://openaccess.thecvf.com/content/CVPR2024/papers/Wu_One-Prompt_to_Segment_All_Medical_Images_CVPR_2024_paper.pdf
doi: 10.1109/CVPR52733.2024.01074
arxiv: 2305.10300
code: https://github.com/ImprintLab/one-prompt
track: protocol
relevance: [S15] WBC是留出的新任务，人工模板与自动网格须拆开
paper_category: med-algo
problem_and_setting: 64个医学数据集训练，14任务留出，自动模式评11库
data_and_splits: 血细胞来自Zheng等的WBC，具体子集与去重未核实
method_summary: 共享编码器融合模板、查询及提示，自动模式在模板铺前景点阵
practice: §4.1–4.5分测用户提示、模拟提示、模板质量和自动模式
counterevidence: 人工提示模板或逐图理想提示使用目标信息，自动模式也缺模板选择细节
key_findings: 表1自动模式WBC Dice百分数One-Prompt 72.5、MedSAM 67.8、SAM-Med2D 52.6、TransUNet 49.1
read_depth: full-text
evidence_loc: §§4.1–4.5，图3–4、7–8，表1，官方README
limitations: 任务未对齐，不能当作同任务源库到目标库的权重消融
```

### [G1] In Search of Lost Domain Generalization

```paper
title: In Search of Lost Domain Generalization
year: 2021
venue: ICLR
venue_type: conference-main
url: https://arxiv.org/pdf/2007.01434
doi: unknown
arxiv: 2007.01434
code: https://github.com/facebookresearch/DomainBed
track: general
relevance: [G1] 区分模型训练与选择时的目标信息。
paper_category: general-algo
problem_and_setting: 多源域泛化，留出一个测试域。
data_and_splits: DomainBed 多数据集，论文版七套，区分训练域、额外留出域与目标域验证。
method_summary: 统一实现及资源预算比较 ERM 与域泛化。
practice: 模型选择是算法的一部分，系统更换三种选择规则。
counterevidence: §3.1 目标域验证属 oracle，§4 留一源域选模并不总占优。
key_findings: 控制协议下普通 ERM 有竞争力，不是血液任务结论。
read_depth: full-text
evidence_loc: §3.1、结果表和 README Model selection criteria
limitations: 自然图像基准不检查病人、切片或裁图重叠。
```

### [G2] DINOv2: Learning Robust Visual Features without Supervision

```paper
title: DINOv2: Learning Robust Visual Features without Supervision
year: 2024
venue: Transactions on Machine Learning Research
venue_type: journal
url: https://arxiv.org/pdf/2304.07193
doi: unknown
arxiv: 2304.07193
code: https://github.com/facebookresearch/dinov2
track: general
relevance: [G2] 冻结特征、监督线性头与预训练去重范围。
paper_category: general-algo
problem_and_setting: 通用自监督视觉表征，冻结后评估多个下游任务。
data_and_splits: LVD-142M，定向移除作者评测库相近图。
method_summary: ViT 自蒸馏及局部特征学习，探针单独训练。
practice: 冻结减少编码器变化，附录仍做线性分类器网格选择。
counterevidence: 附 A.3 的相对去重不是所有未来目标库的证明。
key_findings: 附 B.3 以验证集选学习率、输出层和特征组合。
read_depth: full-text
evidence_loc: §3、附 A.3、B.3、表18
limitations: 未做本文涉及的血液库逐图排查。
```

### [G3] Segment Anything

```paper
title: Segment Anything
year: 2023
venue: ICCV
venue_type: conference-main
url: https://openaccess.thecvf.com/content/ICCV2023/papers/Kirillov_Segment_Anything_ICCV_2023_paper.pdf
doi: 10.1109/ICCV51070.2023.00371
arxiv: 2304.02643
code: https://github.com/facebookresearch/segment-anything
track: general
relevance: [G3] 提示者及真值接触界定。
paper_category: general-algo
problem_and_setting: 同权重可单点、自动网格或外部检测框提示。
data_and_splits: SA-1B，单点在多个下游数据集，实例另在 COCO/LVIS。
method_summary: MAE 预训练 ViT-H，图像、提示和掩膜解码模块。
practice: 区分真值内部点、模型排序与 oracle 选掩膜。
counterevidence: 附 E.4 表7 由受监督 ViTDet-H 供框，SAM 掩膜 AP 未超过原检测系统。
key_findings: 作者 zero-shot 的边界可止于掩膜组件。
read_depth: full-text
evidence_loc: 正文 §6.1、图7、补充 E.1 与 E.4 表7
limitations: 不能据此推断血细胞零交互实例 AP。
```

### [G4] Single Domain Generalization Benchmark: Current State and Challenges

```paper
title: Single Domain Generalization Benchmark: Current State and Challenges
year: 2026
venue: International Journal of Computer Vision
venue_type: journal
url: https://link.springer.com/article/10.1007/s11263-026-02985-y
doi: 10.1007/s11263-026-02985-y
arxiv: unknown
code: https://github.com/Kavindya98/SDG-Benchmark
track: general
relevance: [G4] 单源选模、落差和外测分开。
paper_category: general-algo
problem_and_setting: 只按域内验证准确率挑检查点，外测只用于评价。
data_and_splits: ImageNet 派生目标和 PACS 等，有类别聚合。
method_summary: 多骨干、不同单源方法和 ERM，报告三次重复。
practice: §4.2 直接定义域外绝对分和源减目标。
counterevidence: 指出按域外平均准确率选检查点会发生泄漏。
key_findings: 强调选模协议对结论的影响，未用于血细胞排名。
read_depth: full-text
evidence_loc: §4.1–4.3、§5.1
limitations: 部分数据需改映射，不能把每个差额解释为纯设备影响。
```

### [N1] CoNIC Challenge: Pushing the frontiers of nuclear detection, segmentation, classification and counting

```paper
title: CoNIC Challenge: Pushing the frontiers of nuclear detection, segmentation, classification and counting
year: 2024
venue: Medical Image Analysis
venue_type: journal
url: https://doi.org/10.1016/j.media.2023.103047
doi: 10.1016/j.media.2023.103047
arxiv: 2303.06274
code: https://github.com/TissueImageAnalytics/CoNIC
track: neighbor
relevance: [N1] 核实例的一一匹配、按类聚合与中心划分。
paper_category: med-domain
problem_and_setting: H&E 结肠组织核分型实例分割及组成计数。
data_and_splits: 五中心训练，单外中心预提交，终测 13 中心，切块取中央计数。
method_summary: 冻结提交算法，按类型全体统计 PQ 后平均。
practice: 原文与逐图 PQ 对比，避免稀有类缺席时的定义问题。
counterevidence: §2.1.2 指出 mPQ+ 与逐图 mPQ 不同。
key_findings: IoU 严格大于 0.5，未配真值和预测均计。
read_depth: full-text
evidence_loc: 图1、§§2.1.1–2.1.2、评测流程
limitations: 不代表血片整细胞或仅真值匹配的 IoU。
```

### [N2] UniCAS: A foundation model for cervical cytology screening

```paper
title: UniCAS: A foundation model for cervical cytology screening
year: 2026
venue: Cell Reports Medicine
venue_type: journal
url: https://pmc.ncbi.nlm.nih.gov/articles/PMC12866161/
doi: 10.1016/j.xcrm.2025.102570
arxiv: unknown
code: https://github.com/peter-fei/UniCAS
track: neighbor
relevance: [N2] 非血细胞学外部扫描及分层评估。
paper_category: med-algo
problem_and_setting: 宫颈细胞学整片诊断跨机构，区域检测分割单独训练评测。
data_and_splits: 多种制片及扫描仪，作者称外部整片独立，区域有多个公库。
method_summary: 预训练表征，整片聚合器和 ViTDet/Mask R-CNN 分支。
practice: 多层级评价同一表征。
counterevidence: 方法写区域检测分割训练十万步，不可借整片无微调说明每个头。
key_findings: 图6A–C 为整片 AUC，6F 为区域 Dice。
read_depth: full-text
evidence_loc: Generalizing to external datasets、图6、方法检测和分割
limitations: 细胞重叠和组织背景不同，未据摘要认定区域直接泛化。
```

### [N3] CellSAM: a foundation model for cell segmentation

```paper
title: CellSAM: a foundation model for cell segmentation
year: 2025
venue: Nature Methods
venue_type: journal
url: https://www.nature.com/articles/s41592-025-02879-w
doi: 10.1038/s41592-025-02879-w
arxiv: unknown
code: https://github.com/vanvalenlab/cellsam 及 https://cellsam.deepcell.org/
track: neighbor
relevance: [N3] 通用显微细胞的自动框与端到端匹配。
paper_category: med-algo
problem_and_setting: 十库训练，LIVECell 另作零样本及少样本。
data_and_splits: 多种细胞、酵母、细菌和组织影像，LIVECell 有质控筛选。
method_summary: 源真掩膜转框训练 CellFinder，再调整 SAM 模块，预测用自动框。
practice: 单图置信度动态阈值，按掩膜配对。
counterevidence: 扩展数据图4–5 外测受细胞系影响，少样本另训。
key_findings: 指标节以掩膜 IoU 至少 0.5 匹配，FP 和 FN 均计。
read_depth: full-text
evidence_loc: Methods 的 data、thresholding、metrics，Extended Data Figs.4b–5
limitations: 不能代表染色外周血片。未排查所有预训练底图。
```

### [N4] Microscopy Cell Segmentation: Review and Benchmarking of Task-Specific and Foundation Models

```paper
title: Microscopy Cell Segmentation: Review and Benchmarking of Task-Specific and Foundation Models
year: 2026
venue: Journal of Imaging
venue_type: journal
url: https://www.mdpi.com/2313-433X/12/7/297
doi: 10.3390/jimaging12070297
arxiv: unknown
code: unknown
track: neighbor
relevance: [N4] 跨成像显微细胞实例 AP 的截点与提示器。
paper_category: med-algo
problem_and_setting: 三库训练，Breast、Flow Chamber 测试，未据此推断血液表现。
data_and_splits: DSB18、Aureus、T-cell。作者称两个测试库帧未用于预训练或微调。
method_summary: YOLOv8n 训练自动框，SAM ViT-B 微调解码器。对照 CellSAM 等。
practice: 比较专用和基础模型，多阈值测实例。
counterevidence: 表5 的上界 0.90，不能当作 COCO AP。
key_findings: 表5 两个外库 YOLO-SAM 与 CellSAM 排位相反。
read_depth: full-text
evidence_loc: §§3–4、图4、表5、附表 A1–A2
limitations: 未独立检查全部外部权重或拆开检测和分割增益。
```
