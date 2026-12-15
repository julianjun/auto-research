# T037 · DinoBloom 预训练的稳健性、分割与检测

研究员想知道，沿用 DINO 和同一批预训练图像，能否靠训练策略学到更稳健的血细胞特征，同时改善分割和检测？

**核查结论　目前有证据说明，使用 DinoBloom 特征的分类器在不同拍摄条件下可能漏掉大量原始细胞。现有研究还无法把这些分类错误归因到某项预训练选择。** 原论文没有定量测试分割和检测。相邻领域出现过有益、无效和反向结果，不能把未测的能力写成已知缺陷。

2026-12-15 · [研究员原话和委托](FULL_PROMPT.md) · [Gemini 原始回传，含待纠正的论断](reply.md) · [书目核查状态](SUSPECTS.md)

以下数值均取自公开论文及其补充材料，未在本项目复跑。本次不安排实验，也未认定任何痛点。

## 补查到的直接证据

[Bağcı 与 Akyürek，Diagnostics 2026，§3.2、§4.9](https://doi.org/10.3390/diagnostics16244187) 使用八个来源的标注，在冻结的 DinoBloom-B 特征上训练逻辑回归分类器。他们用 LeukemiaAttri 的四种 100 倍采集做外测。下表按[补充材料](https://mdpi-res.com/d_attachment/diagnostics/diagnostics-16-04187/article_deploy/diagnostics-16-04187-s001.zip)中表 S13a 的编号列出。裁图范围为标注框的 1.7 倍。

| 采集条件 | 纳入的白细胞 | 其中有原始细胞标注 | 原始细胞召回率及 95% 区间 | 训练时从所有来源移除反应性或变异淋巴细胞这一类后，召回率变化 |
|---|---:|---:|---:|---:|
| 高成本显微镜，相机 1 | 7,622 | 4,282 | 28.0%（21.8–35.1%） | +5.3 个百分点 |
| 高成本显微镜，相机 2 | 7,708 | 4,344 | 62.5%（53.5–71.2%） | −2.8 个百分点 |
| 低成本显微镜，相机 1 | 5,168 | 2,938 | 41.8%（34.8–48.1%） | −16.2 个百分点 |
| 低成本显微镜，相机 2 | 4,977 | 2,855 | 52.2%（44.3–59.8%） | −1.8 个百分点 |

- **能确认的影响。** 同一套分类流程在不同采集条件下的召回率相差最多 34.5 个百分点。第一行若换成 DINOv2-B，召回率为 12.4%。DinoBloom 在这一条件下优于通用模型，同时仍漏掉许多原始细胞。已有标注框参与裁图，表里衡量的是细胞分类，不能拿来当整幅视野的检测召回率。
- **相反方向的证据。** 同样改训练标签，第一行改善，第三行变差。论文报告的变化区间分别为 +1.9 至 +9.4 和 −19.8 至 −13.4 个百分点。该全来源删类对照是外测计划后追加的分析，见 File S2 §8。这说明调整训练标签的效果随采集条件变化。
- **容易忽略的后果。** 补表 S13b 第一组中，模型区分急慢性病例的 AUROC 达 0.97，却平均低估原始细胞比例 36.8 个百分点。统一用所有已标细胞作分母，对应数字为 0.96 和低估 39.6 个百分点。病例排序好，仍可能数不准。
- **证据边界。** 一家实验室的 47 人，四种采集重复拍摄同批视野。作者按患者成组重抽 500 次。各组纳入的细胞并不完全相同，34.5 是汇总差，不能解读成逐细胞翻转率、单纯相机效应或四次独立复现。[原数据论文 §2](https://papers.miccai.org/miccai-2024/paper/4180_paper.pdf) 写高成本显微镜相机 2 是专家标注来源，外测 File S2 §2 写相机 1。保留两种记录，不依此判定转标影响。项目中两个高倍机位的测试标注有 2,189 个同视野名、同编号、同类别的候选配对，尚未逐细胞核准。

### 单靠样本构成能否解释两台相机的差距？

**按补表数字做的条件推算，尚无逐细胞实测。** 假定表 S13a 的召回率按细胞汇总、四舍五入至三位小数，且每个原始细胞在各组至多计一次。高成本显微镜下，相机 1 在 4,282 个原始细胞中最多判对 1,201 个，相机 2 在 4,344 个中至少判对 2,713 个。两者至少相差 1,512 个。

如果两边共同纳入且真值一致的原始细胞都没有改变对错，相机 2 至少要有 1,512 个独有原始细胞才能解释全部差距。也就是说，**共同原始细胞数最多为 2,832 个**。若能确认超过这个数量，单靠样本构成就解释不了全部差异。低于或等于这个数，仍无法判断是否有翻转。此界限只适用于该论文这两组的统计口径，不能拿本地某个测试子集的同名配对数替代，更不能据此推断预训练原因。

## 六个诊断方向的核查

| Gemini 的问题 | 证据支持到哪里 | 需要撤回或保留为猜想的判断 |
|---|---|---|
| E1 局部损失与定位 | 保留空间信息问题。[DenseDINO 表 2](https://www.ijcai.org/proceedings/2023/0188.pdf) 的 DINO 对照保持两张 224 和四张 96 视图，后四张从全局改成局部，分类从 56.1% 到 58.8%，分割 mIoU 从 42.6% 到 39.7%。 | 这是与“关闭必伤定位”相反的例子，改变裁剪尺度也不等于只切换一个损失。中间层读出、另训去噪器、继续更新骨干是三种不同的干预。 |
| E2 采集与稳健性 | 保留真实错误证据。上表说明存在采集差异。[HemaRAI 表 1](https://papers.miccai.org/miccai-2026-sat/HemaRAI_001.html) 还显示固定 Acevedo 五类线性分类器时，DinoBloom-B 的宏 F1 从域内 0.997 变为 Matek 0.635、MLL23 0.553、Raabin 0.448。 | 不能把“能识别来源”直接解释成“来源造成错误”。近邻比例受类别和来源占比影响，低于 1 不是判定阈值。固定的正温度缩放不改变最大分数所属类别，只改变置信度。 |
| E3 色彩与形态 | 保留应对无关色偏稳定、又能分辨相对着色的双重问题。[增强研究图 1–3、§5](https://proceedings.neurips.cc/paper_files/paper/2024/file/d2964af7bd4e891297a39dc9085fa754-Paper-Conference.pdf) 区分共享增强、独立增强与仅裁剪。 | “小数据删颜色必掉至少 10 分”不成立。该数值出现于引言对早期工作的概括。训练规模、时长、增强组合均有影响。WBCAtt+ 训练区嗜酸粒的颗粒颜色仅一个取值，能猜对类名就可能猜对颜色。 |
| E4 KoLeo 与罕见类 | [RedDino 图 2](https://papers.miccai.org/miccai-2025/paper/4083_paper.pdf) 比较 Elsafty 来源 1 训练、来源 2 测试的多种配置。无 KoLeo 一栏加权 F1 为 92.2%，Sinkhorn 一栏为 92.9%。 | 图中没有异常类单独召回，没有证明压制罕见类的机制。作者报告 2,000 步后下降，原因未被隔离。白细胞与骨髓的长尾风险仍待证。 |
| E5 单细胞裁图与整幅视野 | RedDino 图 2 单细胞 88.9%、图块 90.8%，是红细胞分类开发结果。整幅视野目标的大小、相邻关系和边界依然是开放问题。 | 跨模型还改变了细胞类型、训练来源和优化配置。没有证据能由此判定 DinoBloom 整幅视野检测已失效。缩小整幅视野本身也会让小目标失去像素。 |
| E6 不完整的混合标注 | 保留研究员举例。区分缺任务、选择性标注、意外漏标、专家分歧、已核实负例。相同图像下的无标签参照回答新增信息的整体价值，同图同标签的简单参照帮助分离算法增益。 | 没有确认过的区域不能一律作负例。也不能把“必须用某种权重”“纯自监督一定吃亏”或“一次没赢就否决路线”当成已成立的判断。 |

## 预训练实现的三个关键核对

1. [DinoBloom §3、表 2–3、图 3](https://papers.miccai.org/miccai-2024/paper/3584_paper.pdf) 写的是 224×224。图 3 给出局部特征的主成分可视化。Acevedo 留出于预训练，但[公开分类脚本](https://github.com/marrlab/DinoBloom/blob/6c5e86de45a1c40649b61ed0b8b6d50afa363bfc/dinov2/eval/general_patch_eval.py#L148-L168) 在库内按标签分五折。表 2 的 Acevedo 1 近邻加权 F1，DinoBloom-S 与 DINOv2-S 是 86.4% 对 72.9%，回传引用的 71.9% 属于 DINOv2-B。
2. [训练配置](https://github.com/marrlab/DinoBloom/blob/6c5e86de45a1c40649b61ed0b8b6d50afa363bfc/dinov2/configs/train/custom.yaml#L47-L88) 已选 Sinkhorn，局部裁剪数为 1。[损失实现](https://github.com/marrlab/DinoBloom/blob/6c5e86de45a1c40649b61ed0b8b6d50afa363bfc/dinov2/train/ssl_meta_arch.py#L202-L415) 仅在大于 1 时加入局部项，**局部裁剪数仍进入全局项分母**。两张全局视图下，局部数从 1 到 8，分母从 4 到 18。单改这个数会同时改变全局项的权重。iBOT 仍单独计算。[增强代码](https://github.com/marrlab/DinoBloom/blob/6c5e86de45a1c40649b61ed0b8b6d50afa363bfc/dinov2/data/augmentations.py#L41-L124) 有颜色抖动、灰度化、垂直翻转和旋转。公开配置无法替代发布权重的实际训练记录。
3. RedDino [部署配置](https://github.com/Snarci/RedDino/blob/65d138039af323c23b4966caa322e0f00317861b/train/dinov2/configs/train/deployment/1_gpu/s.yaml#L44-L128) 的 KoLeo 权重为零，使用 Sinkhorn。[局部损失](https://github.com/Snarci/RedDino/blob/65d138039af323c23b4966caa322e0f00317861b/train/dinov2/train/ssl_meta_arch.py#L388-L455) 也有大于 1 的条件。[增强选择](https://github.com/Snarci/RedDino/blob/65d138039af323c23b4966caa322e0f00317861b/train/dinov2/data/augmentations.py#L292-L355) 从候选池抽取，不能把候选数当成每张图执行的变换数。Chula 是 RedDino 的评测来源、DinoBloom 的训练来源。RedDino 的 DSE 与训练清单共引文献 20，文件级重合仍未知。

## “同一批图像”能说到哪一步

- **原文的 13 个来源包括留出集。** Acevedo 全留出，BMC 和 AML Hehr 仅训练部分参与。[TCIA 发布清单](https://doi.org/10.7937/6PPE-4020) 为 189 人、81,214 图，原文另列 242 人、101,949 图。比例接近八成不能替代作者实际训练名单。现有材料不能确认每张图的身份，也不足以断言未来无法还原。
- **MLL23 的同源证据强于数量吻合。** [数据论文背景、方法和参考 16](https://doi.org/10.1038/s41597-025-06223-x) 点名 DinoBloom 曾使用这一资源。41,906 张去重后公开 41,621 张，同一细胞仍可能有不同焦面或裁图。按来源级接触处理。不能把它计作全新未见域，也不能直接断定公开的每张图都进入了某次训练。
- **同图多标注已有具体例子。** 本地核查显示 [BCCD](https://github.com/Shenggan/BCCD_Dataset) 的 364 张检测图全部与 [Backes 核掩膜包](https://github.com/arbackes/White-Blood-Cell-dataset) 共图。可关联框与核掩膜，上游许可和原训练逐图对应待核。两份标注不能当两次独立复验。[WBCAtt+](https://github.com/apple2373/wbcattplus) 的底图来自 Acevedo，训练用它会改变留出条件。[BM-Cells49](https://doi.org/10.6084/m9.figshare.33238200.v2) 有患者分组和轮廓，未标区域的完整性仍需按目标核实。
- **比较范围不能偷换。** 若只核到同一公开子集，能报告两套训练策略用了同一子集。与原版权重逐图等价需要另有证据。增加人工标签、增加原图、增加教师信息或训练量的收益各有不同解释。扩大数据的开源版与核心方法比较分开。

## 主要数字与版本更正

| 论文和原文位置 | 核对结果 |
|---|---|
| [HemaRAI 2026 补充 A.5](https://papers.miccai.org/miccai-2026-sat/supp/HemaRAI_001_supp.pdf) | +0.133 是用 Matek 标签微调通用 DINOv2-S 后，两个目标的宏 F1 增量差 0.281−0.148。不能当作 DinoBloom 的泄漏估计。附录紧接的重复矩阵报告了其他数值。目标 MLL23 的排名迁移难度和特定模型在哪个库得分最低是两个问题。 |
| [Kukuljan 等期刊版图 3](https://doi.org/10.1038/s41598-026-60372-6) | 每类训练 100 张时 Acevedo 加权 F1 为 0.87，每类训练 200 张时 MLL23 为 0.54。二者不能相减作为同一训练量的跨库跌幅。冻结骨干，仅训练两层分类头。与前一研究共享数据来源。 |
| [DINOv2 表 3](https://arxiv.org/pdf/2304.07193) | 单独加入 KoLeo，Oxford-M 检索 mAP 从 55.6 到 63.9，ADE20K 分割 mIoU 从 47.2 到 47.1。另一个消融中 iBOT 掩码目标使分割从 44.2 到 47.1。全局分散度与局部空间监督的作用不同。 |
| [SimDINO，ICML 表 2–3、图 4](https://proceedings.mlr.press/v267/wu25ar.html) | ADE20K 的 +4.4 个 mIoU 点为 ViT-B/16 的 DINOv2 与 SimDINOv2，32.5 对 36.9。COCO 的检测与训练稳定性比较是 DINO 与 SimDINO。不能据整套改动定位单一正则项。 |
| [NeCo，ICLR 表 2、4、7](https://proceedings.iclr.cc/paper_files/paper/2025/file/fbc9981dd6316378aee7fd5975250f21-Paper-Conference.pdf) | 回传用的是早期预印本。正式版 ViT-B/14 对 DINOv2 加寄存器版本，线性分割 COCO-Things 为 84.8→86.4，COCO-Stuff 为 59.3→64.1。作者在 A6000 上约 19 GPU 小时，不能当成本机耗时。 |
| [CrIBo 表 2](https://proceedings.iclr.cc/paper_files/paper/2024/file/cc8c6b9d89f7a898a29f58869b238e46-Paper-Conference.pdf) | 正确编号是 [2310.07855](https://arxiv.org/abs/2310.07855)，回传中的 2401.10665 指向无关论文。COCO 训练 300 轮的 ViT-S/16，VOC 线性分割 mIoU 为 DINO 43.9、CrIBo 61.0，机制含跨图对象对应。 |
| [DVT 图 1、表 2–4](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/11504.pdf) 与 [SINDER 表 2](https://arxiv.org/abs/2407.16826) | DVT 图中 32.75→54.32 是目标发现 CorLoc。表 2 的 DINOv2 在 VOC 语义分割为 83.60→84.84 mIoU。SINDER 的 +7.1、+6.3 是 CAUSE 无监督分割不加、加 CRF 的两种条件。它微调了骨干。 |
| [Registers 图 3–4](https://proceedings.iclr.cc/paper_files/paper/2024/file/0b408293619f725fd30162af057e531a-Paper-Conference.pdf) 与 [SER 表 2](https://proceedings.iclr.cc/paper_files/paper/2026/file/3be6511c8f56d0dca4b5ed59fdf9b2f4-Paper-Conference.pdf) | 2.37% 是所测 DINOv2-g/14 中范数超过 150 的比例。不能作为不同模型的固定阈值。SER 双视图 DINO 对照的 ImageNet-1k 线性 Top-1 为 67.37% 对 67.63%。几何等变证据没有验证着色差异。 |
| [病理中心研究式 1、表 2](https://arxiv.org/abs/2501.18055)、[玻片研究表 3、7](https://proceedings.mlr.press/v297/mishra26a.html)、[Kang 等 CVPR 2023](https://openaccess.thecvf.com/content/CVPR2023/html/Kang_Benchmarking_Self-Supervised_Learning_on_Diverse_Pathology_Datasets_CVPR_2023_paper.html) | 病理中能识别中心，染色归一化后仍可观察到同玻片相似性。该证据没有分离背景、患者构成和光学因素。比较四种自监督方法使用等效训练轮次，骨干有别。 |
| [Uni-Hema，CVPR 2026 §4.2](https://openaccess.thecvf.com/content/CVPR2026/html/Rehman_Uni-Hema_Unified_Model_for_Digital_Hematopathology_CVPR_2026_paper.html) | 已有正式论文与[公开仓库](https://github.com/intelligentMachines-ITU/Uni-Hema)。六阶段包括联合训练和针对检测、分割的专用微调。它使用 DINO-DETR，无法用来判断同标注预算下自监督预训练的胜负。 |
| [SparseDet](https://openaccess.thecvf.com/content/ICCV2023/html/Suri_SparseDet_Improving_Sparsely_Annotated_Object_Detection_with_Pseudo-positive_Mining_ICCV_2023_paper.html)、[ImPartial §2](https://papers.miccai.org/miccai-2026/paper/3854_paper.pdf)、[长尾噪声研究表 1](https://arxiv.org/abs/2408.03977) | 分别处理稀疏框、已知前景和背景涂鸦、长尾错标。三者缺失机制不同。[正例与未标注学习](https://arxiv.org/abs/1808.08755) 也有条件选择模型，并非全部要求完全随机选择。 |
| [SatDINO §3、表 2、8](https://arxiv.org/abs/2508.21402) | 文中从图像预测地面采样距离，明确写推理无需外部尺度元数据。它对血涂片的可迁移性未验证。 |

## 取证说明

回传自列 22 行检索记录，其中数据、代码各一行。按预埋的五篇题名对照，规范文献块仅命中一篇。该比例查的是附表覆盖，正文提到但没列块的也会漏计，不能等同于全部检索的召回率。已在本地补核 [DINO 的多视图定义](https://arxiv.org/abs/2104.14294)、[DINOv2 的拆项对照](https://arxiv.org/abs/2304.07193)、[iBOT 表 6](https://arxiv.org/abs/2111.07832) 和 [FastDINOv2 表 1](https://proceedings.neurips.cc/paper_files/paper/2025/file/30ef7106aa507365d26fa42c5b7143c3-Paper-Conference.pdf)。最后一篇中训练时间从 16.64 降至 10.32 个 L40S 卡日，干净集准确率由 77.8% 到 76.2%，ImageNet-C 错误指标由 56.5% 到 56.7%。速度、准确率和稳健性需分别解读。

18 条附表记录的书目已全部定位，14 条完整保留、4 条部分保留。另收录两篇正文引用的实证研究。保留级别表示用途，并不表示通读了每一段、复现代码或认可所有论断。论文和代码只核对影响判断的章节、表图与实现。原始回传保留版本差异和误引，以本页及文献库核对记录为准。
