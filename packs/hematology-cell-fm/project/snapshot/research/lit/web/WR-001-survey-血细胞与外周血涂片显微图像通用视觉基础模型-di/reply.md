# 血细胞基础模型跨数据集零微调泛化｜方向摸底

## 一、用七句话看清方向

血细胞基础模型已经能在外周血、骨髓和红细胞上提取有用特征，但把一家实验室训练好的判别规则直接搬到另一家，结果很不稳定 [01](https://papers.miccai.org/miccai-2024/230-Paper3584.html) [02](https://papers.miccai.org/miccai-2026-sat/HemaRAI_001.html) [05](https://papers.miccai.org/miccai-2025/0758-Paper4083.html) [06](https://arxiv.org/abs/2512.17930)。  
第一条路线用自监督学习减少对标注的依赖，难点在于区分“新队列有少量标签就能学好”和“新队列没有标签也能直接用” [01](https://papers.miccai.org/miccai-2024/230-Paper3584.html) [02](https://papers.miccai.org/miccai-2026-sat/HemaRAI_001.html)。  
第二条路线用统一模型处理分类、检测、分割和问答，现有结果覆盖面广，但任务间共享图像、训练阶段不同，逐项核查数据来源才能判断泛化 [04](https://openaccess.thecvf.com/content/CVPR2026/papers/Rehman_Uni-Hema_Unified_Model_for_Digital_Hematopathology_CVPR_2026_paper.pdf) [22](https://www.nature.com/articles/s41746-026-02905-x)。  
第三条路线把细胞核、胞质、颗粒和空泡变成可核验的形态指标，跨设备后遇到的困难包括看不清、标注定义不一致，以及模型只凭细胞类型猜属性 [13](https://proceedings.neurips.cc/paper_files/paper/2023/hash/9f34484e5b8d87f09cc58c292a1c9f5d-Abstract-Datasets_and_Benchmarks.html) [14](https://arxiv.org/abs/2605.19692) [15](https://papers.miccai.org/miccai-2024/020-Paper4180.html) [19](https://www.sciencedirect.com/science/article/pii/S0262885626001265)。  
第四条路线用生成模型或图文模型学习“长什么样”，已有直接外测的正例，也出现了换域后属性预测或描述明显失准的情形 [17](https://arxiv.org/abs/2601.03915) [18](https://www.nature.com/articles/s42256-025-01122-7) [19](https://www.sciencedirect.com/science/article/pii/S0262885626001265)。  
第五条路线把细胞汇总为患者结论，在这个层级，模型可能仍能把两组患者排开，却严重低估异常细胞的占比 [03](https://www.mdpi.com/2075-4418/16/24/4187) [24](https://journals.plos.org/digitalhealth/article?id=10.1371/journal.pdig.0000187) [26](https://www.nature.com/articles/s41467-023-39676-y) [27](https://www.nature.com/articles/s41375-026-02934-1)。  
**建议用固定源域分类头复现已知失效，再集中研究同一细胞换设备时哪些形态证据会丢失，这些错误是否在同一患者内同向累积。**

## 二、证据范围与判定标准

截至 2026 年 12 月 11 日，精选 35 篇，含 2 篇系统综述、4 篇专门展开同构映射的跨领域研究，另含通用细胞分割基础模型。按入库顺序编号，点击编号进入论文，文末每篇各有一条完整记录。检索覆盖 MICCAI 主会和卫星会议、CVF、NeurIPS、PMLR、arXiv、medRxiv、PubMed/PMC、期刊全文及作者发布页。关键词围绕血涂片、骨髓、自监督、固定分类头、外部验证、采集偏移、跨设备重拍、形态概念、细胞计数和多实例学习组合，并追查引用、代码与数据更正。这是面向选题的广泛阅读，未做系统综述式穷尽检索或跨论文效应量合并。

**阅读范围**　主文通读 25 篇，另 8 篇读了摘要及正文关键部分 [10](https://www.mdpi.com/2076-3417/16/23/11876) [13](https://proceedings.neurips.cc/paper_files/paper/2023/hash/9f34484e5b8d87f09cc58c292a1c9f5d-Abstract-Datasets_and_Benchmarks.html) [18](https://www.nature.com/articles/s42256-025-01122-7) [25](https://www.nature.com/articles/s41698-021-00179-y) [31](https://link.springer.com/article/10.1186/s43162-026-00746-4) [33](https://www.nature.com/articles/s41467-024-50613-5) [34](https://proceedings.mlr.press/v267/espinosa-zarlenga25a.html) [35](https://proceedings.mlr.press/v139/koh21a.html)，仅获得完整摘要 2 篇 [29](https://www.medrxiv.org/content/10.64898/2026.11.29.26369245v1) [30](https://www.sciencedirect.com/science/article/pii/S2666827026001829)。期刊短文 [27](https://www.nature.com/articles/s41375-026-02934-1) 无独立摘要，已读其主文及同作者异题预印本摘要。字段按任务包的三级来源记录，full-text 表示用过原文正文，后面明确写“主文通读”或“正文选读”。通读主文不代表读完独立补充文件。仅摘要两篇不引用性能细节。未实跑模型，未下载核验全部权重，未检查本地原始数据。论文表值、本文按表计算的差值、研究建议分开标示。

### 先弄清“零样本”指的是什么

| 判定 | 训练和选择规则 | 本报告怎么用 |
|---|---|---|
| 源域直测 | 在 A 上训练或微调编码器、拟合分类头和标准化、选阈值，锁定后逐张处理 B | 回答本课题核心问题。用源域样本库做近邻也可以 |
| 冻结后重新拟合 | 编码器不动，但在 B 的训练标签上拟合线性头、近邻库或聚合器 | 衡量特征能否在 B 上学好分类。可作为独立诊断对照 |
| 无标签适应 | 用 B 的整批图像算均值方差、拟合染色模板、产生伪标签或改参数 | 单列为适应。即使梯度为零，输入信息也多于单张直测 |
| 文本提示或新类别 | 用类别名称或描述读出预测，也可能对新类别推理 | 分开记录类别是否见过、属性监督是否见过、目标图像是否见过。固定五类跨医院属于新域旧类 |
| 同细胞重拍 | 保留患者和细胞身份，改变相机、显微镜或倍率 | 能控制病例组成。只在留出患者内部配对，所有视图随患者共同划分，不能当多家独立中心 |

每个结果另附两项判断。第一项查**预训练暴露**，分别标明已知参与、可疑或未知、按已公布清单排除，覆盖自监督、图文预训练、多任务训练和上游裁图器。第二项查**统计独立性**，按中心、患者、血片、视野、细胞、变体逐层说明。源域头固定可以和预训练见过 B 同时成立。即使作者明确留出 B，若没有原始图像清单，仍应保留对派生集和重复图的疑问。

## 三、基础模型与强基线到了哪一步

| 方向 | 已有证据与边界 | 对本项目的取舍 |
|---|---|---|
| DinoBloom [01](https://papers.miccai.org/miccai-2024/230-Paper3584.html) | 由 DINOv2 继续自监督，覆盖外周血和骨髓。表2 的 S 版在 Acevedo 线性探针 wF1 90.1、平衡准确率 84.5，表3 骨髓 21 类为 85.7、71.4，单位为百分数。Acevedo 排除在预训练外，论文没有以另一来源训练好的同一分类头证明这两组数可直迁 | [官方代码与四档权重](https://github.com/marrlab/DinoBloom)。优先 S/B 和同尺寸 DINOv2。图3 的主成分着色只提供定位线索 |
| RedDino [05](https://papers.miccai.org/miccai-2025/0758-Paper4083.html) | 红细胞专业模型，预训练也含白细胞。表1 在 Elsafty 四来源轮换单源训练、另三源测试，Base 平衡准确率 89.3±4.7%。配方开发用过来源 1→2 | [三档权重](https://github.com/Snarci/RedDino)。在白细胞外测中偶尔领先，可用于检验“专业方向越近越好”的假设 |
| CytoDINO [06](https://arxiv.org/abs/2512.17930) | DINOv3 加低秩微调和谱系约束。表2 骨髓 21 类加权 F1 88.2%、宏 F1 76.5%。§4.6 合并输出后直测 Raabin Test-A 五类准确率 86.3% | 提供骨髓到外周血的正例。需重建相同五类的源端成绩，才可量化损失。完整映射和代码未核得 |
| Uni-Hema [04](https://openaccess.thecvf.com/content/CVPR2026/papers/Rehman_Uni-Hema_Unified_Model_for_Digital_Hematopathology_CVPR_2026_paper.pdf) | 表1 报 Raabin/BMC 分类 F1 98.8/86.2，LeukemiaAttri H 100× C2 检测 mAP50 49.8、形态 F1 75.8，六集平均 Dice 91.7，表内 TransNetR 为 93.7。表2 的 WBCAtt 形态宏 F1 为 91.6 | [公开分类脚本](https://github.com/intelligentMachines-ITU/Uni-Hema/blob/main/uni_hema_Scc.py)会在有标注训练集上拟合逻辑回归。表2 标为未见集，但 §4.1 列举了部分同名数据，WBCAtt 还涉及问答构造。要逐阶段核清，暂不整表认作直测，也不据此断言泄漏 |
| CytoDiffusion [18](https://www.nature.com/articles/s42256-025-01122-7) | 扩展数据表1，Raabin→LISC 准确率 0.854±0.030，同表 EfficientNetV2-M 为 0.738±0.051。CytoData→PBC/Bodzas 为 0.870/0.765。训练时已考虑 Bodzas 的倍率差 | [代码](https://github.com/CambridgeCIA/CytoDiffusion)。生成式分类是有竞争力的对照，文中平均约 1.8 秒/图，短周期仅借外测设计 |
| WBC-CLIP、HemBLIP、Lingjian [19](https://www.sciencedirect.com/science/article/pii/S0262885626001265) [17](https://arxiv.org/abs/2601.03915) [22](https://www.nature.com/articles/s41746-026-02905-x) | 分别覆盖提示词读属性、生成描述、跨任务实验室形态分析。Lingjian 表2 把 LISC 排除在作者后训练之外，已给定五个选项，准确率 0.755、宏 F1 0.791。表1 的 Raabin 宏 F1 0.9788 属另一训练协议 | 先对比 [WBC-CLIP](https://github.com/unica-visual-intelligence-lab/WBC-CLIP) 的属性口径。Lingjian 用专有数据，且[公开模型卡](https://huggingface.co/LingJianAI/Lingjian-1.0-Chat)与论文基座名称不同，只作证据 |
| GenBloom [07](https://papers.miccai.org/miccai-2026/0418-Paper5759.html) | 在细胞之上学习整名患者的表示，再对齐遗传信息。表3 的 AML-Hehr 五分类，GenBloom-V 初始化、随机初始化、均值池化对应平衡准确率 0.83、0.82、0.78，前两项都含后续对齐 | [官仓](https://github.com/marrlab/GenBloom)。院内 1,634 人预训练无法按全公开条件重建。外域检索和本地监督分型回答不同问题 |

表中保留各论文原始量纲。加权 F1 容易被常见类主导，宏 F1 平均各类的 F1，平衡准确率平均各类召回。不同论文可能另定义“宏 F1”，见下文 [19](https://www.sciencedirect.com/science/article/pii/S0262885626001265)。即便都写 F1，标签集合、平均方式、分母不同也不作横向排名。

## 四、直测到底掉多少，原因知道到哪一步

### 4.1 同一训练规则下，五类白细胞也能大幅失效

最值得先读的是 MICCAI 2026 **HemaRAI 工作坊**的 [02](https://papers.miccai.org/miccai-2026-sat/HemaRAI_001.html)，复核用[含附录的预印本](https://arxiv.org/abs/2608.25148)。§3–4 用 Acevedo 的 BloodMNIST 224 像素版本，取中性粒、淋巴、单核、嗜酸粒和嗜碱粒五类，图像级分层 70/30，五次源域划分。冻结编码器，只用源训练特征拟合标准化和 L2 逻辑回归，锁定后直测。下表摘自表1，单位为宏 F1，末列是本文按已发表的三位小数计算的**绝对百分点**。

| 编码器 | 源内 | Matek | MLL23 | Raabin | 源内到 Raabin 损失 |
|---|---:|---:|---:|---:|---:|
| DinoBloom-S | 0.995 | 0.613 | 0.671 | 0.341 | 65.4 |
| DinoBloom-B | 0.997 | 0.635 | 0.553 | 0.448 | 54.9 |
| DinoBloom-L | 0.997 | 0.648 | 0.552 | 0.385 | 61.2 |
| DINOv2-B | 0.991 | 0.595 | 0.650 | 0.444 | 54.7 |
| RedDino | 0.994 | 0.544 | 0.704 | 0.450 | 54.4 |

**原文显示了三件比平均掉点更有用的事。**

1. 排名随目标和读出方式改变。DinoBloom-L 在 MLL23 排 15 个编码器中的第 10，同一模型在 Matek 却领先表中其余模型。作者以 MLL23 为重点讨论排名翻转，但这组 DinoBloom 的最低绝对分出现在 Raabin。附录 A.15 的 12 个有向迁移中，线性头下有 8 个首位改变，排名相关系数中位数为 0.45，1 近邻为 0.65。这不意味着近邻本身总能获得更高 F1。
2. 失败集中在特定边界。附录 A.6 中 DinoBloom-B 对 MLL23 淋巴细胞的召回仅 16%，57% 被判成中性粒细胞，同图上的 DINOv2-B 召回为 82%。A.1 中同类内部仍能以平均 0.990 准确率识别来源，但来源可辨度和模型掉点的秩相关约 −0.09，未显著。**能识别设备，不足以证明模型做类型决策时依赖设备。** 来源分类也无法区分同源的染色、裁框、疾病谱和设备。
3. 置信度也坏了。附录 A.13 的 15 个编码器平均预期校准误差 ECE 由 0.004 升到三个目标平均 0.348，仅源域温度标定后为 0.315。利用目标批次的类别平衡重标准化 CBR 为 0.290。A.12 在 270 个编码器与先验情形组合中仍有 29 个变差。故不能把 CBR 混入直测，也不能忽略患者的真实细胞构成。

**证据上限。** [01](https://papers.miccai.org/miccai-2024/230-Paper3584.html) §2–3 明确留出了 Acevedo，自监督训练涉及 Matek、Raabin 的数据。内部 INT 记录 41,906 张，[02](https://papers.miccai.org/miccai-2026-sat/HemaRAI_001.html) 据规模、机构及数据说明将其对应到 [MLL23](https://zenodo.org/records/14277609)。这是强同源线索，尚无逐文件哈希对照。上表足以支持固定源规则迁移困难，不能给出完全未见目标的无偏估计，也不能证明预训练暴露必然抬高分数。反向迁移至 PBC 值得保留，前提是移除 PBC 的所有派生训练数据。

### 4.2 有些目标几乎不掉，另一些目标会整类漏掉

- **方向特异性。** [10](https://www.mdpi.com/2076-3417/16/23/11876) 表7和 §3.2 在相同五类上，WBCBench 训练的 ConvNeXt-Tiny 从 0.97526 到 PBC 0.9650、Raabin Train+Test-A 0.7076，分别下降约 1.03 和 26.77 个百分点。RETFound 的对应三项为 0.96825、0.8734、0.4408。架构和预训练同时变化，不能把成败单归于预训练器官。
- **病种与来源完全绑定。** [12](https://arxiv.org/abs/2608.10657) 表8–9 中，ALL 和 AML 在训练时各自只来自一个来源。DinoBloom-B 线性头从随机划分到留出 ALL-IDB2 和 AML-Cytomorphology，ALL 召回 0.9988→0，留域准确率仍有 0.9620，宏 F1 只有 0.4903。这是拆分与病例分布共同变化的警示。只要来源和病种没有交叉，便很难凭相关性找出模型依赖了哪种背景。
- **同一网络也可能因实现改变而大幅变化。** [08](https://arxiv.org/abs/2303.01777) 表2 和补表4 中 Raabin→LISC 的 ResNet50 准确率从源内 98.53% 变为 23.11%，采用组归一化的版本外测 73.07%。这支持检查运行统计量、预训练和归一化的交互。ViT 使用不同归一化机制，不能直接套用这一解释。
- **上游染色归一化也可能见过目标域。** [11](https://papers.miccai.org/miccai-2026-sat/HemaRAI_002.html) 表2 的 87.47% 取自两个目标、每个目标三种微调量的六格平均。只取 No FT 列，无归一化到 THMS-CL，Raabin 的 F1 为 2.32%→85.40%，Munich 为 70.31%→71.56%。前者参与过风格转换器训练，后者是第三个来源。后者仅增 1.25 个百分点，且缺少多次运行的区间，不能把全部收益外推到未见中心。表1 还显示 Raabin 没有有核红细胞，需复核平均类别集合。
- **长尾会放大误读。** [09](https://arxiv.org/abs/2604.10797) 比赛表4 中前十队平均分叶中性粒 F1 0.984，杆状中性粒 0.423，浆细胞 0.150。单中心挑战可用于发现难类，不能直接证明外部泛化。

### 4.3 最接近拟议课题的工作已经延伸到了病人计数

[03](https://www.mdpi.com/2075-4418/16/24/4187) 于 2026 年 12 月 9 日发表。它的重要性在于，作者把按图划分、标签差异、不同来源合并、同细胞重拍和患者级计数放在了同一研究中。下列结果来自不同分支，务必分开。

| 分支与位置 | 原文结果 | 能支持的结论 |
|---|---|---|
| KU-Optofil 划分，§4.1 | 13 类宏 F1 按图 0.859、按患者交叉验证 0.749。限制到两者共有的 5,640 张，差值为 +0.065，95% CI 为 0.013–0.116 | 部分乐观偏差在相同测试图上仍存在。另有 3,204 张患者未知图留在训练，残余重叠不能排除 |
| KU 单源，表2 | DinoBloom-B 在源端微调后到 Bodzas/DeepAPL 的宏 F1 中位数 0.83/0.44，冻结线性头为 0.78/0.47 | 是否值得微调取决于目标。此表按源与各目标的类别交集评价，横向差值混有类别难度 |
| 七源训练，表3 | 固定八类，目标为 KU 时宏 F1/原始细胞召回 0.687/0.123，DeepAPL 为 0.684/0.948，Bodzas 为 0.927/0.922 | 各折训练来源不同，整体近似的两折可以有完全不同的关键类召回。合并来源在 35 项微调比较中赢了 29 项，仍不能保证每一类 |
| 八源冻结特征加线性头，§3.2、§4.9 | LeukemiaAttri 标注视图有 47 人、7,622 个入选白细胞，其中 4,282 个原始细胞。六类宏 F1 0.297，原始细胞召回 0.280，阳性预测值 0.89 | 此处用已有框得到的细胞分类。漏判原始细胞与检测器找不到细胞必须分开 |
| 同一分支聚合至患者，§4.9 | 急性与慢性分组 AUROC 0.97，但以模型定义的分母算，原始细胞比例平均低估 37 个百分点。全标注细胞统一作分母，平均低估 40 点 | 验证的是入选细胞的比例。47 人中仅 6 名慢性病例，排序估计不稳定，不能外推到常规全血片计数或诊断阈值 |

**已有干预证据。** [03](https://www.mdpi.com/2075-4418/16/24/4187) 在上述标注视图上把 22.7% 的原始细胞误分为反应性或变异淋巴细胞，24.2% 误分为淋巴细胞。删去源端反应性或变异淋巴细胞类，标注视图召回增加 0.053，另一采集条件却下降 0.162。裁框长边倍率由 1.7 提至 2.5，标注视图召回从 0.280 降至 0.210。前者提示标签竞争和采集存在交互，后者同时改变背景量与目标分辨率。其中 KU 是先观察到异常再提出解释的中心，不能作为独立确认。文中也已讨论红细胞相对尺度、细胞核面积和胞质宽度等方向。

**选题判断。** 只做“冻结模型会掉点”“多源训练是否有用”“换设备后原始细胞比例是否改变”都与 [02](https://papers.miccai.org/miccai-2026-sat/HemaRAI_001.html) [03](https://www.mdpi.com/2075-4418/16/24/4187) 高度重叠。还有价值的检验是，给定细胞身份和参考类型，哪个局部结构的可见性改变了，模型会沿哪条错误路径跨过分类边界，修正该属性能否在留出患者上挽回比例误差。


## 五、从形态、检测和分割走到患者

### 5.1 哪些形态能直接跨集测

[13](https://proceedings.neurips.cc/paper_files/paper/2023/hash/9f34484e5b8d87f09cc58c292a1c9f5d-Abstract-Datasets_and_Benchmarks.html) 为典型白细胞标注 11 种属性，ResNet50 在表1 中平均宏 F1 为 91.20%，核形仅 76.13%。[14](https://arxiv.org/abs/2605.19692) 在同源图像上加入像素监督，表7 采用真值掩码时核形 78.14→82.53、空泡 90.09→96.85，表8 平均宏 F1 从无掩码 91.62 到真值掩码 92.98、预测掩码 92.32。**按原表计算，真实推理条件下的域内增益为 0.70 个百分点。** 这并未证明增益可以跨设备保留。表12 的 99.70→56.44/74.20 对应 PBC→Raabin/SciRep 的**细胞类型**，附录 D.2 的骨髓实验另用了适应。

[16](https://papers.miccai.org/miccai-2024/415-Paper1786.html) 又走了一步，用专家对属性重要性的判断约束分类器。表1 同一个 ViT-B/16 加 MLP，加入知识后 PBC 类型宏 F1 99.72→99.63，SciRep 76.39→80.15，Raabin 43.64→49.75。说明域内略降和外测上升可以同时出现。此处仍缺少外域中间属性是否预测正确的证据。

**已经有人直接测过属性。** [19](https://www.sciencedirect.com/science/article/pii/S0262885626001265) §3.1、§5.1 和表3 用 WBCAtt 的形态信息训练图文模型，再以候选描述直测 LeukemiaAttri 高价高倍子集。表2 包含类型及 11 个属性，表3 仅含 5 个二选一项目。下表是同一 ViT tiny 的读数，保留表中原名义，不计算不等价标签的差值。

| 属性 | WBCAtt 表2，% | LeukemiaAttri 表3，% | 复现前需要解决的定义差异 |
|---|---:|---:|---|
| 大小 | 65.96 | 59.24 | [15](https://papers.miccai.org/miccai-2024/020-Paper4180.html) 图2 有小、中、大三档。先查中档是排除还是合并，核对相对尺度 |
| 核形 | 40.17 | 46.27 | 六种形状与规则/不规则两档指向不同问题。正常分叶不能默认合并为异常 |
| 染色质 | 49.12 | 73.61 | 两边均为二类，但致密度与开放/粗糙的语义和判读阈值需核对 |
| 胞质空泡 | 47.83 | 44.16 | 出现任意空泡和明显空泡的阳性定义不同，需核对小空泡及看不清的处理 |
| 胞质颜色或嗜碱性 | 56.56 | 40.36 | 源端三类颜色，目标两档嗜碱性。缺少可靠转换时各自独立报告 |

[19](https://www.sciencedirect.com/science/article/pii/S0262885626001265) 在源端平均最高的是 ResNet50，外测最高为 ViT tiny，五项平均 52.72%。其式12 先平均精确率和召回率再算调和均值，通常不等于逐类 F1 的算术平均。建议按论文公式及常用宏 F1 两种实现同时复算。另一个陷阱是把五项检索的 Hit@3 当作五项逐细胞准确率。

[17](https://arxiv.org/abs/2601.03915) 表2 的 HemBLIP Full 核形描述准确率从 77.38% 降到 7.91%，同表 MedGemma Base 为 56.62%→65.68%。外测的 507 张图混有其他来源和 LeukemiaAttri 的低成本设备视图，且结果依赖模型有没有说出该属性、正则能否抽取。**研究推断**是需要对同一批图分别测直接属性头、语言生成和文本解析，才能知道失效发生在视觉端还是输出端。核形、染色质、空泡都属于形态证据，现有标注并不足以验证任意细胞器的分子功能。

### 5.2 切开检测、分割、属性三种错误

| 证据 | 能够回答 | 仍需补的对照 |
|---|---|---|
| [15](https://papers.miccai.org/miccai-2024/020-Paper4180.html) 表2–4 与[补充表1](https://papers.miccai.org/miccai-2024/supp/4180_supp.pdf) | H 100× C2 内 YOLOv5x 的 mAP50–95/mAP50 为 26.3/44.2。H→L 100× C2 的仅源 YOLOv5 为 11.0/25.5，ConfMix 为 12.6/33.5。域内 AttriDet 的核形/空泡 F1 为 95.9/29.1 | 表3 的源模型未在行名明确同一 x 版本和权重，故不精算配对差值。ConfMix 使用了目标图像。检测文献中的 DINO 检测器与 DINOv2 自监督编码器也需区分 |
| [20](https://www.mdpi.com/2313-433X/11/11/386) 附录 F.1 表 A8 | 固定训练于 Raabin，整细胞 Dice 对本域、CellaVision、JTSC 分别为 0.9119、0.7822、0.3575，反向 JTSC→Raabin 为 0.3937 | 存在视野、细胞数、裁图与标注风格变化。推理输入在正文和附录表述有歧义，未证实使用真值。它提供分割失效线索，不能推出 DinoBloom 分割会掉同样多 |
| [14](https://arxiv.org/abs/2605.19692) 表4 与 [21](https://www.nature.com/articles/s41597-025-05980-z) 表3 | 前者 SwinT-Mask2Former 平均 IoU 92.81%，空泡 IoU 80.03%。后者 TXL-PBC 混合划分 YOLOv8s 总体 mAP50 0.978、mAP50–95 0.864 | 前者需要跨设备独立像素标注，后者需要按母库留一。白细胞、红细胞、血小板三类检测与细粒度白细胞分型的难度不同 |
| [23](https://www.nature.com/articles/s41592-025-02879-w) 扩展图4 与 [22](https://www.nature.com/articles/s41746-026-02905-x) 表3 | CellSAM 留出 LIVECell 的实例 F1 为 0.40，Lingjian 对 Raabin 全视野的定位 F1@0.5 为 0.857 | 前者是非血涂片，后者是集内随机划分。真实框提示、自动框提示、完全自动单列，匹配阈值和未检出实例必须一致 |

[15](https://papers.miccai.org/miccai-2024/020-Paper4180.html) 的 **H 100× C2** 是 HD1500T 专家标注视图，C1 是手机，低价显微镜的 C2 使用另一相机。换 H/L 的 C2 时，相机也换了。H-C1 与 L-C1 相比能更好控制手机型号。原始标注经单应变换转移并核查，[补表](https://papers.miccai.org/miccai-2024/supp/4180_supp.pdf)列 H 100× 约 7,800 个白细胞，L 100× 约 4,800 个。**不能假定每个细胞在 12 个条件下都可见且有相同标识。** 正文列七项属性，[仓库](https://github.com/intelligentMachines-ITU/Blood-Cancer-Dataset-Lukemia-Attri-MICCAI-2024)的 YOLO 标签示例在框后列六项，表4 的 N 写作 Nucleus，图示还出现 Nucleolus。先逐列核验取值与缺失值，不确定的列不纳入主终点。

**建议评测三个分母。** 一是所有参考框对应的裁图，测理想定位时的属性识别。二是按固定 IoU 一对一匹配的预测框，测给定已检出后的属性误差。三是全部有参考标注的目标，报告“检出且属性正确”的比例，另报未匹配预测框和误检。对同一视野的配对分析还要单列可见覆盖率，只保留两端可见者会偏向清晰、较大的细胞。


### 5.3 患者级分型里，信息和偏差会同时累积

- **类型预测之外，形态是否有增量价值？** [26](https://www.nature.com/articles/s41467-023-39676-y) 的 Haemorasis 提取核与细胞的特征，汇总均值、方差或形态群比例。图3a 相关正文报告的 89.7% AUC 来自 MLL 内部五折、形态加血常规的 MDS 遗传亚型任务。图7 的疾病模型从 MLL 到 CUH2，白细胞检测器用过 CUH1。CUH2 内不同病例组制片方法也有区别。可借用[公开中间结果](https://github.com/josegcpa/wbs-prediction)，不能声称从检测到诊断均未见过该中心。
- **队列筛选影响难度。** [24](https://journals.plos.org/digitalhealth/article?id=10.1371/journal.pdig.0000187) SCEMILA 的 PML::RARA 五折 F1 为 0.86±0.05，排除了原始粒、早幼粒和中幼粒三者合计低于 20% 的 AML 病例。不是所有患者都会呈现大量典型细胞。专家只对四名判对患者重点复核，注意力高并不保证对所有人都有相同诊断意义。[25](https://www.nature.com/articles/s41698-021-00179-y) 的同院跨时间验证中，整名患者的 MIL AUROC 为 0.861，单用早幼粒比例为 0.611。2018 年前入组者均为 APL，需按时间检查模型是否依赖染色批次。
- **任务粒度决定数字含义。** [27](https://www.nature.com/articles/s41375-026-02934-1) cAItomorph 内部八类准确率 0.72，恶性二分类 AUC 0.97。对 AML-Hehr 的恶性二分类 AUROC 0.99 来自同一家 MLL 实验室的另一时期。美国 APL-AML 全是 AML，恶性检出敏感度 1.0 无法说明特异度，急白敏感度为 0.76。公开 409 人是内部测试部分，院内 1,634 人训练集未随文发布。
- **复杂聚合未必占优。** [28](https://papers.miccai.org/miccai-2026/0839-Paper3611.html) 表3 在 APL-AML 和 DinoBloom-S 上，标准注意力 MIL 与标准 QG-MIL 的患者宏 F1 均为 59.01%，标准差分别为 6.8 和 14.7，较深版本为 69.51±5.1%。各队列另训，五个折模型共享一个测试集。另有 [29](https://www.medrxiv.org/content/10.64898/2026.11.29.26369245v1) 直接检验外部设备与重训聚合器，仅核到摘要，列作需跟踪的重叠工作。
- **综述的外推上限。** [30](https://www.sciencedirect.com/science/article/pii/S2666827026001829) 摘要指出纳入研究共用同一基准。不同算法的论文数量不能替代独立队列数。[31](https://link.springer.com/article/10.1186/s43162-026-00746-4) 正文在所纳入的 40 项血液学多模态研究中仅发现 5 项独立外部验证。该比例只描述其综述范围。

**哪个任务最容易掉点？** 现有证据最完整的是固定头五分类，最值得警惕的是少数异常类召回和患者定量。整细胞分割有接近失效的组合，检测也有同涂片换设备的直接负例。属性已经出现外测低分，但输出语义和类别数常变。患者级有保留排序的例子，也有外测困难的线索。当前无法把 Dice、mAP、属性宏 F1 和患者 AUROC 排成一张掉点榜。若要比较，可在同一组留出患者上给出每个任务独立的配对差值、置信区间和错误数，避免造一个综合分数。

## 六、四个可以移植的跨领域实验

下表左列是原研究，右两列是本项目的推演。重点是保留问题的数学结构，未假设这些方法已在血细胞上验证。

| 研究与原始结构 | 对应到血细胞 | 具体检验与失败判据 |
|---|---|---|
| [32](https://arxiv.org/abs/2507.22092) ScanGen，肺组织病理。一个标本 i 在多个扫描仪 d 上观测为 x(i,d) | 换成同一患者、同一细胞的多次采集，比较固定模型的输出 s(i,d) | 同时报患者内设备间绝对差、跨设备翻转率和每域正确率。表2 的一个模型变异系数从 0.265 降至 0.214，AUC 却从 0.834 降至 0.828。预测接近零时不用变异系数作唯一指标 |
| [33](https://www.nature.com/articles/s41467-024-50613-5) JUMP Cell Painting，同一扰动在不同实验批次重复 | 条件于类型 y 后，考察特征 z 中能否识别设备 d，以及能否识别同型内属性 a | 用只在诊断阶段拟合的设备探针测 d，用按患者分组的属性预测测 a。若设备更难辨且形态也丢失，校正失败。联合读取目标数据的批次校正只能放在适应组 |
| [34](https://proceedings.mlr.press/v267/espinosa-zarlenga25a.html) MixCEM，鸟类等概念模型。属性概率可额外编码背景或标签 | 形态概率可携带类型和来源，人工改正一个属性未必纠正病人结果 | 等容量比较硬属性、软概率、附加残差，依次用真值替换单个属性，记录原始细胞召回和患者比例误差。加入等量随机替换、同类内置换作负对照 |
| [35](https://proceedings.mlr.press/v139/koh21a.html) WILDS，相机陷阱、组织病理等场景的固定训练和固定测试 | 记 M(A,B) 为 A 训练、B 测试的高优指标。固定训练差为 M(A,A) − M(A,B)，固定测试差为 M(B,B) − M(A,B) | 前者回答部署损失，后者用同一 B 测试集估计本地监督能挽回多少。只有后者用到 B 训练标签，须另划 B 训练患者，控制样本量并锁定直测预测后再做 |

## 七、最容易把结论做反的环节

| 常见假设 | 核查结果与执行规则 |
|---|---|
| 名称不同即可独立外测 | [PBC/Acevedo](https://doi.org/10.17632/snkd93bnjr.1) 与 BloodMNIST、WBCAtt、WBCAtt+ 存在母子关系。[21](https://www.nature.com/articles/s41597-025-05980-z) TXL-PBC 来自 BCCD、BCDD、PBC、Raabin。任一母库留出时，连同它在混合库、分割器、问答数据、检索库中的衍生样本一起排除 |
| 划分文件字段名就是患者身份 | [09](https://arxiv.org/abs/2604.10797) 论文与[发布版数据卡](https://huggingface.co/datasets/Xin-Tian/wbcbench2026/blob/main/README.md)有明确差异。patient_hash 对应一张血片。493 例中可关联的 340 张来自 277 人，至少 24 人跨划分，另 153 张不能关联。降质图按 original_image_id 绑定。赛后复核 341 张，改标 257 张、移除 10 张，测试数 16,477→16,467。冠军用测试伪标签，勿作纯直测基准。发布版需要申请非商业使用，不作为主线依赖 |
| 官方给出的样本数总能相加 | [13](https://proceedings.neurips.cc/paper_files/paper/2023/hash/9f34484e5b8d87f09cc58c292a1c9f5d-Abstract-Datasets_and_Benchmarks.html) 写 6,179+1,030+3,099，比 10,298 多 10。[14](https://arxiv.org/abs/2605.19692) 写 6,169+1,030+3,099。依官方 CSV 做文件级交叉核对。[01](https://papers.miccai.org/miccai-2024/230-Paper3584.html) §2 的 Hehr 为 189 人、81,214 张，§3 却为 242 人、101,949 张。当前 [TCIA](https://www.cancerimagingarchive.net/collection/aml-cytomorphology_mll_helmholtz/) 与前一口径一致，需要公开实际纳入清单 |
| 对每张图去重即可 | 先用原始文件哈希，再用解码像素哈希、近重复检索和人工抽查识别压缩、镜像、重复裁图。多焦面 [Park](https://doi.org/10.6084/m9.figshare.c.6844605) 按原始细胞绑定。同一病人的多片和同一视野的不同设备不能分散到训练测试两侧。元数据缺失时只声明可证明的隔离层级 |
| 只要不用目标标签就能称直测 | 目标集颜色模板、批次统计、动态类先验、测试伪标签均增加输入信息。预先固定的每图变换可以保留。按目标榜单选模型、阈值、提示词、分辨率或删类策略，已把该目标变成开发集 |
| 所有类别都可统一成五类 | 预先列出原始标签、合并规则和未覆盖类。明确杆状与分叶是否合并、非典型淋巴细胞去向、哪几种细胞算原始细胞。缺标保留为未知，不当作负例。主表固定标签集和缺类规则，另表报告逐域交集及覆盖率 |
| 性能上升就证明学到了细胞核 | 只保留背景、仅用类型、只用细胞数、仅用设备或来源分别做对照。真值掩码只作诊断上限。固定细胞占图比例，再分别改变背景范围与有效分辨率，检查遮挡本身制造的边缘伪影 |
| 模型分数可以按细胞数估计精度 | 患者是重抽样单位，同人所有设备与细胞共同进入一次抽样。另报每位患者等权与逐细胞汇总。没有患者标识时按能确认的最高层级聚类，明示不确定性。固定两三台设备的置信区间不代表新医院总体 |

**最低限度的数据台账。** 每个原始来源记录版本、许可、文件哈希、母库、中心、患者、血片、视野、细胞、设备、倍率、焦面、框与掩码来源、标签字典、预训练暴露、划分及排除原因。先查原始目录，再从头生成清单。不要将旧文件夹名、类别名、医院、患者编号或诊断字符串送入模型。设备按真实型号核对，避免把 [03](https://www.mdpi.com/2075-4418/16/24/4187) 的自然语言相机次序直接当作 [15](https://papers.miccai.org/miccai-2024/020-Paper4180.html) 的 C1/C2 编号。


## 八、在两张 3090 上，如何把问题收敛到一篇论文

以下为研究建议与预算估计，均未实跑。**主线先做同细胞跨设备的细粒度形态误差与患者级偏差，独立跨数据集只验证标签可对齐的终点。** 不要求从头训练大模型，也不依赖私有队列、无法公开取得的中间结果或远程模型接口。

### 8.1 三个互相独立的评价协议

| 协议 | 允许使用的数据和操作 | 主结果与停止条件 |
|---|---|---|
| A．复现与排错 | 按 [02](https://papers.miccai.org/miccai-2026-sat/HemaRAI_001.html) 用 Acevedo/BloodMNIST 五类训练，Matek、MLL23、Raabin 分开测。优先 DinoBloom-S/B、DINOv2-S/B，224 像素，源训练均值方差、逻辑回归 C=1 和 1 近邻。先用一个随机种子查实现，再五次划分 | 报宏 F1、平衡准确率、逐类召回、混淆矩阵和 ECE。完整版本、样本过滤和输入不一致时只称近似复现。该组用于开发，不能同时作新方法的盲测 |
| B．跨数据集直测 | 在 WBCAtt+ 上训练属性头，固定词义和阈值后直测 LeukemiaAttri。比较无掩码与源训练预测掩码。属性定义有歧义时，只保留有明确对应的项目。另可用 [KU-Optofil](https://doi.org/10.5281/zenodo.17333317) 训练类型头，整库留出 [Bodzas](https://doi.org/10.6084/m9.figshare.c.6612970.v1) 或 [Park](https://doi.org/10.6084/m9.figshare.c.6844605) | 先核对原始标签交集、缺失类和预训练清单。做不到属性对齐便报告缺口，不能通过观测目标分数挑二分规则。仅在含相同定义原始细胞的数据上估算其比例 |
| C．同实验室配对 | [15](https://papers.miccai.org/miccai-2024/020-Paper4180.html) 内部按患者分组，训练与验证只用源设备 H 100× C2。留出患者的参考图与其余三种 100× 重拍图均只作测试。另设在这些患者上完全不训练的 B 协议预测 | 同一细胞前后错误、可见覆盖率、患者内偏差。此协议隔离了部分采集因素，不能称独立医院。若细胞无法一一匹配，降级为视野级或患者级配对，取消细胞因果解释 |

**执行顺序很重要。** B 的模型和标签映射在打开最终目标结果前封存。若 C 的数据开发会影响 B，先按患者隔离发现集与确认集，并在报告中把已用于开发的实验标为已见中心。若宣称某中心从未见过，就在其他中心完成全部设计，最后一次性执行外测。任何在 B 上重训分类头、目标标准化或标签校准的操作都放到单独实验。所有模型用同一批测试病例。

**可重复的最低配置。** 记录每个权重的来源与哈希、模型版本、通道顺序、缩放与裁剪、令牌池化、评估模式和随机种子。DinoBloom 的 224 像素统一比较与 518 像素敏感性分析应使用相同图像子集，不能拿论文附录的小样本结果减主表全量结果。全公开约束下只采用已发布且能核实来源的权重。若要求连预训练语料也能逐图追溯，增加一个仅用已核验公开源图从随机初始化训练的小型网络对照，来源不明的基础模型结果仅作参照。

### 8.2 最值得先验证的机制

**第一步，测清模型是否真的读了属性。** 用源端学到的“给定细胞类型时最常见的属性”作对照。用真实类型构造的是诊断性对照，用预测类型构造的是可部署对照。对每个类型分别报告阳性率、阳性患者数、属性宏 F1 与平衡准确率。只在源训练集中同一类型内打乱属性再训练，保留类型和属性的边际关系。若打乱后性能几乎不变，先检查标签是否本来就缺乏同型内变化。无两种取值的层不强算区分能力。

在 C 中，配对前预先规定视野编号、单应变换、框中心距离与重叠判据，一对一分配后盲审样本。对可见性差的细胞分别记录“无法确认匹配”和“已匹配但属性看不清”。从高质量视图转移的标注只代表参考状态，不能证明低质量图仍可读。若缺少独立可见性判读，结论限定为对参考属性的预测稳定性。

**第二步，定位哪种变化影响了决策。** 对同一细胞在两设备的源标准化特征，记差向量为 Δz。源线性分类头的真实类 y 与竞争类 k 的分数差变化恰为

$$
\Delta m_{y,k}=(w_y-w_k)^\top\Delta z .
$$

在参考图预先选定竞争类，或预先指定原始细胞对淋巴细胞。比较总位移、沿该方向的投影及正交分量，逐个记录保持正确、正确变错、错变正确、持续错误。投影与分数的关系是代数恒等式，不能当作新发现。可检验的内容是，**哪些源端可定义的区域或形态变化，能预测留出患者上有害投影的方向和幅度**。用等面积非目标区域、同类型异细胞错配、固定细胞像素尺度和不同背景范围对照。人工遮挡、替换属性只说明模型依赖关系，无法直接证明疾病机制。

**第三步，检验误差能否解释患者偏差。** 对每人固定相同的 N 个参考细胞，二值硬计数时有

$$
\widehat{p}-p=\frac{FP-FN}{N}.
$$

把假阳性与假阴性按参考类型、具体属性和设备拆开。报告每人有符号偏差、平均绝对误差、差值对均值图和配对置信区间，再单列排序 AUROC。一个始终把比例压缩到原值一半的系统仍可保持相同排序。若算法会剔除细胞，再给出统一分母与算法自身分母两套结果。若用概率加总，则直接求每个细胞的预测概率减真实标记的均值。患者内同方向的错误不会随细胞数增加自动抵消。

**如何验证属性是否参与了错误。** 在协议 C 的源训练患者上用交叉拟合生成属性概率，再训练仅靠这些概率区分原始细胞的简单分类器。将其与直接基于图像特征的分类器并列。测试时只在分析分支逐项代入参考属性，比较每位患者的比例绝对误差变化及假阳性率。只有前者有可替换的属性输入。不能把平行探针的纠错收益当成原图分类器的因果解释。预先指定一个主要比较，例如 H-C2 与 H-C1 的同细胞染色质平衡准确率差，前提是原始标注两类均覆盖足够多患者。其余属性和设备作探索，报告效应及患者聚类区间，多重检验时控制假发现率。

**何时值得做算法。** 只有当源端同类型内存在形态信号、重拍导致的变化与指定误判相关、且该错误确实主导部分患者的偏差时，才尝试只在源域训练的修正。一个可证伪的方案是对源图做保持结构可见的尺度或色彩变化，仅限制高风险类别对的分数差波动，保留同类型内可监督的属性差异。比较普通增强、所有特征一致性、类别重加权和同等容量的普通多头模型。无真实跨设备训练对时，不从目标估计扰动分布。若使用真实重拍对训练，另留未见设备和患者测试。若收益只来自删除难类、减少覆盖或牺牲假阳性率，判为没有解决问题。

### 8.3 公开数据的患者级备选验证

[Marr Lab 特征数据卡](https://huggingface.co/datasets/MarrLab/DinoBloom_hemato_embeddings/blob/main/README.md)列 cAItomorph、AML-Hehr、APL-AML 分别 409、189、106 人，每人一个含 N×768 个 DinoBloom-B 特征值和患者标签的 H5。可先用均值、均值加方差与注意力池化比较，固定每人抽样细胞数，再绘制细胞数变化曲线。它不提供逐细胞属性对应关系，不能单凭这些特征宣称验证了细胞器机制。

若标签编码、病例构成和来源核查通过，在 [24](https://journals.plos.org/digitalhealth/article?id=10.1371/journal.pdig.0000187) 的 AML 病例内以 PML::RARA 24 人对其余三型 105 人为源，排除 60 名健康对照，固定模型后到 [25](https://www.nature.com/articles/s41698-021-00179-y) 的 [DeepAPL 原数据](https://doi.org/10.6084/m9.figshare.14294675)测试 APL 34 人和其他 AML 72 人。先确认二者病例定义和 H5 标签映射，尤其是其他 AML 的谱系组成不同。若能恢复拆分，分列 82 人发现期和 24 人验证期。关注患者 AUROC、AUPRC、源阈值下敏感度和特异度。样本量小，报告患者分层重抽样区间。**这是独立的跨院分型实验，不能替代带逐细胞真值的配对验证。**

### 8.4 算力与倒排

- **第一次 1–2 小时。** 公开数据与权重就绪后，两张 24 GB 卡各跑一个小编码器，先计时 512 张，估算读盘、解码和推理，再按剩余时间决定是否扩到每模型 5,000–10,000 张。用推理模式和混合精度，先存全局特征、标签和原始 ID。在 CPU 拟合简单头。5 万张 768 维半精度向量约 76.8 MB，不含元数据。只缓存少量局部特征做结构验证。完整五种子、多分辨率和所有任务不挤在一次试验里。
- **12 月 11–24 日。** 重建数据台账和最小复现，查同型内属性变异、配对键、四视图覆盖和标签映射。若配对失败或可比属性太少，转向跨中心关键类召回与比例误差，或独立的患者级二分类。
- **12 月 25 日至 1 月 15 日。** 用源验证集确定单一主假设、主属性、主设备对、分类映射和停止规则。跑等容量对照。把最终未见中心封存。先验证有无可解释现象，再投入重训练。
- **1 月 16 日至 2 月 7 日。** 首轮定型训练控制在空闲的 4 卡、1–2 天内。优先冻结特征读出和小型分割头，显存与时长以试跑为准。第二轮用于多种子或消融，第三轮只预留给必要纠错。最终外测集只用于报告锁定方案的成绩。
- **2 月 8–25 日。** 完成结果锁定、误差样例、复现实验清单和论文。按 [MICCAI Society 官方公告](https://miccai.org/2026/12/01/miccai-2027-abstract-deadline-copy/)，2027 年 1 月 4 日投稿系统开放，**2 月 11 日摘要注册及审稿人报名截止，2 月 25 日全文截止**，均为太平洋时间 23:59。建议在 2 月 8 日前形成可独立支撑摘要的主结果。

## 九、最后建议精读的五篇和三个问题

| 优先顺序 | 论文 | 精读目的 |
|---|---|---|
| 1 | [02](https://papers.miccai.org/miccai-2026-sat/HemaRAI_001.html) Can You Trust Frozen Hematology Foundation Models under Acquisition Shift? | 先看表1、附录 A.1、A.6、A.13–A.16，明确现有跨域评测边界和近邻对照 |
| 2 | [03](https://www.mdpi.com/2075-4418/16/24/4187) A Novel Harmonization-Aware Framework for Cross-Center Blast Detection in Peripheral Blood Leukocyte Classification | 先读 §4.1、§4.3、§4.9、§5 的局限。它最直接决定哪些选题已经有人做过 |
| 3 | [01](https://papers.miccai.org/miccai-2024/230-Paper3584.html) DinoBloom: A Foundation Model for Generalizable Cell Embeddings in Hematology | **复现基线一**。使用公开 S/B 权重，按 [02](https://papers.miccai.org/miccai-2026-sat/HemaRAI_001.html) 锁定源域分类头，另列原论文探针协议。无需复训编码器 |
| 4 | [14](https://arxiv.org/abs/2605.19692) WBCAtt+: Fine-Grained Pixel-Level Morphological Annotations for White Blood Cell Images | **复现基线二**。从[属性脚本](https://github.com/apple2373/wbcattplus)的无掩码 ConvNeXt-T 和[已发布分割器](https://github.com/apple2373/wbcsegmentor)起步，比较真值与预测掩码。先做缩小版，换用冻结特征时标明改版 |
| 5 | [19](https://www.sciencedirect.com/science/article/pii/S0262885626001265) WBC-CLIP: A multimodal vision-language framework for morphology aware white blood cell analysis | 对照表2、表3、式12 与 [15](https://papers.miccai.org/miccai-2024/020-Paper4180.html) 标签定义。它已经回答了直接跨数据集测属性的可行性，给出了需超过的实验设计 |

1. **同一种白细胞内部，模型能否识别个体间的核形、染色质或空泡差异？** 若只看类型的对照与图像模型相当，或同型内打乱属性仍不掉分，所谓形态能力可能主要来自类型与属性共现。
2. **同一细胞换设备后，哪些变化会把原始细胞推向淋巴细胞等特定错误类？** 固定细胞身份、视野和分母，区分结构不可见、裁框尺度、背景和标签竞争。如果变化只发生在无法匹配的细胞上，优先解释选择偏差。
3. **为什么患者排序仍好，异常细胞比例却持续偏低？** 对每人追踪漏检、错分和分母变化，再用真实属性逐项纠错。若修正形态并未恢复比例，就该把重心转到检测覆盖、抽样或分类标签体系。

## 十、论文入库记录

以下 35 条按 [01](https://papers.miccai.org/miccai-2024/230-Paper3584.html) 至 [35](https://proceedings.mlr.press/v139/koh21a.html) 排列。各条的 problem 和 mechanism 概括原文，assumption 属于研究推断，transferable 和 why_for_us 是本课题建议。limitations 同时记录作者陈述与复核边界。指标优先引用原表，仅有图注或正文时标明位置。code 为 none 表示未核实公开官方实现，不能据此断定作者从未发布。荣誉仅采用能核实的[主会程序](https://conferences.miccai.org/2024/files/downloads/MICCAI2024-Detailed-Oral-and-Poster-Program.pdf)或[工作坊日程](https://unica-visual-intelligence-lab.github.io/MICCAI-2026-WS/)，未确认的留作 unknown。

```paper
title: DinoBloom: A Foundation Model for Generalizable Cell Embeddings in Hematology
year: 2024
venue: MICCAI 2024
honor: poster
arxiv: 2404.05022
doi: 10.1007/978-3-031-72390-2_49
url: https://papers.miccai.org/miccai-2024/230-Paper3584.html
code: https://github.com/marrlab/DinoBloom
role: baseline
route: same-track
relevance: high
read_priority: must-read
problem: 把多种血涂片中的单细胞转成可供分类和病人分型复用的特征。
assumption: 【推断】在新队列用标注学得的边界越好，特征对冻结边界的迁移也可能越好。
mechanism: 【原文】以 DINOv2 初始化，在血细胞上继续无标签训练，去掉全局与局部裁剪间的损失。用近邻、线性头和注意力多实例聚合评估。
transferable: 【建议】从 S/B 的 384/768 维特征起步，和同尺寸通用模型共享源域划分、探针网格和输入分辨率。
limitations: §2 的 INT 当时仍为内部队列，§3 明确排除 Acevedo。表2 的外部表征评估不足以支持固定异源头，图3 的主成分可视化无分割量化。
datasets: 13 个来源的集合，含 AML Hehr、BMC、AML Matek、Raabin、INT 等，Acevedo 只作下游。
metrics_numbers: 表2 DinoBloom-S，Acevedo 线性 wF1=90.1、bAcc=84.5，AML Hehr ABMIL wF1=93.0±3.0、bAcc=92.3±3.4。表3 BMC 21 类线性 wF1=85.7、Acc=85.9、bAcc=71.4。
compute: §3、表1 自监督续训用 8×A100-SXM4-40GB，S/B/L/G 分别 1:30/0:45/1:00/4:00 小时。
why_for_us: 【建议】只下载已发布权重，公开数据重建下游。与作者训练样本和病人有交集的实验单列。
evidence: full-text｜主文通读，§2–5、表1–3、图3。MICCAI 2024 官方日程 T-PM-064。
```

```paper
title: Can You Trust Frozen Hematology Foundation Models under Acquisition Shift?
year: 2026
venue: MICCAI HemaRAI Workshop 2026
honor: oral
arxiv: 2608.25148
doi: 
url: https://papers.miccai.org/miccai-2026-sat/HemaRAI_001.html
code: none
role: collision
route: failure
relevance: high
read_priority: must-read
problem: 同一套白细胞分类器换个实验室后，原来最准的模型还会最可靠吗？
assumption: 【推断】五种成熟白细胞在各来源中的定义足够一致，域内图像随机划分可以用来近似模型的相对排序。
mechanism: 【原文】冻结15个编码器，只用源域拟合标准化与逻辑回归或1近邻，在四域间双向测试。另用同批目标细胞的预测类别等权估计特征统计量，检验不同细胞构成下的适应效果。
transferable: 【建议】复现源域逻辑回归与1近邻的全方向矩阵，同时记录域内外排名、置信度误差和每类召回。将需要目标批统计量的CBR单列为适应。
limitations: 【原文】图像级划分。以Acevedo为源时，三目标均可能进入DinoBloom预训练，采集因素与预训练暴露未解耦。附录A.14显示模型排名还受输入分辨率影响。【核查】论文列出项目页，未核实公开代码仓库。
datasets: Acevedo（BloodMNIST@224）、Matek-LMU、MLL23、Raabin-WBC，共同五类
metrics_numbers: 表1，源Acevedo，224像素，5次划分，线性探针macro-F1按域内/Matek/MLL23/Raabin顺序，DinoBloom-L=0.997/0.648/0.552/0.385，DinoBloom-B=0.997/0.635/0.553/0.448，DinoBloom-S=0.995/0.613/0.671/0.341，DINOv2-B=0.991/0.595/0.650/0.444，RedDino=0.994/0.544/0.704/0.450。附录A.13表，15编码器未校准ECE域内=0.004、三目标均值=0.348。
compute: unknown
why_for_us: 【建议】这是最直接的选题重叠文献。可以用缓存特征低成本复核，新增贡献需要越过常见五类、按图随机划分和同源预训练的限制。
evidence: full-text｜主文通读，arXiv v1正文§3–7、表1及附录A.1–A.16，另核MICCAI卫星会议论文页与HemaRAI官方日程08:10的口头报告，仅属工作坊。 含附录版本 https://arxiv.org/abs/2608.25148 。
```

```paper
title: A Novel Harmonization-Aware Framework for Cross-Center Blast Detection in Peripheral Blood Leukocyte Classification
year: 2026
venue: Diagnostics 2026
honor: unknown
arxiv: 
doi: 10.3390/diagnostics16244187
url: https://www.mdpi.com/2075-4418/16/24/4187
code: none
role: collision
route: failure
relevance: high
read_priority: must-read
problem: 为什么汇集更多医院的数据后，整体分类看起来不错，某个中心的原始细胞却几乎全部漏掉？
assumption: 【推断】各来源映射到相同名称的细胞仍有可比较的形态范围，选出的细胞足以检查计数误差如何累积。
mechanism: 【原文】比较按图和按患者划分，再从八个来源中逐次留出五个可外测中心之一，比较单源与七源训练。针对DeepAPL中定义较宽的变异淋巴细胞标签，分别做删类、删来源、允许多个候选类别的训练对照，再追踪原始细胞漏检和患者计数偏差。
transferable: 【建议】先公开来源到统一标签的映射，在相同样本量和类别比例下比较混合训练。报告原始细胞召回、全类别假阳性率及每位患者的比例偏差，保留误分流向。
limitations: 【原文】KU是发现问题的中心，六种子配对检验属探索性。LeukemiaAttri四种采集来自同一实验室的相同视野的重拍，覆盖并非完全一致。MLL23可能参与预训练，部分来源无患者标识。代码和划分清单需向作者索取，患者分析基于已挑选的细胞。
datasets: KU-Optofil、MLL23、Bodzas、DeepAPL、Park、Acevedo、Raabin-WBC、AML-Cytomorphology_LMU，另测LeukemiaData、LeukemiaAttri
metrics_numbers: 表2，KU→Bodzas/DeepAPL，各自共有类别macro-F1中位数，DinoBloom-B源端微调=0.83/0.44，线性探针=0.78/0.47，DINOv2-B线性探针=0.36/0.30。表3，七源微调DinoBloom-B留一中心，八类macro-F1/原始细胞召回，KU=0.687/0.123，DeepAPL=0.684/0.948，Bodzas=0.927/0.922。 §4.9 正文转述补表 S13，八源冻结特征在 LeukemiaAttri 标注视图六类宏 F1=0.297，原始细胞召回=0.280，患者急慢性分组 AUROC=0.97，比例平均低估 37 个百分点，统一分母低估 40 个百分点。
compute: unknown
why_for_us: 【建议】冻结特征分支符合前期预算。该文已完成多源标签冲突及跨设备验证，下一步可以追踪同一细胞的具体形态属性漂移怎样传递到患者计数。
evidence: full-text｜主文通读，期刊正文§1–6、表1–3及数据声明，未独立核验补充文件。§4.9报告八源冻结特征在LeukemiaAttri标注域可较好区分急慢性组，原始细胞比例仍系统性偏低。
```

```paper
title: Uni-Hema: Unified Model for Digital Hematopathology
year: 2026
venue: CVPR 2026
honor: unknown
arxiv: 2511.13889
doi: 
url: https://openaccess.thecvf.com/content/CVPR2026/papers/Rehman_Uni-Hema_Unified_Model_for_Digital_Hematopathology_CVPR_2026_paper.pdf
code: https://github.com/intelligentMachines-ITU/Uni-Hema
role: collision
route: same-track
relevance: high
read_priority: skim
problem: 分散在不同数据集里的分类、定位、分割和形态标注，能否共同训练一个模型？
assumption: 【推断】共享图像特征能让不同标注任务彼此受益，任务提示不会让模型过度依赖病种或数据来源。
mechanism: 【原文】将ResNet-50、DINO-DETR检测器和T5通过Hema-Former连接，单细胞分类走纯视觉分支，检测和分割可用病种文字提示。依次完成六个训练阶段，包含联合训练和任务专用训练。
transferable: 【建议】在相同来源和标注预算下，将单任务、联合任务的差异与训练来源数量的差异拆开。对有提示的任务增加去掉病种信息的对照。
limitations: 【核查】表2标为未见集，§4.1也列出Bio-Net和BBBC041Seg，WBCAtt还派生问答样本。需核查各阶段实际划分。§4.3分类沿用DinoBloom评测，官方仓库有各数据集训练和测试标注配置与线性拟合，不能将表2整体视作固定源分类头外测。
datasets: 文称46个公开数据集，包括Raabin、BMC、LeukemiaAttri、AneRBC、Acevedo、C-NMC、WBCAtt、Bio-Net、BBBC041Seg
metrics_numbers: 表1，Raabin/BMC分类F1=98.8/86.2，LeukemiaAttri H_100x_C2检测mAP50=49.8、形态F1=75.8，六集平均分割Dice=91.7，TransNetR=93.7。表2，Uni-Hema在Bio-Net检测mAP50=54.7、BBBC041Seg分割Dice=86.2、WBCAtt形态F1-Macro=91.6。
compute: 【原文】1×NVIDIA RTX 4090，完整训练约8天，显存占用unknown。
why_for_us: 【建议】直接覆盖多任务设想，完整训练超出预算。优先核验逐任务的数据隔离与轻量分类头，不能仅靠增加任务数主张创新。
evidence: full-text｜主文通读，CVPR正文§1–5、表1–2并核对arXiv v2。官方仓库uni_hema_Scc.py含线性探针及权重下载配置，未实测下载，未核补充文件。
```

```paper
title: RedDino: A foundation model for red blood cell analysis
year: 2025
venue: MICCAI 2025
honor: unknown
arxiv: 2508.08180
doi: 10.1007/978-3-032-04965-0_42
url: https://papers.miccai.org/miccai-2025/0758-Paper4083.html
code: https://github.com/Snarci/RedDino
role: baseline
route: same-track
relevance: high
read_priority: skim
problem: 如何在制片和显微镜变化下分辨相似的红细胞形态？
assumption: 【推断】保留邻近细胞能提供相对形态参照，收益可以迁移到其他来源。
mechanism: 【原文】对涂片图块进行自监督训练，去掉局部裁剪与KoLeo正则，改用Sinkhorn–Knopp居中。冻结后用线性分类器和近邻法，在Elsafty四个来源中逐一单源训练、其余来源分别测试。
transferable: 【建议】直接用公开小型或基础版权重测白细胞和红细胞，在同一细胞上改变视野，比较形态信号与邻近背景的贡献。
limitations: 【原文】开发时用过Elsafty来源1→2选配置，Chula和DSE采用各自内部五折。【核查】预训练含白细胞图像，不能据此称其从未见过白细胞。§2.1和§2.2均引用数据文献[20]，DSE是否完全排除在预训练外需核清。
datasets: 18个公开来源，测试Elsafty、Chula、DSE
metrics_numbers: 表1，Elsafty四来源单源训练跨源测试，线性探针wF1/bAcc（%），RedDino base=88.1±4.9/89.3±4.7，RedDino large=88.5±5.5/89.1±5.2，DINOv2 large=86.0±5.6/87.2±4.6。表2，DSE域内五折bAcc（%），RedDino large=60.1±4.8，DinoBloom-L=60.7±3.6。
compute: 【原文】2×NVIDIA A100 80GB，各模型2000次迭代，small/base/large批量512/384/256，时长unknown。
why_for_us: 【建议】现成权重提供检验领域专门化是否有益的对照。主要成本是一次前向提取，原规模预训练不列入计划。
evidence: full-text｜主文通读，arXiv v1正文§1–4、图2与表1–2，另核MICCAI论文页和官方仓库。
```

```paper
title: CytoDINO: Risk-Aware and Biologically-Informed Adaptation of DINOv3 for Bone Marrow Cytomorphology
year: 2025
venue: arXiv
honor: unknown
arxiv: 2512.17930
doi: 
url: https://arxiv.org/abs/2512.17930
code: none
role: baseline
route: same-track
relevance: high
read_priority: skim
problem: 只用一张消费级显卡训练骨髓细胞分类器，能否减少漏认罕见异常细胞，并直接迁移到外周血？
assumption: 【推断】同一谱系内的误判通常代价更低，跨组织时可将骨髓细胞类别概率合理合并成外周血五大类。
mechanism: 【原文】在DINOv3 ViT-L上做低秩微调，用查询向量汇聚局部特征，按谱系关系分配平滑标签，对关键漏判加大惩罚。将骨髓21类后验概率合并为外周血5类，直接测试Raabin-WBC。
transferable: 【建议】在同一源域划分下比较直接训练五类与先分细类再求和，报告逐类召回和拒识覆盖率，把置信阈值只定在源域。
limitations: 【原文】极稀有类样本很少，缺骨髓多中心验证。【核查】源集分层80/20未说明按患者隔离。表2对照为线性探针，本法微调，不能归因于骨干。未列完整21→5映射和外测混淆矩阵，图2与§3.2.3对归一化统计范围表述不一。
datasets: Bone Marrow Cytomorphology（BMC，MLL骨髓，21类）、Raabin-WBC test set A（外周血，5类）
metrics_numbers: 表2，BMC域内weighted F1=88.2%，macro F1=76.5%，balanced accuracy=75.7%。表5，BMC置信阈值95%时覆盖率=66.7%，已覆盖样本准确率=99.5%。§4.6正文（未列表），BMC→Raabin-WBC test set A五类准确率=86.3%。
compute: 【原文】1×NVIDIA RTX 5080（16GB），8轮，每轮抽样量为训练集2倍，单批16、累积4步，时长unknown。
why_for_us: 【建议】这是少见的骨髓到外周血直接迁移正例。先用公开特征和概率合并小实验，严格统一五类与指标后才能估算掉点。
evidence: full-text｜主文通读，arXiv v1正文§1–6，重点§3.1–3.5、表2–5与§4.6，未核见官方实现。
```

```paper
title: Genetically Aligned Patient Representations Improve Hematological Diagnosis
year: 2026
venue: MICCAI 2026
honor: unknown
arxiv: 2605.29980
doi: 10.1007/978-3-032-38091-3_30
url: https://papers.miccai.org/miccai-2026/0418-Paper5759.html
code: https://github.com/marrlab/GenBloom
role: collision
route: same-track
relevance: high
read_priority: skim
problem: 一名患者的上百张白细胞图能否浓缩成一个兼有形态和遗传信息的表示？
assumption: 【推断】对患者细胞随机抽样后仍能保留分型信号，共享疾病亚型的患者间具有可对齐的遗传和形态特征。
mechanism: 【原文】GenBloom冻结DinoBloom-B，用无位置编码的Transformer聚合患者细胞，通过多次抽样和遮盖细胞预训练。再用疾病类别监督对比学习，把患者图像、核型和突变放到共享空间并重建遗传特征。
transferable: 【建议】以每位患者细胞特征的均值为基准，固定细胞数并反复抽样，比较随机初始化的小型聚合器对稀有异常细胞的敏感性。
limitations: 【原文】图像预训练用院内1634人。APL-AML与AMH有各自训练和测试划分，分类依赖本任务标签。【核查】官方仓库提供下游复现和权重，未据此确认院内预训练集可完整公开重建。
datasets: 院内慕尼黑白血病实验室队列、AML-Hehr、APL-AML、cAItomorph及其AML与健康人子集AMH
metrics_numbers: 表3，AML-Hehr五分类聚合器消融，逻辑回归bAcc，GenBloom-V初始化=0.83±0.03，随机初始化=0.82±0.03，均值池化=0.78±0.04。表2，cAItomorph外域涂片→突变检索F1，JAK2=0.57±0.04，NPM1=0.08±0.04。
compute: 【原文】患者级图像预训练1×NVIDIA H100 80GB，100轮，批量64，时长unknown。
why_for_us: 【建议】当作患者级竞争工作，借鉴其均值和随机初始化对照，只在公开队列实现。现有消融未证明大规模患者预训练有明显必要性。
evidence: full-text｜主文通读，MICCAI正式公开稿§2.1–2.7、§3–4、图2及表1–3，另核官方仓库下游评估脚本说明。
```

```paper
title: Benchmarking White Blood Cell Classification Under Domain Shift
year: 2023
venue: ICASSP 2023
honor: unknown
arxiv: 2303.01777
doi: 10.1109/ICASSP49357.2023.10097167
url: https://arxiv.org/abs/2303.01777
code: https://github.com/apple2373/wbc-benchmark
role: analysis
route: failure
relevance: high
read_priority: skim
problem: 解释为何在原显微镜上几乎全对的分类器，换一批图像就接近随机。
assumption: 【推断】不匹配的批统计量比模型容量更能解释这组外测差异。
mechanism: 【原文】用同一训练集对比全连接层与归一化方式，另测冻结参数和组归一化。
transferable: 【建议】复核模型是否处于评估模式，源统计量和目标批次统计量单独标记，保留无批归一化对照。
limitations: 作者指出 Test-B 只含两类。归一化消融还伴随预训练权重差异，对同一 LISC 反复探索，不能套用到 ViT 上。
datasets: RaabinWBC Train、Test-A、Test-B，LISC。
metrics_numbers: 表2 RaabinWBC-A→LISC，ResNet50 准确率（%）98.53±0.18→23.11±3.04，VGG16 98.75±0.06→74.44±2.72。补表4 ResNet50-GN 98.24±0.14→73.07±2.07。
compute: unknown
why_for_us: 【建议】作为非基础模型阳性对照，先用少量种子核实方向，论文结果为多次训练。
evidence: full-text｜主文通读，§2–5、表1–3、图4及附录表4。表2与补表4个别变体有差异，此处选数值一致的行。
```

```paper
title: WBCBench 2026: A Challenge for Robust White Blood Cell Classification Under Class Imbalance
year: 2026
venue: ISBI 2026
honor: unknown
arxiv: 2604.10797
doi: 10.1109/ISBI61048.2026.11515899
url: https://arxiv.org/abs/2604.10797
code: https://huggingface.co/datasets/Xin-Tian/wbcbench2026/tree/main
role: benchmark
route: same-track
relevance: high
read_priority: skim
problem: 同时考验稀有细胞识别和人为降低图像质量后的表现。
assumption: 【推断】同一人的不同血片可以被病例编号充分隔离，人工退化代表部分设备变化。
mechanism: 【原文】单中心 13 类，分阶段增加模糊、裁切和照明等扰动，以宏 F1 排名。
transferable: 【建议】借 original_image_id 配对比较原图和退化图。仓库是官方数据与脚本入口，未确认包含完整基线训练。
limitations: 论文的病人划分说法被官方 v1.0 数据卡更正为血片划分，至少 24 人跨集合。赛后还修订测试标签。冠军使用测试图伪标签，不能当严格直测。
datasets: WBCBench 2026，比赛 phase2_test 与赛后发布版应分开。
metrics_numbers: 表3 比赛 13 类宏 F1，FDVTS_WBC=0.777，ResNet-50=0.635，Swin-Tiny=0.643。表4 前十团队均值，SNE=0.984、BNE=0.423、PC=0.150。
compute: unknown
why_for_us: 【建议】适合补充压力实验。公开申请受许可约束，无法排除患者重复时只声称血片隔离。
evidence: full-text｜主文通读，§3–6、表1–4，另核官方数据卡 Cases, not patients 与 Differences from the challenge paper。 代码链接为主办方的数据及配套脚本，未指代全套参赛模型。
```

```paper
title: Evaluating Cross-Domain Transfer and Adaptation-Free External Generalization of Retinal- and ImageNet-Pretrained Models for White Blood Cell Classification
year: 2026
venue: Applied Sciences 2026
honor: unknown
arxiv: 
doi: 10.3390/app162311876
url: https://www.mdpi.com/2076-3417/16/23/11876
code: https://github.com/sara-altun/WBC-Transfer-Evaluation/releases/tag/v1.1
role: analysis
route: failure
relevance: high
read_priority: skim
problem: 用同一组已锁定的模型，检查换两个外部数据集时是否同样掉分。
assumption: 【推断】只保留五个共有输出后，不同数据集的目标足够接近。
mechanism: 【原文】先在 WBCBench 做 13 类训练与验证，再限制为相同五类外测。另试杆状和分叶中性粒细胞概率合并。
transferable: 【建议】对同一模型比较多个目标，保存按样本输出，核对全局池化配置。
limitations: 源内只保证按血片隔离，外部缺可靠病例聚类。模型架构与预训练来源同时变，无法单独归因。混用原图和退化副本，区别于比赛。
datasets: 公开版 WBCBench→PBC 五类、Raabin-WBC Train+TestA，TestB 另测。
metrics_numbers: 表7、§3.2 图2（正文同时指向表S1）同口径五类宏 F1，WBCBench/PBC/Raabin，ConvNeXt-Tiny=0.97526/0.9650/0.7076，RETFound=0.96825/0.8734/0.4408。表6 RETFound 在 Raabin 的嗜酸粒/单核召回=0.0428/0.0482。
compute: unknown
why_for_us: 【建议】保留 ConvNeXt-Tiny 强监督参照，先核许可与版本。
evidence: full-text｜正文选读，摘要、§2.1–2.5、§3.2–3.5、讨论与结论、表6–7及代码声明，未通读全文和补充。
```

```paper
title: Task-guided Hierarchical Multi-stain CycleGAN with Contrastive Learning for Robust White Blood Cell Classification
year: 2026
venue: MICCAI HemaRAI Workshop 2026
honor: oral
arxiv: 
doi: 
url: https://papers.miccai.org/miccai-2026-sat/HemaRAI_002.html
code: none
role: analysis
route: failure
relevance: high
read_priority: skim
problem: 先把染色外观变成训练集的样子，能在没见过的血涂片上提高多少分类性能？
assumption: 【推断】用于变换颜色的模型能保留用于分型的细微结构，并能迁移到第三个来源。
mechanism: 【原文】用 Raabin 和 Barcelona 做双向风格转换，并用分类、图像配对和多尺度重建约束输出。另在 Barcelona 训练 EfficientNetB0，比较原图与变换图在两套测试集上直接分类和少量微调的结果。
transferable: 【建议】为每个上游处理器记录训练来源，将已用于归一化训练的设备与整条流程均未见过的设备分开评价。比较核与空泡区域的预测是否改变。
limitations: 【原文】只在一个方向组合上研究，缺少多次运行及细结构保存验证。【核查】Raabin 参与了归一化器训练，表1 的 Raabin 有核红细胞计数为零，尽管正文写六个共同类别。表2 末列混合两域和三种监督量。
datasets: Barcelona、Raabin、Munich。分类合并 Munich 的杆状与分叶中性粒细胞。
metrics_numbers: 表2，F1（%），No FT 无归一化→THMS-CL，Munich 70.31→71.56，Raabin 2.32→85.40。THMS-CL 在 Munich 用 1%/3% 微调为 85.58/92.19，在 Raabin 为 94.38/95.68，原表末列宏平均=87.47。
compute: §3.1 Google Colab，1×NVIDIA Tesla T4，图像 128×128，批量 16，时长 unknown。
why_for_us: 【建议】先比较固定的逐图归一化与无归一化。把依赖已见设备的生成器另列为多源对照，避免把分类头未微调写成全流程未见。
evidence: full-text｜主文通读，MICCAI 卫星会议公开稿 §1–4、式1–6、表1–3。HemaRAI 官方日程 08:22 安排口头报告。
```

```paper
title: Retrieval-Augmented Vision Foundation Models for Robust Leukemia Cell Classification across Multiple Microscopy Datasets
year: 2026
venue: SPIE Optics + Photonics 2026
honor: unknown
arxiv: 2608.10657
doi: 10.1117/12.3112843
url: https://arxiv.org/abs/2608.10657
code: none
role: analysis
route: failure
relevance: high
read_priority: skim
problem: 随机拆分下近乎完美的白血病细胞分型，能否在来自新来源的细胞上识别少数类？
assumption: 【推断】患者诊断可近似代表每个细胞的标签，不同来源中按疾病或按细胞形态标注的样本可以合并。
mechanism: 【原文】分开评估白血病细胞筛查和ALL/AML两类分型。比较线性探针、低秩微调及来源训练集内20近邻投票，在分型任务增加随机切分对照。
transferable: 【建议】先画来源和标签的交叉计数表。若一种疾病只来自一个来源，增加同一来源包含两种疾病的对照，分别报告两类召回并测试只保留背景的分类器。
limitations: 【原文】分型训练中每个亚型仅来自单一来源，部分细胞继承患者标签，AML外测来源可能参与DinoBloom预训练。【核查】§5将Acevedo列入预训练，与DinoBloom原文相抵触。背景捷径尚缺独立干预，随机与留域测试样本构成同时变化。
datasets: C-NMC 2019、AML-Cytomorphology、Acevedo、AML-Cytomorphology MLL Helmholtz、ALL-IDB2
metrics_numbers: 表4，ALL-IDB2二分类，DinoBloom-B线性/线性加检索macro-F1=0.8923/0.9423。表9，ALL/AML分型，DinoBloom-B线性随机划分/留出ALL-IDB2与AML-Cytomorphology，ALL召回=0.9988/0.0000，准确率=0.9999/0.9620。表8，留域macro-F1=0.4903。
compute: 【原文】单台RTX 4090笔记本，全部图像每个编码器提取约6–20分钟，LoRA每轮约4–16分钟，共3轮，显存占用unknown。
why_for_us: 【建议】适合低成本复查类别与来源绑定造成的表面高分。勿将细胞标签分类写成患者级诊断，也不能把该耗时直接套用至3090。
evidence: full-text｜主文通读，arXiv作者稿§1–6，重点§4.3、§4.7–4.8及表4、8、9。会议及DOI核对作者稿页首与CETYS机构记录。
```

```paper
title: WBCAtt: A White Blood Cell Dataset Annotated with Detailed Morphological Attributes
year: 2023
venue: NeurIPS 2023 Datasets and Benchmarks
honor: unknown
arxiv: 2306.13531
doi: 10.52202/075280-2210
url: https://proceedings.neurips.cc/paper_files/paper/2023/hash/9f34484e5b8d87f09cc58c292a1c9f5d-Abstract-Datasets_and_Benchmarks.html
code: https://github.com/apple2373/wbcatt
role: dataset
route: same-track
relevance: high
read_priority: skim
problem: 让模型能回答核形、染色质和胞质等具体形态问题。
assumption: 【推断】标注者看到细胞类型后给出的属性仍能反映同类内部的真实变异。
mechanism: 【原文】重标 PBC 五类细胞，用一个特征提取器连接 11 个属性头，再用属性概率预测类型。
transferable: 【建议】在每种细胞内部计算属性预测，加入只用类型预测属性的对照。
limitations: 作者承认仅来自一个来源和典型细胞，颜色定义依赖染色。§3 初次标注时可见类别。§4 的划分数字相加与总数有出入，按文件名核对。
datasets: PBC 的 10,298 张典型细胞，另有 APL、ALL-IDB 应用。
metrics_numbers: 表1 ResNet50 属性平均宏 F1（%）=91.20±0.06，核形=76.13±0.59，核质比=96.35±0.06。
compute: unknown
why_for_us: 【建议】适合廉价多头实验。与 PBC、WBCAtt+ 作为一个来源管理。
evidence: full-text｜正文选读，已读摘要、§3–6 关键段、表1、附录 §7.2/7.4，未通读全部正文与附录。
```

```paper
title: WBCAtt+: Fine-Grained Pixel-Level Morphological Annotations for White Blood Cell Images
year: 2026
venue: Medical Image Analysis 2026
honor: unknown
arxiv: 2605.19692
doi: 10.1016/j.media.2026.104137
url: https://arxiv.org/abs/2605.19692
code: https://github.com/apple2373/wbcattplus
role: baseline
route: same-track
relevance: high
read_priority: must-read
problem: 测试先分出核、胞质和空泡等区域，能否让形态判断更准确。
assumption: 【推断】分区后得到的属性信息在成像条件变化时仍然有用。
mechanism: 【原文】在相同 PBC 图像上增加五类像素标注。遮出不同成分，分别编码后聚合，比较真实与预测掩码。
transferable: 【建议】原图、真值掩码、预测掩码三路对照，再控制细胞类别和背景红细胞。
limitations: 站点单一。表12 外测的是细胞分类，表11 骨髓五类还用了域适应。表8 的最佳属性结果用真值掩码。
datasets: PBC/WBCAtt+，RaabinWBC，SciRep，Matek 骨髓子集，另有 APL、ALL-IDB。
metrics_numbers: 表4 SwinT-Mask2Former 平均 IoU（%）=92.81、空泡 IoU=80.03。表8 属性宏 F1（%）无掩码=91.62±0.14，注意力聚合真值/预测=92.98±0.12/92.32±0.19。表12 分类宏 F1（%）PBC/RaabinWBC/SciRep=99.70±0.08/56.44±5.83/74.20±6.67。 表7 真值掩码对照，核形 78.14→82.53、空泡 90.09→96.85。
compute: unknown
why_for_us: 【建议】用公开标注和作者现成分割器，先测属性失败位置，复现表12 时单独执行其无适应分类流程。
evidence: full-text｜主文通读，重点核查 §3–6、表3–12、附录 D.2–D.4。标题按 arXiv 与官方仓库。
```

```paper
title: A Large-scale Multi Domain Leukemia Dataset for the White Blood Cells Detection with Morphological Attributes for Explainability
year: 2024
venue: MICCAI 2024
honor: oral
arxiv: 
doi: 10.1007/978-3-031-72384-1_52
url: https://papers.miccai.org/miccai-2024/020-Paper4180.html
code: https://github.com/intelligentMachines-ITU/Blood-Cancer-Dataset-Lukemia-Attri-MICCAI-2024
role: dataset
route: same-track
relevance: high
read_priority: skim
problem: 比较同一血片换显微镜、相机或倍率后，检测和形态判断是否仍然可靠。
assumption: 【推断】高质量图像上的形态标签在低质量图像上仍有足够的可观察证据。
mechanism: 【原文】在高质量 100× 图像上标注，几何变换后转给其余采集条件并核查。以 YOLOv5 为基础，联合输出框、类型与属性。
transferable: 【建议】先按患者分组，再在测试患者内部配对重拍图。分别考查真值框、预测框和漏检导致的误差。
limitations: 多视图同源且转标，跨设备未必跨人。正文七属性，表4和仓库 YOLO 标签示例为六项，N 的名称也须核对。表2 的检测器 DINO 与 DINOv2 不同。
datasets: LeukemiaAttri，2 台显微镜×2 相机配置×3 倍率。
metrics_numbers: 表2 H 100× C2 域内 YOLOv5x mAP50–95=26.3、mAP50=44.2。表3 H→L 100× C2 源模型=11.0/25.5，ConfMix=12.6/33.5。表4 H 100× C2 AttriDet 核形/胞质空泡 F1=95.9/29.1，检测 mAP50–95=28.2。
compute: unknown
why_for_us: 【建议】在公开数据中优先做同患者测试集的采集对照。只抽取裁图即可启动，暂不重训检测器。
evidence: full-text｜主文通读，§2.1、§3–5、表2–4、补充表1，并核仓库 YOLO 标注说明。 MICCAI 2024 官方日程，Oral Session 11。
```

```paper
title: Integrating Clinical Knowledge into Concept Bottleneck Models
year: 2024
venue: MICCAI 2024
honor: unknown
arxiv: 
doi: 10.1007/978-3-031-72083-3_23
url: https://papers.miccai.org/miccai-2024/415-Paper1786.html
code: https://github.com/PangWinnie0219/align_concept_cbm
role: collision
route: same-track
relevance: high
read_priority: skim
problem: 让模型判断细胞时，更重视专家认为对该类有用的形态。
assumption: 【推断】将一组属性概率置零引起的输出变化能代表模型对该属性的依赖。
mechanism: 【原文】每类分别给属性排重要性。训练时删除一项，按分类概率的变化量约束模型符合专家排序。
transferable: 【建议】沿用公开的类别×属性重要性表，做随机排序、硬属性和软概率对照，检查类内变异是否保留。
limitations: 白细胞排序来自一名专家对 50 张图的评价。域外考察类型，未证明中间属性正确，删除概率组还会产生非常规输入。
datasets: PBC/WBCAtt→Scirep、RaabinWBC，Fitzpatrick 17k/SkinCon→DDI。
metrics_numbers: 表1 ViT-B/16+MLP(128) 基线→加知识，宏 F1（%）PBC 99.72±0.02→99.63±0.04，Scirep 76.39±4.54→80.15±3.19，RaabinWBC 43.64±6.67→49.75±2.39。
compute: unknown
why_for_us: 【建议】已有直接同题的知识干预，单加专家约束创新不足。补表5 给出训练设置。
evidence: full-text｜主文通读，图2、§2–4、表1–3，补表4–5与补图4。
```

```paper
title: HemBLIP: A Vision-Language Model for Interpretable Leukemia Cell Morphology Analysis
year: 2026
venue: ISBI 2026
honor: unknown
arxiv: 2601.03915
doi: 
url: https://arxiv.org/abs/2601.03915
code: https://github.com/julievanlogtestijn-ucl/Vision-Language-Models-for-Leukemia-Detection/
role: analysis
route: failure
relevance: high
read_priority: skim
problem: 换到另一批显微图后，模型描述的细胞核形状和胞质特征还对吗？
assumption: 【推断】语言模板和属性抽取规则跨数据源仍然有效，用文字中抽出的属性能近似衡量实际的视觉识别。
mechanism: 【原文】把两个公开数据集的属性转成描述并改写，用于训练图像描述模型。用正则表达式抽取生成文本中的属性，同时在冻结视觉表示上训练分类器，对比内外测试。
transferable: 【建议】在配对设备图像上同时评测直接属性分类和文字抽取结果，分开统计看错、漏说与解析失败，并按原始采集来源拆分。
limitations: 【原文】507张外测图来自多个来源，含LeukemiaAttri低成本设备子集。【核查】未说明与训练集同患者、同视野排重情况，异源与同源重拍混合。表2仅列常被提及的属性，核形结果兼受生成和解析影响，不能直接归因于视觉表征。
datasets: WBCAtt、LeukemiaAttri，另测Blood Cell Atlas、Kaggle公开集合和LeukemiaAttri低成本显微镜子集
metrics_numbers: 表2，内测/外测，HemBLIP Full描述中核形准确率=77.38%/7.91%，染色质纹理=52.72%/32.41%，MedGEMMA Base核形=56.62%/65.68%。表3，HemBLIP Full冻结表示的细胞类别weighted F1=0.644/0.363，单细胞白血病亚型weighted F1=0.834/0.474。
compute: unknown
why_for_us: 【建议】这篇提供细粒度形态外测失败线索。以冻结特征直接预测核形作低成本验证，单独识别同细胞重拍、类别构成和任务定义的影响。
evidence: full-text｜主文通读，arXiv v1正文各节，重点§2.1–2.4、表2–3，另核ISBI 2026会议日程编号1571220858。代码链接据论文§2.2，未核实仓库可用性。
```

```paper
title: Deep generative classification of blood cell morphology
year: 2025
venue: Nature Machine Intelligence 2025
honor: unknown
arxiv: 2408.08982
doi: 10.1038/s42256-025-01122-7
url: https://www.nature.com/articles/s42256-025-01122-7
code: https://github.com/CambridgeCIA/CytoDiffusion
role: baseline
route: same-track
relevance: high
read_priority: skim
problem: 如果先学习各种细胞通常长什么样，再看哪一种最能解释输入图，换显微镜后还能认对吗？
assumption: 【推断】同样加噪后，不同类别导致的还原误差差异能反映形态证据，且不易被设备本身主导。
mechanism: 【原文】用类别控制潜空间扩散模型，在多种噪声强度上比较候选类别的去噪误差，逐步淘汰不太可能的类别。
transferable: 【建议】沿用同源、同目标、同类别的重复实验，比较固定分类头与源域类原型的相对表现，并把推理耗时也列为成本。原型对照只检验相似性假设。
limitations: 【原文】推理成本随类别增加。Raabin Test-B 实际仅两类且高度不均衡。CytoData 外测训练根据已知 Bodzas 倍率差加入 1.0–2.2 倍缩放，属于事先了解目标条件。
datasets: CytoData（S-BSST2156）、Raabin-WBC、LISC、PBC、Bodzas
metrics_numbers: 扩展数据表1，五次训练准确率，CytoDiffusion 由 Raabin-WBC→Test-B/LISC=0.985±0.009/0.854±0.030，EfficientNetV2-M→LISC=0.738±0.051。CytoDiffusion 由 CytoData→PBC/Bodzas=0.870±0.008/0.765±0.016。
compute: Methods 主训练 1×A100 80GB，批量10。Raabin 跨域分支 1×RTX A5000，224 像素，批量32，22,000 步。Discussion 报告平均每图42次迭代、1.8秒。
why_for_us: 【建议】保留生成式分类这条很强的异构对照，先用论文确定同一外测集能达到的量级，全量训练不进入短周期主线。
evidence: full-text｜正文选读，摘要、主要结果、讨论、Methods 中模型训练与 Domain shift、扩展数据表1和数据代码声明，未通读正文与补充。 代码按期刊网页与 GitHub 核实，另见 Zenodo 10.5281/zenodo.14825813。
```

```paper
title: WBC-CLIP: A multimodal vision-language framework for morphology aware white blood cell analysis
year: 2026
venue: Image and Vision Computing 2026
honor: unknown
arxiv: 
doi: 10.1016/j.imavis.2026.106019
url: https://www.sciencedirect.com/science/article/pii/S0262885626001265
code: https://github.com/unica-visual-intelligence-lab/WBC-CLIP
role: collision
route: same-track
relevance: high
read_priority: must-read
problem: 用一个来源的白细胞形态标注训练后，能否靠文字提示识别另一来源的细胞属性？
assumption: 【推断】两套标注中的形态术语能映射到可比的视觉状态，文本转述保留了关键区别。
mechanism: 【原文】多个语言模型把WBCAtt的11项人工属性改写为描述，用图与图、文与文的相似性构造软目标，双向对齐图文。测试时按图像与候选描述的余弦相似度判别，直接外测LeukemiaAttri，无目标集微调。
transferable: 【建议】将同一来源的结构化属性头、固定提示词与生成描述放在同一测试口径下。单独检查属性改写错误、类别合并与采集条件对结果的影响。
limitations: 【原文】仅外测高价高倍设备子集，生成文本含遗漏。【核查】表2含细胞类别及11项属性，表3仅5个二选一任务，核形从6选变为2选，均值不可直接相减。式12用宏精确率与宏召回率的调和均值定义宏F1，须与逐类F1均值区分。未核实权重。
datasets: WBCAtt（源，10298张单细胞图像）、LeukemiaAttri（目标，仅高价高倍显微镜子集）
metrics_numbers: 表2，WBCAtt按文中定义的平均宏F1（%），ViT tiny=65.19，ResNet50=69.92。表3，LeukemiaAttri五项平均宏F1（%），ViT tiny=52.72，ViT small=51.94，ViT base=38.18，ResNet50=35.08，BioMedCLIP=24.95，MedGemma=8.56。ViT tiny细胞大小/核形/染色质密度/胞质空泡/胞质嗜碱性分别为59.24/46.27/73.61/44.16/40.36。
compute: 【原文】2×NVIDIA RTX 4090，20轮，ViT tiny/small/base/large每卡批量512/256/128/64，时长及显存占用unknown。
why_for_us: 【建议】已有跨集直接属性评测，值得优先核对标签映射与各属性分母。先用冻结图像特征和源域属性头做对照，无需复刻多语言模型生成流程。
evidence: full-text｜主文通读，作者公开的期刊正文§1–7，重点§3.1–3.2、式12、§4、§5.1实验3及表2–3。另核官方README中的训练集和外测集说明。 可读作者稿 https://www.researchgate.net/publication/404605013_WBC-CLIP_A_multimodal_vision-language_framework_for_morphology_aware_white_blood_cell_analysis 。
```

```paper
title: Gated Attention-Augmented Double U-Net for White Blood Cell Segmentation
year: 2025
venue: Journal of Imaging 2025
honor: unknown
arxiv: 
doi: 10.3390/jimaging11110386
url: https://www.mdpi.com/2313-433X/11/11/386
code: none
role: analysis
route: failure
relevance: high
read_priority: skim
problem: 在细胞挤在一起或胞质与背景颜色接近时，怎样把白细胞核和胞质分开？
assumption: 【推断】不同来源的核、胞质标注与输入尺度足够可比，跨库分数差异才可以解释成模型的泛化差异。
mechanism: 【原文】两个 U-Net 先粗分再细化，用注意力引入远处像素信息，再用门控压低无关特征。附录按训练集和测试集列出分割结果矩阵。
transferable: 【建议】复现表 A8 的有向矩阵，在相同裁图和分辨率下逐项报告核、胞质 Dice、边界误差及核质比误差，再独立切换视野大小。
limitations: 【原文】重叠、染色伪影及胞质边界仍会导致失败。【核查】附录称留一法，但表按单一训练源列行。§3.2.2 描述中出现真值相乘，附录 A 表述不同，推理输入及目标域选模控制须核实。SegPC 原图和裁图同源，跨视野极值混入对象与尺度变化。
datasets: SegPC-2021、其派生的 Cropped SegPC-2021、CellaVision、JTSC、Raabin-WBC
metrics_numbers: 表 A8，GAAD-UNet 的 DSC，Raabin-WBC→本域=0.9119、→CellaVision=0.7822、→JTSC=0.3575，JTSC→本域=0.9714、→Raabin-WBC=0.3937，CellaVision→本域=0.9589、→SegPC-2021=0.0376
compute: §4.3 单张 RTX 3060 12 GB，训练时长 unknown，表 A5 在 224×224 和 512×512 输入下的推理时间分别为 66.48 ms、190.83 ms
why_for_us: 【建议】这组公开数据可低成本检验跨域失效是否集中在胞质。先复核迁移方向及标签一致性，再比较冻结表征，不能将该文数字当成 DINO 的性能。
evidence: full-text｜主文通读，另读附录，重点核对 §3.2.2、§4.1–4.5、表 A2、A5、A8、附录 F 与 H。原文跨集证据来自附录 F.1，不是正文表 4。
```

```paper
title: A Curated and Re-annotated Peripheral Blood Cell Dataset Integrating Four Public Resources
year: 2025
venue: Scientific Data 2025
honor: unknown
arxiv: 
doi: 10.1038/s41597-025-05980-z
url: https://www.nature.com/articles/s41597-025-05980-z
code: https://github.com/lugan113/TXL-PBC_Dataset
role: dataset
route: same-track
relevance: high
read_priority: skim
problem: 公开血涂片里的漏标、模糊和框标注差异，怎样处理才能比较检测算法？
assumption: 【推断】去掉严重重叠和失焦照片后，所剩图像仍能代表实际部署时的检测难度。
mechanism: 【原文】从四个来源筛选并重命名图像，人工先标 250 张，训练 YOLOv8n 生成其余候选框，再人工校正。混合数据按 882、252、126 张划分训练、验证和测试。
transferable: 【建议】用来源元数据还原原库，核对近重复后整库留出。将重标图与原图一一配对，用同一组预测分别对两版标签评分，估计漏标引起的表观降幅。
limitations: 【核查】表 1 排除 172 张红细胞严重重叠的 BCCD 图。混合划分没有证实未见来源的泛化，不能将整体用作四个母库的独立外测集。正文称 YOLOv8s 的 mAP50 最高，与表 3 数值不符。
datasets: TXL-PBC 源自 BCCD 160 张、BCDD 100 张、PBC 500 张、Raabin-WBC 500 张，合计 1,260 张、18,143 个框
metrics_numbers: 表 3，TXL-PBC 混合划分，YOLOv8s 总体 mAP50=0.978、mAP50-95=0.864，白细胞/红细胞/血小板 mAP50-95=0.899/0.918/0.774，YOLOv11s 总体 mAP50=0.984、mAP50-95=0.858
compute: GPU、显存及耗时 unknown，表 3 基线统一训练 100 轮，输入 320×320，批量 16
why_for_us: 【建议】可用轻量检测器在公开图像上建立按来源留出的基线。论文给出的混合分数只用于检查实现，核对原图后再定义外测。
evidence: full-text｜主文通读，核对 Methods 中 Dataset Selection、Data Integration、Dataset Splitting，图 9–10、表 1 与 3 及官方代码仓库。
```

```paper
title: An expert-level vision-language model for multitask diagnostic morphology in clinical laboratories
year: 2026
venue: npj Digital Medicine 2026
honor: unknown
arxiv: 
doi: 10.1038/s41746-026-02905-x
url: https://www.nature.com/articles/s41746-026-02905-x
code: https://github.com/newfyu/EQA2021-2025
role: collision
route: same-track
relevance: high
read_priority: skim
problem: 一个能读图、描述细胞和标出位置的模型，换到没用于训练的血液显微图像集后还有多准？
assumption: 【推断】给定各数据集的类别选项后，模型能把同一形态稳定对应到不同来源的标签。
mechanism: 【原文】Lingjian 先用短图注对齐图像和术语，再联合学习长描述、专业文本和框坐标，最后训练问答。Class II 的三套数据完全留出，直接按各集标签做单选，作者声明未用其训练、调参或早停。
transferable: 【建议】仿照 Class II 区分整集留出与集内测试。另设统一类别词表及同义词替换对照，检查模型对选项表述的依赖。
limitations: 【原文】约 10 万张专有训练图，未公开完整训练流程。BMEC 涉及相邻成熟阶段、低分辨率、紧裁剪和染色差异。【核查】这些因素未被单独干预。仅确认作者后训练阶段整集留出，无法独立排除基座或网络搜集图像重合。论文基座写 Qwen3-VL-8B-Instruct，指定的 1.0-Chat 模型卡写 Qwen2.5-VL-7B-Instruct，公开权重与论文版本的对应关系待核。
datasets: Class I 含 Raabin-WBC 局部细胞，Class II 为 LISC、WBC multiclass (Kaggle)、BMEC，Class III 含 PBC、Bone Marrow Cell Classification、Raabin-WBC 全视野等，另有 NCCL EQA、MRMC、MPB-394。
metrics_numbers: 【原文 Table 2，整集留出】Accuracy/macro-F1，LISC 五类=0.755/0.791，WBC multiclass 四类=0.935/0.903，BMEC 红系四类=0.641/0.625。【Table 1，官方集内划分】Raabin-WBC 五类=0.9932/0.9788。【Table 3，图像级 9∶1】Raabin-WBC 全视野定位 F1@0.5=0.857。【Table 4】EQA 血细胞 Accuracy=0.913，全项目=0.930。
compute: 【原文 Training implementation details】4×NVIDIA A800 80 GB，时长未报。
why_for_us: 【建议】以跨集结果及 EQA 评分脚本为对照依据，排除原模型重训路线。公开仓库中的 EQA 关键词评分与闭集分类任务不同。
evidence: full-text｜主文通读，核对 Fig. 3、Tables 1–6、Evaluation 与数据和代码声明，另核 GitHub 的 README、eval.py、score_results.py 及 https://huggingface.co/LingJianAI/Lingjian-1.0-Chat 模型卡。未通读补充文件或下载权重。 代码链接为 EQA 评测脚本。
```

```paper
title: CellSAM: a foundation model for cell segmentation
year: 2025
venue: Nature Methods 2025
honor: unknown
arxiv: 
doi: 10.1038/s41592-025-02879-w
url: https://www.nature.com/articles/s41592-025-02879-w
code: https://github.com/vanvalenlab/cellSAM
role: cross-domain
route: cross-domain
relevance: high
read_priority: skim
problem: 面对密集而形态差异大的细胞，怎样省去人手逐个点选的步骤并自动勾出边界？
assumption: 【推断】新图像仍能可靠检出每个细胞的外接框，且一个框足够确定要分出的对象。
mechanism: 【原文】检测器先和图像编码器一起学习输出一组框，再冻结编码器和掩码解码器，用真值框及掩码训练中间连接层。推理时用预测框自动提示分割。
transferable: 【建议】把通用显微图的“目标集合→逐框掩码”映射到外周血视野。在同一解码器上依次输入预测框、扰动真值框和真值框，量化定位噪声如何传到下游形态测量，后两种只作诊断性实验。
limitations: 【原文】形态偏离很大的 SH-SY5Y 少样本微调后仍困难。LIVECell 经过质量筛选，NeurIPS 挑战版另加血液学数据微调。【核查】全细胞实例、白细胞筛选、核与胞质语义分割是不同任务，不能直接对比其成绩。
datasets: TissueNet、DeepBacs、BriFiSeg、Cellpose、Omnipose、YeastNet、YeaZ、DSB 2018、H&E 合集、Phase400，另留出 LIVECell，并评测 NeurIPS 细胞分割挑战数据
metrics_numbers: 正文未以表给出该项，Extended Data Fig. 4a 图注明示留出 LIVECell 零样本实例 F1，Cellpose-generalist=0.13、CellSAM-generalist=0.40，非血涂片成绩
compute: Methods 的 Model implementation and training 报告通用版 CellFinder 为 8×A100 训练 6 天 12 小时，后续 1×RTX 4090 微调 1 天。Training CellFinder 段另列 8×H100。单张 A6000 测试的 20 张样本平均推理不足 1 秒/图，延迟与细胞数有关。
why_for_us: 【建议】只运行已发布的推理权重，锁定版本和预处理，先小批测显存。官方仓库议题 #90 指明 v1.2 权重限非商业学术使用，需 DeepCell 账户与令牌，训练原模型超出预算。
evidence: full-text｜主文通读，含 Methods 与扩展图注，核对图 1、2、Extended Data Fig. 1、4–5 和官方仓库的权重说明。未逐项核查单独补充材料。
```

```paper
title: Explainable AI identifies diagnostic cells of genetic AML subtypes
year: 2023
venue: PLOS Digital Health 2023
honor: unknown
arxiv: 
doi: 10.1371/journal.pdig.0000187
url: https://journals.plos.org/digitalhealth/article?id=10.1371/journal.pdig.0000187
code: https://github.com/marrlab/SCEMILA
role: dataset
route: same-track
relevance: high
read_priority: skim
problem: 只知道病人的白血病遗传分型，能否找出涂片里真正提示分型的少数细胞？
assumption: 【推断】经质控且可疑细胞较多的涂片上学到的分型线索，对临床难例仍有用。
mechanism: 【原文】用另训的 ResNet34 将每个细胞编码，再按疾病类别分别计算注意力并汇总为病人预测。专家复核每型各一例正确分类患者的细胞。
transferable: 【建议】比较分类别注意力与均值池化，按每位患者抽取的细胞数画性能曲线，再比较删除高权重细胞和等量随机删除的影响。
limitations: 【原文】单中心患者级五折，排除原始粒、早幼粒和中幼粒细胞合计不足 20% 的 AML 样本。专家复核只含四例优质且已判对的病例。【核查】官方仓库称 TCIA 去掉了原始预提取特征，公开原图可用，替换编码器属于改版。
datasets: AML-Hehr（MLL，2009–2020，筛选后 129 例 AML、60 名健康供者，81,214 张图，TCIA 10.7937/6PPE-4020）
metrics_numbers: 【原文 Fig. 2a】患者级五折 F1，PML::RARA=0.86±0.05，NPM1=0.75±0.06，CBFB::MYH11=0.69±0.09，RUNX1::RUNX1T1=0.75±0.15。
compute: 【原文 Training】单张 NVIDIA Tesla V100 约 15 分钟/折，仅聚合器，特征已预先提取。
why_for_us: 【建议】用公开图像和统一的冻结特征重做患者级对照。还可在 AML 内定义 PML::RARA 与其余三型的二分类，不纳入健康供者。
evidence: full-text｜主文通读，重点核对 Results、Fig. 1–3、Data cleaning、Training、Follow-up annotations 及官方仓库 §2.1。补充材料未逐项通读。
```

```paper
title: Deep learning for diagnosis of acute promyelocytic leukemia via recognition of genomically imprinted morphologic features
year: 2021
venue: npj Precision Oncology 2021
honor: unknown
arxiv: 
doi: 10.1038/s41698-021-00179-y
url: https://www.nature.com/articles/s41698-021-00179-y
code: https://github.com/sidhomj/DeepAPL
role: dataset
route: same-track
relevance: high
read_priority: skim
problem: 让模型利用整名患者的细胞来区分急性早幼粒细胞白血病与其他急性髓系白血病。
assumption: 【推断】平均多个细胞的证据可以抵消单细胞被赋予病人标签时产生的偏差。
mechanism: 【原文】比较按细胞训练和把一组细胞的预测取平均后按患者训练。以时间界限划分发现队列与验证队列。
transferable: 【建议】作为 Hehr 源模型的美国外部目标，同时复核前后时期分层、采样细胞数和患者标签。
limitations: 作者指出 2018 年前入组者全为 APL，存在染色年代混杂。原文验证是同院跨时间，24 名验证患者的精度有限。
datasets: Johns Hopkins DeepAPL，34 名 APL、72 名其他 AML，发现/验证 82/24。
metrics_numbers: 图2b viii、x 全细胞 MIL 病人级 ROC AUC，发现=0.912，验证=0.861。图2b x 验证早幼粒比例对照=0.611。
compute: unknown
why_for_us: 【建议】利用公开的逐病人特征先验证跨院二分类可行性，避免训练原文百模型集成。
evidence: full-text｜正文选读，摘要、图1–3、Results、Discussion 关键段、Methods 中病例选择、图像处理和训练、数据与代码声明，未逐节通读。
```

```paper
title: Computational analysis of peripheral blood smears detects disease-associated cytomorphologies
year: 2023
venue: Nature Communications 2023
honor: unknown
arxiv: 
doi: 10.1038/s41467-023-39676-y
url: https://www.nature.com/articles/s41467-023-39676-y
code: https://github.com/josegcpa/wbs-prediction
role: baseline
route: same-track
relevance: high
read_priority: skim
problem: 白细胞核形和红细胞形态在一位患者体内的变化幅度，能否帮助识别疾病和遗传亚型？
assumption: 【推断】在不同训练折反复出现的细胞形态群，换制片方式和扫描仪后仍代表相似的生物学特征。
mechanism: 【原文】Haemorasis 先做视野质控和细胞检测，再提取细胞与细胞核特征。一路用各特征的均值和方差做弹性网回归，另一路学习形态群并以其比例预测四种二分类结局。
transferable: 【建议】在同一批病人上比较均值、均值加方差、稳定形态群比例和注意力池化，分开报告纯图像及加血常规的结果。
limitations: 【原文】低对比和高颗粒度时核分割受限。疾病模型由 MLL 训练并在 CUH2 外测，但白细胞检测器曾在 CUH1 训练。【核查】未确认 CUH2 原始全片完整公开，不能把全流程称为从未接触剑桥中心。
datasets: MLL、CUH1、CUH2。MLL 全片见 BioImage Archive S-BIAD440，形态分析输入见 Figshare 10.6084/m9.figshare.19372292。
metrics_numbers: 【原文 Table 3】质控后 MLL=352、CUH1=54、CUH2=63 张。【原文 Fig. 3a 相关正文，指向补图 S7a】MLL 形态矩结合血常规预测 MDS 遗传亚型的五折 AUC=89.7%。【Fig. 7c–d】外测值只见图，不估读点值。
compute: unknown
why_for_us: 【建议】用作者公开形态数据先验证核特征异质性的价值，避免起步就重跑全片。该文直接连接了导师关注的核形态与病人级预测。
evidence: full-text｜主文通读，核对 Table 2–3、Fig. 3 与 Fig. 7 对应结果、Validation、Data availability 及官方复现说明。未通读补充文件。
```

```paper
title: AI-based hematological malignancy prediction from peripheral blood smears in a large diagnostic laboratory cohort
year: 2026
venue: Leukemia 2026
honor: unknown
arxiv: 
doi: 10.1038/s41375-026-02934-1
url: https://www.nature.com/articles/s41375-026-02934-1
code: https://github.com/marrlab/cAItomorph
role: benchmark
route: same-track
relevance: high
read_priority: skim
problem: 能否把每个病人的几百张外周血细胞图汇总，用于多种血液疾病的初步区分？
assumption: 【推断】恶性类别概率相加得到的风险，在病例谱和健康对照来源变动后仍有可比意义。
mechanism: 【原文】cAItomorph 用 DinoBloom 提取每个细胞的 768 维向量，Transformer 聚合约 500 个细胞，预测八类疾病和血红蛋白。五个模型集成，汇总六个恶性类别的概率做二分类。
transferable: 【建议】分别评价恶性筛查、急性白血病召回和亚型鉴别。用固定源域阈值，按异常细胞比例与健康供者或反应性对照分层。
limitations: 【原文】单中心回顾性开发，公开的是 409 人内部测试集，原 1,634 人训练集未随文发布。【核查】AML-Hehr 同属 MLL，且 DinoBloom 预训练涉及 AML-Hehr。APL-AML 只含 AML，无法估计恶性筛查特异度。不能据此推断八类跨中心性能。
datasets: MLL 2021–2022，内部测试 cAItomorph 10.82296/hmgu-nefeli.9bv4e-3ag16，外部 AML-Hehr、APL-AML。
metrics_numbers: 【原文 Fig. 1c、1h 及 Results】内部八类 Accuracy=0.72，恶性二分类 AUC=0.97。【Fig. 2d、补图 3a 对应正文】AML-Hehr 急性白血病敏感度=0.94，恶性二分类 AUROC=0.99。【Fig. 2e 对应正文】APL-AML 急性白血病敏感度=0.76，恶性检出敏感度=1.0。
compute: unknown
why_for_us: 【建议】可利用作者公开的三个队列的 DinoBloom-B 逐人特征另训轻量模型。原训练过程不满足全公开复现约束。
evidence: full-text｜主文通读，核对 Methods、Results、Fig. 1–2、Data availability 和官方仓库。期刊无独立摘要，另读同作者异题预印本（arXiv 2509.20402）摘要，数字以期刊版为准。
```

```paper
title: QG-MIL: A Gated Transformer Aggregator for Domain-Agnostic Multiple Instance Learning in Medical Imaging
year: 2026
venue: MICCAI 2026
honor: unknown
arxiv: 2606.20027
doi: 10.1007/978-3-032-38224-5_42
url: https://papers.miccai.org/miccai-2026/0839-Paper3611.html
code: https://github.com/unica-visual-intelligence-lab/QG-MIL
role: baseline
route: same-track
relevance: high
read_priority: skim
problem: 汇总一名病人的细胞时，怎样减少少数图像占据过大权重造成的不稳定？
assumption: 【推断】把注意力分给更多细胞有利于稳健预测，即使某些疾病的关键细胞非常少。
mechanism: 【原文】冻结图像编码器，按注意力头规范化查询与键，学习控制每个头或特征的输出，再对细胞加权汇总。每个队列单独训练，以固定留出的 20% 病人测试。
transferable: 【建议】在公开 APL-AML 上与普通 Transformer、均值池化及标准注意力模型同折比较，再将源域训练好的头冻结做外测。按稀有细胞比例检验分散注意力的代价。
limitations: 【原文】小队列中完整门控可能增大方差。【核查】跨任务共享架构并未固定一套分类器外测。文中 AML-Hehr 写 129 人五类，TCIA 另有 60 名对照。cAItomorph 使用 2,043 人，公开部分仅 409 人。官方仓库仅含模型定义。
datasets: AML-Hehr、APL-AML、cAItomorph、MSK Breast、LungHist700、Prostate Cancer。
metrics_numbers: 【原文 Table 3】APL-AML，冻结 DinoBloom-S，患者级 macro-F1（%），ABMIL=59.01±6.8，Transformer=64.44±6.8，QG-MIL=59.01±14.7，QG-MIL Deep=69.51±5.1。标准差取五个折模型在同一测试集上的表现。
compute: 【原文 §4】NVIDIA A100 PCIe 80 GB，数量与时长未报。QG-MIL 每袋 512、1024 个实例的推理分别约 7、18 GFLOPs。
why_for_us: 【建议】只取公开病人集和轻量聚合器。官方公共特征缓存为 DinoBloom-B，若用它须标注为改版。要对照表 3 应从公开图像重提 DinoBloom-S 或 L 特征。
evidence: full-text｜主文通读，核对 §3 实验协议、Table 3、§4、会议页 DOI 和官方代码仓库。表 3 称 macro F1，正文对 cAItomorph 又称 weighted F1，因此不引用该列。
```

```paper
title: Foundation-model cell features with multiple instance learning versus a whole-field neural network for leukemia subtyping from microscope-captured blood smear images: internal and external validation
year: 2026
venue: medRxiv 2026
honor: unknown
arxiv: 
doi: 10.64898/2026.11.29.26369245
url: https://www.medrxiv.org/content/10.64898/2026.11.29.26369245v1
code: none
role: collision
route: failure
relevance: high
read_priority: skim
problem: 用单细胞特征汇总得到的病人分类器在本院表现更好，换医院和相机后还能用吗？
assumption: 【推断】病人层面聚合细胞证据的规则可以跨采集条件沿用。
mechanism: 【原文摘要】比较整视野模型与冻结 DinoBloom 后按人汇总的模型，在 LeukemiaAttri 上原样测试，另做目标域重训聚合器的比较。
transferable: 【建议】将固定整个分类系统的外测和重训聚合器分成两种协议。对多设备拍摄的同一患者统一分组，按患者汇总不确定性。
limitations: 【核查】未获全文，摘要没有给出可逐项配对的模型与设备明细，外部只有白血病病例。不能把摘要中的正确率范围归给单一模型，也不能从内部宏 F1 减去外部正确率。未经同行评审。
datasets: Sheikh Shakhbout Medical City 内部队列、LeukemiaAttri 外部队列。作者声明只发布部分训练图像。
metrics_numbers: unknown
compute: unknown
why_for_us: 【建议】这是需优先核对原表的直接相关研究。源队列未完整公开，只用于界定选题与设计外测。
evidence: abstract-only｜已读 medRxiv v1 的标题、完整摘要和作者声明，未取得全文和结果表。仅将摘要中的外测受限现象作为线索。
```

```paper
title: Systematic review and meta-analysis of AI methods for immature WBC subtype classification
year: 2026
venue: Machine Learning with Applications 2026
honor: unknown
arxiv: 
doi: 10.1016/j.mlwa.2026.101017
url: https://www.sciencedirect.com/science/article/pii/S2666827026001829
code: none
role: survey
route: failure
relevance: high
read_priority: skim
problem: 检查不同论文对未成熟白细胞的识别能力是否能相互支持。
assumption: 【推断】各研究的类别定义足够接近，可以按亚型合并。
mechanism: 【原文摘要】按未成熟细胞亚型做诊断准确性系统综述和随机效应汇总，并评价偏倚风险。
transferable: 【建议】按原始队列去重，单独看早幼粒细胞等相邻阶段。
limitations: 摘要指出纳入研究共用同一基准，存在选择与评估偏倚，无法证明外部泛化。
datasets: 同一基准的多篇原始研究，数据集名称未从摘要核定。
metrics_numbers: unknown
compute: unknown
why_for_us: 【建议】作为成熟度混淆和同源证据的综述入口，不取汇总数字做复现目标。
evidence: abstract-only｜已读出版社完整结构式摘要，含方法、结果、结论与局限。未核正文和合并表。
```

```paper
title: Multimodal AI in hematology: a systematic review of fusion approaches for automated diagnosis of blood disorders
year: 2026
venue: The Egyptian Journal of Internal Medicine 2026
honor: unknown
arxiv: 
doi: 10.1186/s43162-026-00746-4
url: https://link.springer.com/article/10.1186/s43162-026-00746-4
code: none
role: survey
route: failure
relevance: medium
read_priority: later
problem: 检查血片图像与临床信息结合时，支持其有效性的外部验证有多少。
assumption: 【推断】不同疾病的偏倚评估仍能为血液学影像研究提供共同检查项。
mechanism: 【原文】按 PRISMA 筛选，按研究类型审查偏倚和证据质量。
transferable: 【建议】给病人模型列一张偏倚清单，单列外部数据、不同病例谱、额外元数据和选择过程。
limitations: 跨疾病和模态，不能把其外部验证比例解释成血细胞基础模型的总体比例。
datasets: 40 项血液学多模态研究。
metrics_numbers: unknown
compute: unknown
why_for_us: 【建议】帮助界定病人级证据，暂不依赖缺失的临床协变量。
evidence: full-text｜正文选读，摘要、方法中偏倚评价、结果与讨论、Challenges and limitations，未逐项复核纳入研究。 Challenges and limitations 正文称 40 项中 5 项含独立外部验证，无可直接比较的任务表值。
```

```paper
title: Pathology Foundation Models are Scanner Sensitive: Benchmark and Mitigation with Contrastive ScanGen Loss
year: 2025
venue: arXiv
honor: unknown
arxiv: 2507.22092
doi: 
url: https://arxiv.org/abs/2507.22092
code: none
role: cross-domain
route: cross-domain
relevance: high
read_priority: skim
problem: 测同一块组织换扫描仪后，整张切片的预测能变化多少。
assumption: 【推断】同一标本各次扫描之间的变化主要属于应当消除的采集差异。
mechanism: 【原文】在冻结表征上训练投影，让相同标本在不同扫描仪下靠近、同仪器的不同标本分开。联合评估疾病排序和标本内预测的变异系数。
transferable: 【建议】将标本替换为病人或已核实的同一细胞。先只借成对评价，训练时若使用配对设备就要另留未见设备。
limitations: 多扫描仪集合参加了辅助训练和验证。表2 部分聚合器一致性提高而 AUC 下降，接近零的预测也会令变异系数不稳。
datasets: CPTAC、TCGA 非小细胞肺癌，多扫描仪 323 份标本。
metrics_numbers: 表2 H-Optimus-0 特征，DS-MIL 的 EGFR AUC 0.834→0.828，扫描仪变异系数 0.265→0.214。表1 Phikon 的 AUC 0.738→0.768。
compute: unknown
why_for_us: 【建议】只移植到公开 LeukemiaAttri，所需是重复采集关系，不依赖原肺癌队列。
evidence: full-text｜主文通读，arXiv v1 §2.1–2.3、§3.1–3.4、表1–2和讨论。
```

```paper
title: Evaluating batch correction methods for image-based cell profiling
year: 2024
venue: Nature Communications 2024
honor: unknown
arxiv: 
doi: 10.1038/s41467-024-50613-5
url: https://www.nature.com/articles/s41467-024-50613-5
code: https://github.com/carpenter-singh-lab/2023_Arevalo_BatchCorrection
role: cross-domain
route: cross-domain
relevance: high
read_priority: skim
problem: 去掉实验批次痕迹时，怎样知道是否也丢掉了真实的生物差异。
assumption: 【推断】重复化合物产生的形态相似性可代表希望保留的生物信息。
mechanism: 【原文】在五种实验室和仪器条件下比较十种校正方法。把批次混合度和生物信号保留程度分别量化。
transferable: 【建议】将化合物重复对应到同一细胞重拍或同一患者，先按类型分层，再看设备可辨度和微小形态检索能力。
limitations: 多批次联合校正通常会读入目标分布。化合物身份也不等同于患者的临床属性。
datasets: JUMP Cell Painting。
metrics_numbers: 图5A 内嵌数表，场景4 批次校正/生物信号/综合，Scanorama=0.59/0.53/0.55，Seurat CCA=0.56/0.56/0.56。
compute: unknown
why_for_us: 【建议】两类评价可在缓存特征上实现，不需要重跑原始高通量实验。
evidence: full-text｜正文选读，摘要、五场景结果与讨论重点段、Methods 的评价指标、图5A与代码声明，未通读全文。
```

```paper
title: Avoiding Leakage Poisoning: Concept Interventions Under Distribution Shifts
year: 2025
venue: ICML 2025
honor: unknown
arxiv: 2504.17921
doi: 
url: https://proceedings.mlr.press/v267/espinosa-zarlenga25a.html
code: https://github.com/mateoespinosa/cem
role: cross-domain
route: cross-domain
relevance: high
read_priority: skim
problem: 解释为什么人工改对属性后，模型在新环境仍可能给错类别。
assumption: 【推断】属性预测的不确定程度能反映样本特有信息是否值得保留。
mechanism: 【原文】把属性表示拆成共用部分和样本残差，用预测熵调节残差。逐步替换为真属性，观察最终分类是否恢复。
transferable: 【建议】对真实、硬预测、软概率及含残差的形态输入做等容量比较，用可用标注做离线纠错曲线。
limitations: 作者指出属性不可读或标注不完备时无法完全恢复。自信但错误的属性可能不触发抑制。文中泄漏指属性之外的信息，区别于病人跨集合。
datasets: CUB、AwA2 及其概念不全版本、CIFAR10、CelebA、TravelingBirds 等。
metrics_numbers: 表1 CUB 域内 MixCEM 任务准确率/平均属性 ROC-AUC（%）=76.54±0.14/88.00±0.44，Vanilla CBM=70.97±0.76/89.80±0.14。外域干预见图4–5。
compute: 附录 Resources，共享集群 4×NVIDIA Titan Xp，含开发、消融和基线合计约 500 计算小时，非单模型。
why_for_us: 【建议】只需复用属性干预思路，不做原论文全套训练。
evidence: full-text｜正文选读，PMLR 摘要、原稿方法、表1、图4–5及讨论和资源段，未通读证明和全部实验。
```

```paper
title: WILDS: A Benchmark of in-the-Wild Distribution Shifts
year: 2021
venue: ICML 2021
honor: unknown
arxiv: 2012.07421
doi: 
url: https://proceedings.mlr.press/v139/koh21a.html
code: https://github.com/p-lambda/wilds
role: cross-domain
route: cross-domain
relevance: high
read_priority: skim
problem: 把换相机、换医院和人群构成变化造成的性能损失分开测量。
assumption: 【推断】选定的域划分与部署差异相符，域内参照能够回答相应的反事实问题。
mechanism: 【原文】将训练集固定比较不同测试域，或将测试集固定改变训练来源，另报脆弱子群。
transferable: 【建议】相机位置映射到设备或中心，固定 A 训练比较 A/B，另设 B 监督参照，在相同 B 测试上比较。保留普通经验风险最小化基线。
limitations: 不同数据集的域内对照定义不同。使用目标训练图像的固定测试参照只能用于事后解释。
datasets: iWildCam2020、Camelyon17、RxRx1、GlobalWheat 等十个数据集。
metrics_numbers: 表1 固定训练，iWildCam2020 宏 F1 47.0 (1.4)→31.0 (1.3)，Camelyon17 平均准确率 93.2 (5.2)→70.3 (6.4)。括号为标准差。
compute: unknown
why_for_us: 【建议】用同样的拆解判断新数据本身难度与转移代价，在源域选模后一次性封存评估。
evidence: full-text｜正文选读，已读摘要、问题设置和数据说明重点段、§5–6、表1–2与代码入口，未通读附录及所有数据集章节。
```
