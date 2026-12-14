# WR-035 ｜ 基础模型发布后，研究者如何发现并证实下一个值得解决的问题？

**实际检索日 2026-12-12**（多伦多当地，UTC 2026-12-13）　主查 2020 年至检索日，近一年专查 2025-12-13 至 2026-12-12。公开日期、录用、出版年与代码可用性分别处理。

[研究地图](#map) · [A 预训练](#a) · [B 诊断](#b) · [C 复用](#c) · [D 其他领域](#d) · [E 显微与病理](#e) · [F 医学影像](#f) · [跨领域比较](#cross) · [阅读顺序](#read) · [检索记录](#search) · [入库建议](#catalog)

<a id="map"></a>

## 1. 研究地图

一张原表就能让人重新考虑该选哪个模型。假设团队有标签，允许更新最后一个 Transformer 块。如果只按冻结特征的线性分类成绩筛选，就会提前淘汰实际预算下更好的 MAE。把横轴从 0 个块移到 1 个，**MAE 与 MoCo v3 的顺序就反转了**。[P01 图9](https://openaccess.thecvf.com/content/CVPR2022/papers/He_Masked_Autoencoders_Are_Scalable_Vision_Learners_CVPR_2022_paper.pdf#page=7)。另一种错误发生在题目里。把图片和错句留在原处，只补一个意思没变的真句，DAC-LLM 相对原 CLIP 在替换题上的优势从 26.0 缩到 2.1 个百分点。[P29 表1–2](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/02149.pdf#page=8)。前一个结果改变训练预算的分配，后一个先改变验收办法。

也有足以回到训练过程的证据。**同一条训练轨迹**里，分类还在进步，冻结分割已经退步，这直接影响要用冻结特征做分割的团队。此时才有依据查哪个阶段该干预。直到晚期教师也能追回大部分损失，才知道“必须保存早期知识”说得太满。[P09 §4 图5–9](https://arxiv.org/html/2508.10104v1#S4)。还有人从意外成功开始。无掩码标注的模型显出轮廓，后来者把它变成可以用真框验收的候选框生成器，又由这个具体读出发现了新模型的失败。[P05 图1](https://openaccess.thecvf.com/content/ICCV2021/papers/Caron_Emerging_Properties_in_Self-Supervised_Vision_Transformers_ICCV_2021_paper.pdf) → [P20 表1](https://www.bmva-archive.org.uk/bmvc/2021/assets/papers/1339.pdf) → [P21 表3](https://proceedings.iclr.cc/paper_files/paper/2024/file/0b408293619f725fd30162af057e531a-Paper-Conference.pdf)。

下表按使人改变选择的观察分组。箭头表示阅读路径，每条路径实际有无继承参数，见第 2 节。跨篇数值仅在下文指出的同一协议内相减。

| 旧方法通常怎样用 | 后来者观察到什么 | 哪个后果值得在意 | 对应前作与后作 | 实际改变哪一步 | 最强反例或边界 |
|---|---|---|---|---|---|
| 冻结后用一种探针筛模型 | 解冻一个块就改变排序 | 错删适合实际预算的候选 | [P01 图9](https://openaccess.thecvf.com/content/CVPR2022/papers/He_Masked_Autoencoders_Are_Scalable_Vision_Learners_CVPR_2022_paper.pdf#page=7)、[P18 图2、5](https://link.springer.com/article/10.1007/s11263-025-02402-w) | 用真实可更新量复查 | 大范围平均秩相关仍高 |
| 按小实验确定删哪些数据 | 同池多看几轮，筛法排名翻转 | 删掉长训练能利用的样本 | [P15 表3](https://proceedings.neurips.cc/paper_files/paper/2023/file/56332d41d55ad7ad8024aac625881be7-Paper-Datasets_and_Benchmarks.pdf#page=7) → [P16 图2](https://openaccess.thecvf.com/content/CVPR2024/papers/Goyal_Scaling_Laws_for_Data_Filtering--_Data_Curation_cannot_be_Compute_CVPR_2024_paper.pdf#page=2) | 把筛选规则和总采样次数一起选 | 小预算下严筛有实益 |
| 取最后一次训练结果交付 | 分类与分割峰值不同时出现 | 以分类选模损失定位信息的可读性 | [P08 表3](https://arxiv.org/pdf/2304.07193#page=8) → [P09 图5、9](https://arxiv.org/html/2508.10104v1#S4) | 分时测量，后期约束图块关系 | 晚教师也有效，修复前换层对照仍缺 |
| 从局部相似度生成目标框 | 一部分模型的种子落在重复背景 | 无标注单框发现失效 | [P21 表3](https://proceedings.iclr.cc/paper_files/paper/2024/file/0b408293619f725fd30162af057e531a-Paper-Conference.pdf) → [P22 表5](https://proceedings.neurips.cc/paper_files/paper/2025/file/51bae6441380c4c4cab87f430be89ac2-Paper-Conference.pdf) → [P23 表1](https://openaccess.thecvf.com/content/CVPR2026/papers/Shi_Vision_Transformers_Need_More_Than_Registers_CVPR_2026_paper.pdf) | 从投影、层到推理期搬移激活 | OpenCLIP 的 value 几乎不受益 |
| 只给改错的描述 | 正确改写也被压低 | 错选检索模型和训练负例 | [P28 表4](https://proceedings.neurips.cc/paper_files/paper/2023/file/efe406d6d2674d176cdcd958ce605d17-Paper-Conference.pdf) → [P29 表1](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/02149.pdf#page=8)、[P30 表3](https://proceedings.neurips.cc/paper_files/paper/2024/file/b8b93c48f5bfa385d071342089d70422-Paper-Datasets_and_Benchmarks_Track.pdf) | 保留难正例，反向检索 | 交换题仍有收益 |
| 先拟合头再全调 | 位移小的版本在新域反而差 | 旧分类器的能力未必保住 | [P37 表2](https://openreview.net/pdf?id=UYneFzXSJWh) → [P38 附表4](https://proceedings.iclr.cc/paper_files/paper/2024/file/5a6e712ca15732a17039f428a4816809-Paper-Conference.pdf#page=17) → [P45 表2](https://arxiv.org/pdf/2605.29380) | 加全零头、类名头，同步测旧任务 | 不同日程再现相反方向 |
| 只看新增参数或标称精度 | 参数降而耗时不动，少数极值改变整层精度 | 算力预算或正确率落空 | [P46 表1–4](https://openaccess.thecvf.com/content/CVPR2025/papers/Kim_Faster_Parameter-Efficient_Tuning_with_Token_Redundancy_Reduction_CVPR_2025_paper.pdf)、[P36 附表15](https://arxiv.org/pdf/2510.04547#page=25) | 分测实际时间、共享量化范围 | 简单合并已近同速，强八位基线足够 |
| 把可用传感器全部接入 | 换聚合比多一路观测更有用 | 同批地块分错更多 | [P47 表4](https://proceedings.neurips.cc/paper_files/paper/2023/file/11822e84689e631615199db3b75cd0e4-Paper-Conference.pdf) → [P48 附表A3–A5](https://arxiv.org/pdf/2412.04204) | 光学单路与联合分开验证 | 未验证光学缺测时的价值 |
| 默认变换不改身份 | 同样旋转，一类改善，一类错位被接受 | 合格品参考库改变缺陷定义 | [P55 补图13](https://openaccess.thecvf.com/content/WACV2025/supplemental/Damm_AnomalyDINO_Boosting_Patch-Based_WACV_2025_supplemental.pdf) → [P56 补表5、11](https://openaccess.thecvf.com/content/CVPR2026/supplemental/Lendering_SubspaceAD_Training-Free_Few-Shot_CVPR_2026_supplemental.pdf) | 按类别取消旋转 | 未测固定误报下的工厂漏报率 |
| 用复现性或特征相似度选权重 | 技术一致、目标匹配、分类稳定可以分离 | 错选筛选或分类用的表征 | [P64 表1、图2](https://pmc.ncbi.nlm.nih.gov/articles/PMC13736651/)、[P69 图8](https://doi.org/10.1007/s10278-026-02354-8) | 同时追踪复测与最终任务 | 同一化合物不能替代同靶异物 |
| 取中心图、真值框作标准输入 | 换中心、补切片或换画框者，原优势改变 | 影响转诊标签识别或标注负担 | [P75 表2–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC12809483/)、[P76 图4](https://pmc.ncbi.nlm.nih.gov/articles/PMC13076996/)、[P80 表4–5](https://arxiv.org/abs/2603.10541) | 检验图像来源、可见范围和交互过程 | [P81 图3](https://pmc.ncbi.nlm.nih.gov/articles/PMC12144204/) 测到省时，未测患者结局 |

### 哪些成果无需发布新底座

**测量本身就能结案的部分。** [P10 表1及补表4](https://openaccess.thecvf.com/content/CVPR2023/supplemental/Walmer_Teaching_Matters_Investigating_CVPR_2023_supplemental.pdf) 划清最后层和输入分块的影响，[P33 图3、表1](https://ojs.aaai.org/index.php/AAAI/article/download/37757/41719) 测同一对象由不同人画框的变异，[P54 表5](https://openaccess.thecvf.com/content/ICCV2025/papers/Hasson_SciVid_Cross-Domain_Evaluation_of_Video_Models_in_Scientific_Applications_ICCV_2025_paper.pdf) 把外观已够用的行为识别和必须追踪位置的任务拆开，[P69 图8](https://doi.org/10.1007/s10278-026-02354-8) 检验按相似度选模型会不会选错。它们即使不提供新的通用权重，也交付了如何挑模型、如何验收的答案。另有 [P22 算法1](https://proceedings.neurips.cc/paper_files/paper/2025/file/51bae6441380c4c4cab87f430be89ac2-Paper-Conference.pdf) 和 [P41 表1](https://openaccess.thecvf.com/content/CVPR2026/papers/Lee_Looking_Beyond_the_Window_Global-Local_Aligned_CLIP_for_Training-free_Open-Vocabulary_CVPR_2026_paper.pdf) 改前向，不更新权重，但需要额外计算或选择参数。

**数据、规模和成本本身的贡献。** 同量 142M 的策划让 iNat18 增 14.3 个百分点而 ADE 低 0.8 点，价值有任务方向。固定预训练配方延长采样，动作分类与深度都改善。跳过遮挡占位符则能在同一硬件明显缩短训练。三者各自回答“买什么样的数据”“要不要继续算”“相同图像上能否少算”，分别见 [P08 表2](https://arxiv.org/pdf/2304.07193#page=8)、[P04 表3c](https://openaccess.thecvf.com/content/CVPR2026/papers/Zoran_Recurrent_Video_Masked_Autoencoders_CVPR_2026_paper.pdf#page=7)、[P01 表1–2](https://openaccess.thecvf.com/content/CVPR2022/papers/He_Masked_Autoencoders_Are_Scalable_Vision_Learners_CVPR_2022_paper.pdf#page=7)。下文不以入选数估计任何路线的流行程度。

<a id="cases"></a>

## 2. 从原方法的使用后果追到最强反证

**读法。** 每组末尾依次判断问题、操作、机制。直接支持只覆盖文中那一层结论。局部消融能证明输出对某个开关敏感，若多种解释预测相同，机制仍只算间接。作者未报告的私下发现顺序一律未知。未注明区间的单元格保留原表点估计，未核到差值的配对不确定性，不据此宣称等效。全文“点”在百分尺度上指百分点，mIoU、AP 等按原表尺度，0–1 小数不擅自改成百分数。

<a id="a"></a>

### A　重新预训练的理由，能否独立于新模型的分数成立？

出版年或预印本版本年　2020 年 [P11](#p11)　·　2021 年 [P05](#p05)、[P13](#p13)、[P14](#p14)　·　2022 年 [P01](#p01)、[P06](#p06)、[P07](#p07)　·　2023 年 [P02](#p02)、[P03](#p03)、[P10](#p10)、[P12](#p12)、[P15](#p15)　·　2024 年 [P08](#p08)、[P16](#p16)　·　2025 年 [P17](#p17)、[P18](#p18)、[P19](#p19)　·　2026 年 [P04](#p04)、[P09](#p09)

#### 先看会把选模顺序翻过来的两种证据

**只冻结到哪一层，就能改变谁值得继续用。** 假如组里能用标签更新末端一层，却先按冻结特征的线性分类淘汰候选，就可能淘汰在真实预算下更好的模型。He 等 [P01 图9、§4.3][a-mae] 把 ImageNet-1K 上两个 ViT-L 的横轴换成解冻块数。0 块时 MAE 73.5%、MoCo v3 77.6%，1 块变成 81.0%、79.9%，4 块为 84.2%、81.6%。差距从 73.5−77.6＝−4.1 到 81.0−79.9＝+1.1 个百分点。只更新最后一块里的 MLP，MAE 已有 79.1%。这是一张**能否用目标监督更新表征**的决策图。不能据此说在完全冻结的使用条件下已经赢了，或非线性信息已被某种探针完整恢复。

- **便宜的反证。** 不必先重训。Walmer 等 [P10 表1、图9–10][a-teach] 在相同 ViT-B/16 规格上逐层寻找峰值。ImageNet 20-NN 的最佳层，DINO、MoCo v3、MAE 均是第12层。DAVIS 传播的最佳 J&F 为 0.60（12）、0.61（11）、0.54（12），SPair-71k 对应 PCK@0.1 最高的却是 CLIP 第8层的 30.70。层数括号是遍历后的最佳值，含选层优势。这里既有“换层会改变结论”，也有“该模型最后一层仍最好”。冻结局部匹配也给“掩码方法在稠密任务一概更好”提供反例。
- **解释的边界。** Park 等 [P02 图1–7、10–12、附表 A.1][a-park] 的主比较是 IN1K 的 MoCo v3 与 SimMIM，扩展到 DINO、BEiT、MAE。其图1混用了已有成绩与标 † 的百轮规模复训。图4的查询与注意位置归一化互信息、图7的图内 token 奇异值谱、图11分层线性分类分别测三件事。后层对不同查询变得相似，和整个模型对不同图片给同一表示有别。图12混合损失可兼顾两种评价，却没有单独操纵互信息并固定其余因素。近似结果可能也来自架构。Marks 等 [P18 §3–4、图2、5][a-marks] 将 DINO、MoCo v3 的 RN50 换到 ViT-B/16，在微调对线性成绩的回归图上均跨过拟合线。作者认为架构很重要，这无法抹去 P01 同架构内的反转。26 个模型、11 个迁移集，归一化后线性和近邻对域外指标平均秩相关分别 0.85、0.84，说明平均筛选仍有用。三次重复仅覆盖每个协议和数据集选取的一个模型。
- **这何时真支持重训？** 看 [P01 表1a、c、d、f及表2][a-mae]。同一 IN1K、ViT-L/16、800 轮、遮 75%，编码器处理占位符与跳过占位符，线性 59.6→73.5、全调 84.2→84.9，128 个 TPU-v3 核同实现 42.4→15.4 小时。224 边长时每图 196 个图块只编码 49 个，解码仍补齐。作者[实现][a-maecode]的 `forward_encoder` 先丢块，`forward_decoder` 才拼占位符。若瓶颈是预训练时间，收益有直接分母。若认定必须额外训练离散分词器，表1d 同配方归一化像素与 dVAE 的全调为 85.4、85.3，第7页脚注2复现 BEiT 配方却是像素 83.5、离散 85.2。不同配方下方向可变。解码器 1→8 块的线性增益 73.5−65.5＝8.0 个百分点，全调只差 0.1。最后两组没有等效性检验。

**三项判断。** 问题有直接支持（可用一块预算时选错）。操作有直接支持（同一读出预算的名次、同硬件计时）。机制仅有间接支持（末层为重建专化可以解释，适配时重新学会分类同样可能）。P02、P10、P18 是不同团队的交叉检验，共用若干公开权重或任务，并非三次复现图9。

**同一图像池筛得越严越好？先固定会看多少次。** 若采购的是训练算力，按小预算得出的排序删掉图像，后期可能只剩反复看过的例子。Gadre 等 [P15 表2–3、图2、§3.2][a-dc] 给了可重算的起点。过滤轨道从同一候选池挑子集，用统一 CLIP 配方反复采到规定次数。英文、长度、OpenAI CLIP 图像聚类与 ImageNet 训练图邻近性等参与筛选。测试近重复做过过滤，不能据此排除所有同源暴露。

| 只在本行内比较 | 全池 | 仅取 L/14 分数前 30% | 再与图像筛选求交 |
|---|---|---|---|
| small，ViT-B/32，累计 12.8M 对，38 集均值 | 12.8M，0.132 | 3.8M，0.173 | 1.4M，0.144 |
| medium，ViT-B/32，累计 128M 对，同上 | 128M，0.258 | 38M，0.328 | 14M，0.328 |
| xlarge，ViT-L/14，累计 12.8B 对，同上 | 12.8B，0.621 | 3.8B，0.650 | 1.4B，0.663 |

每格前数是子集条目数，不能保证语义独立。medium 同一均值还掩盖了 ImageNet 0.273→0.297 与检索 0.251→0.231 的反向移动。跨行池、架构或算力有变。**真正切开变量的后作**是另一团队 Goyal 等 [P16 图2–4、§3.1–3.3][a-goyal]。固定 DataComp medium 的 128M 池与 B/32，把总采样从 32M 扫至 640M。按 LAION 规则留下约一成，128M 时领先，超过约 450M 次采样后全池反超。前 10%–20% 与前 40% 也会倒序。横轴按图注为样本次数，并非优化步数。这里看 18 项，没复算 P15 的 38 项。换规则后仍有类似走势，支持重复收益递减。也可能来自被删内容覆盖不足，且筛选教师与建索引成本在训练预算外。

**三项判断。** 问题有直接支持（同池排序反转）。操作有直接支持（给定预算下放宽筛法可赢）。机制仅有间接支持（质量分桶与复用曲线，未完全拆分覆盖、多样性和重复）。这两篇直接改变数据保留决策，没要求发布新架构。

#### 训练得更久，使用者反而应回退到旧检查点吗？

**原有成功。** Caron 等 [P05 图1、表2、5、7][a-dino] 的图像级自蒸馏只要求不同视图预测一致，ViT-S 在 ImageNet 的近邻 74.5% 已接近线性 77.0%。注意图能勾出主体，冻结图块还可在 DAVIS 传播标签。因而既做分类又交付像素特征成了具体需求。两个独立团队给了不同检验。

1. **哪里值得施加局部约束？** Yun 等 [P06 图1、表1–4、6][a-patch] 发现不同查询块可能指向相似位置。图1没统计发生率，也没有把当事像素的错误单独计数。真正能改变设计的是表4，固定 COCO train2017、ViT-Ti/16、200 轮，DAVIS 冻结传播 J&F，原配方 55.1，3×3 邻域挑 4 个相似块再聚合 57.0，改为全图挑 4 个反跌至 47.3，改为均值聚合只有 51.4。另看表6，保留结构将局部损失权重设为 0 是 55.3。它支持**局部范围和聚合共同起作用**，未证明每个近邻都同一语义。原文图中的“塌缩”与 P02 的相似现象可比较，P02 文献表未见这篇或 SelfPatch，两者无已证实的开发继承。
2. **普通任务头够不够？** [P06 补表1–2][a-patchsup] 的 ADE20K，Semantic FPN 40k 步 38.3→41.2 mIoU，UPerNet 160k 步 42.3→43.2。旧训练配强头长日程已超新训练配弱头。不能分离头和日程，主比较也用了公开 DINO 300 轮对联合训练 200 轮（后者每轮约慢 21%）。补表2分类 75.1→75.6，表内均标 300 轮，不能拼成同一组 200 轮权重的保留证明。[代码入口][a-patchcode]同时给对手和联合模型，沿用配方不代表从前者参数继续训练。
3. **预测什么？** Zhou 等 [P07 图3、第8–9页 tokenizer 消融][a-ibot] 用移动平均教师在未遮挡视图给出图块目标，联合跨视图全局蒸馏。ViT-S/16，300 轮，不用多裁剪，去全局项的特定配置仅 9.5% k-NN、29.8% 线性。固定 DINO 作 tokenizer 的 k-NN 为 44.3%，联合方案 69.1%。不能扩大成所有纯重建都会失败，P01 已经给出反例。Oquab 等 [P08 表3][a-d2] 在后来的大型配方移除再放回 iBOT 掩码项，ADE20K 线性 mIoU 44.2→47.1，Oxford-M 检索 mAP 64.3→63.9。换成考察 KoLeo 项，检索 55.6→63.9，分割 47.2→47.1。局部预测和实例检索的诉求确实可分。

**更强的诊断来自同一训练轨迹。** Siméoni 等 [P09 预印本 v1 §4.1–4.3、图5–9][a-d3] 明说在 v2 已较轻地见过退化。ViT-g 和 7B 的 ImageNet 分类继续变好，Pascal VOC 冻结线性分割却在约 200k 步后回落。到 600k 步，图块与无关位置的相似度明显升高。此时已有寄存器，图块范数稳定。正式期刊[补图20、§B.2][a-d3sup]另做 7B、150k 步对照，无处理与 4 个寄存器的 ImageNet 线性为 86.4 与 86.6，ADE20K 为 53.2 与 53.0。清掉高范数异常，没有带来这里的分割上涨。该早期短跑不能替代百万步实验。通道维极值又是另一现象，作者报告训练时压制有损，推理时移除影响小。

**操作与最强反例。** 在 1M 步后用早期教师约束图内图块两两相似关系，保留原有损失并调整权重，约每 10k 步更新教师。图9b 读成三个对照最清楚。

| 教师与尺度 | IN1K 线性 ↑ | ADE mIoU ↑ | NYU RMSE ↓ |
|---|---:|---:|---:|
| 基准 | 88.2 | 50.3 | 0.307 |
| 200k，同尺度 | 88.0 | 53.6 | 0.285 |
| 200k，教师倍边长再下采样 | 88.0 | 55.7 | 0.281 |
| 100k，教师倍边长 | 87.9 | 55.7 | 0.284 |
| 1M，教师倍边长 | 88.1 | 54.9 | 0.290 |

较晚的教师也能恢复相当部分，弱化“必须找回早期知识”的解释。没有同预算、无教师、只换中间层或重新调各损失权重的完整对照。[P09 正式补充 §C.5、图21][a-d3sup] 也检查了层选择，深度、跟踪和三维对应约在第32层达到峰值，比末层仅略好。这是成品的分层评测，不能说明在修复前的 1M 步检查点换层也能替代续训。基准用批量 4096、两张 256 和八张 112 裁剪，约 3.7M token/批，百万步约 4.096B 图像抽样，不能等同于 LVD-1689M 的独立规模。额外教师前向和高分辨率适配另计。

**三项判断。** 问题有直接支持（冻结分割与分类分化）。操作有直接支持（图9b 有同教师不同分辨率），完整训练包相对便宜替代的必要性未测。机制存在相反证据（高范数不足以解释后期退化，晚教师也有效）。v1 于 2025-08-13 公开，期刊补件页眉 2026-04，[TMLR 论文目录](https://jmlr.org/tmlr/papers/)列 2026-05，独立复评窗口有限。[OpenReview 检索到的送审稿第14页](https://openreview.net/pdf?id=2NlGyqNjns#page=14) 已将 v1 图9b 拆为图10b、表3，后者注明两种续训各 70k 步，NYU 基准图内写 0.307、表内 0.306。上表沿用 v1 图9b，二者不重复计数。这里的时间线仅指公开结果，研究者私下先看到哪张图未知。

#### 聚类、对比与视频给出的另外三种反例

**一次通过的图像流，为什么还要聚类？** Caron 等 [P11 §5、图3][a-swav] 把跨轮的聚类分配换成批内软分配，跨视图互相预测。800 轮 8 裁剪，DeepCluster-v2 与 SwAV 的 ImageNet 线性为 75.2% 和 75.3%。前者需要重扫数据，单遍训练才是分水岭。[补表8–9][a-swavs] 在另一个 400 轮设置下，学习原型 73.9%，固定随机原型也有 73.1%。仅此不能断定模型发现了类别中心。真正可以追问的是，防止所有图像挤到少数原型的约束，是否也压掉了下游需要的长尾信息。

- [代码][a-swavcode] `distributed_sinkhorn` 先按行归一再除以 K，接着按列归一再除以 B，默认迭代三次。Assran 等 [P12 命题4、图3、附录 J 表5][a-prior] 直接改其目标边际。固定 ResNet-50、100 轮、同一 iNat18 下游线性评测，均匀→幂律（指数 0.5），用 iNat18 预训练时 33.8→35.3，用 ImageNet 预训练时 44.4→42.6。前者 CLEVR 计数 70.7→72.2，距离却 70.6→68.6。附录文字误指表6，按表题和行名取表5。只看 iNat18 下游仍不能指定哪种先验。合成 CIFAR10 加长尾 MNIST 数字的检验用的是 PMSN，不能算又一次 SwAV。两篇共有 Misra、Bojanowski。**三项判断**为问题有直接支持、操作有直接支持、机制仅有间接支持。两真实预训练集还同时改变了图像内容、样本量和类别粒度，类别频率也不等于原型占用率。每种组合仅见一次预训练，不能推总体效应。
- **同一张图的裁剪都值得同等信任吗？** Yu Wang 等 [P13 图1、表1、3、5–6][a-uota] 在原代码上复训，用多视图特征相对中心的距离给增强样本降权。IN100、RN18、批量128、200 轮、10 次预训练的冻结线性均值±标准差，SwAV 为 81.1±0.2→82.2±0.2，BYOL 75.3±0.2→76.2±0.1。IN1K、RN50、批量256、200 轮、2×224+6×96 的复现 72.7→73.5，4 张 V100 上 179.2→181.5 小时。表5 最低权重组与干净图可分 99.8%，最高权重组仍 84.9%，两组干净图仅 49.7%。五等分由自身权重定义，不能把 20% 写成语义破坏率。**三项判断**为等权代价有直接支持、改权重有直接支持、“修复错误语义”仅有间接支持。难度加权同样相容，未见独立逐裁剪真值验证。
- **多目标图中，全图匹配为何不够？** Xinlong Wang 等 [P14 表1、3–5、8][a-dense] 用 MoCo v2 强化过的 COCO 基线（双方学习率 0.3），加密集匹配目标。VOC 检测 AP 与冻结 SVM 分类 mAP 分别从 54.7、82.6 到 56.7、82.9（权重 0.5），再到 55.5、77.8（0.9）。随机匹配也有 56.0 AP，故 56.7−54.7＝2.0 点中，按表5与随机相比仅多 0.7 点。COCO 预训练后的 VOC 语义分割 64.5→67.5，仍略低于有监督 IN 的 67.7（不同数据）。表1、3 报五次独立试验均值，未认作五次独立预训练。8 卡同机每轮 1分45秒→1分46秒。**三项判断**为问题有直接支持、加入该项有直接支持、全部改善来自正确对应的解释存在相反证据。

**从静态对应转到需要运动的判断。** Gupta 等 [P03 表1–3、图6][a-siam] 面对有首帧标签的传播，在 Kinetics-400 取间隔 4–48 帧的图像对。共享编码器分开看完整源帧和严重遮挡的目标，解码器借源信息还原目标。400 有效轮消融，同编码器解码器，DAVIS J&F 对称随机遮挡 90% 为 51.4，非对称 90% 为 58.4。可见块总数也变了。95% 为 58.1，未显示越遮越好。2000 轮主表 ViT-S/16 的 62.0 看似远高于 VideoMAE 的 39.3，静态 DINO 已有 61.8。图6遮挡、双手混淆、细轮辐等是个例，未给失败率。

真正改变问题的是 Zoran 等 [P04 表2–3、图4][a-rvm]。一帧就能做相似性传播，能否判断动作又是另一个问题。作者复刻单源帧条件，在同一小模型消融中改变预训练可见的历史，顺序聚合后预测未来。下游都用冻结特征配监督注意力读出。1、2、4 帧时 Something-Something v2 准确率为 41.02、47.23、52.34，Kinetics 为 39.28、39.02、39.72，ScanNet 深度绝对相对误差为 1.596、1.620、1.50。正文“逐步都改善”与后两列首步相反。表3b 在四帧下匹配层数、参数改用自注意力，SSv2 49.1 对循环的 52.34，算量仍有差。表2 小模型 VIP 分部位传播，新者 35.9，旧者 37.3，蒸馏 DINOv2-S 39.4。**三项判断**为问题有直接支持、可见帧数及聚合操作有直接支持、归因于真的学会运动顺序仅有间接支持。没有等帧反序与重复帧对照，额外画面也能提供外观。

[P04 附表4与读出协议][a-rvms]显示预训练混合源包括 SSv2 和 Kinetics-700，不能声称跨来源零样本。未核到逐视频去重。SSv2 读出用 16 帧，Kinetics 还平均 7 段。论文 §4.2 有一处写成 Kinetics-400，本段按评价清单及附录采用 700。预印本 2025-12 上线，CVPR 2026 正式发表。与 P03 无署名重叠，表2部分数值与旧表一致，没有重复计为独立训练。

#### 规模、效率和家族关系总核对

**最接近四格的实验仍有空格。** [P08 表1–2、§3、6][a-d2] 的前后配方表用 ViT-L 和 IN22k，数据表用 ViT-g/14 等步短训、无高分辨率适配。不能把两表拼成一个因子实验。下表只填后一个条件，每格依次为 IN1K 线性准确率、ADE20K mIoU、iNat18 准确率。

| ViT-g/14 | IN22k，约14M | 同源随机142M | 策划 LVD-142M |
|---|---|---|---|
| 原 iBOT | — | — | — |
| v2 配方 | 85.9 / 46.6 / 81.1 | 83.3 / 48.5 / 68.0 | 85.8 / 47.7 / 82.3 |

等量策划对 iNat18 增加 82.3−68.0＝14.3 个百分点，ADE20K 反低 0.8 点。策划包含 IN22k 训练的 ViT-H/16 检索、近重过滤与验证测试去重，原始池未完整公开，不能独归于某一步。表1看到原 iBOT 线性 82.3，作者复现已 83.2，其他环节累加到 84.5。连加 Sinkhorn 的那一步仍为 84.7，不能从整版差认领一个操作的收益。

- **只延长给定配方。** P04 表3c 固定小模型，随累计样本与学习日程从 250M 增至 2B，SSv2 46.38→57.20，ScanNet 误差 1.75→1.20。表头写 steps，按 §4.1 的批量 2048 和总步数解释为样本量级。并非增加了约十七亿条独立视频。
- **早期优势随规模缩小。** Fan 等 [P17 图3–4、表1–2][a-fan] 固定 MC-2B 图像分布比较图文与纯视觉预训练，冻结视觉端后都接同一 Llama-3 8B Instruct 流程。图4 固定 7B 编码器，累计 1B→8B 视例，视觉中心任务约 2B 后趋平，OCR 与图表问答继续改善，作者报告 8B 时缩小至赶上图文路线。MC-2B 仍由文本信息辅助策划，问答训练也有语言，不能说语言信息无用。等样本也没等 FLOPs。另一个更明确的优势消失见 P16 图2，过滤会被反超。
- **为效率单独改训练。** Zhang 等 [P19 表1、6、7][a-fast] 复训 DINOv2 配方，IN1K、ViT-B/16 同为 200 轮，先 150 轮低分辨率再 50 轮全分辨率并配噪声处理，作者计 L40S 天 16.64→10.32。线性 77.8→76.2，ImageNet-C 错误率 56.5→56.7。每卡批量128，低分辨率阶段峰值 9.47GB，恢复全尺寸仍要 33.5GB。表6 ADE 19.20 与 19.16 是另一组小设置。§4.2 的 500 轮与表2 基线 250 轮有歧义，未用其加速比。没有同一完整训练规模的等效性检验。

| 路线及关系 | 原参数与训练方式 | 可迁移权重 | 任务与边界 |
|---|---|---|---|
| P11 → P05，同团队部分重合 | 借多裁剪，另训移动平均自蒸馏，无继承参数证据 | 均有 | 近邻、检索、传播，见 P05 表2–5 |
| P05 → P06、P07，两组外部工作 | 新预训练，旧权重作比较或分词器消融 | 两者有 | 局部传播、检测和分类。强头缩差 |
| P05+P07 → P08 → P09，Meta 系列整合外部目标 | 大教师新训，小模型另训蒸馏，P09 后期续训本轮检查点 | 均有，部分需申请 | 分类、检索、稠密任务取舍不同 |
| P01 → P03 → P04，不同团队 | 借重建思想，P03 初始化细节未核，P04 明示从头、无蒸馏 | P01 有，后两篇本次未核到官方权重 | 传播、动作，预训练用视频不等于推理保留时间状态 |
| P11 → P12、P13 | 前者有共作者，后者外部按代码重训，均非续训已发权重 | P11 有，两个特定改版未核 | 不同先验有反转，视图加权跨 BYOL、MoCo v2 |
| MoCo v2 → P14，外部 | 重用配方重训，另训投影头 | 有 | 检测与分类不能无限互换 |
| P08 → P17、P19 | 前者同机构扩展，后者外部复训。均无沿用大模型参数的依据 | P17 有，P19 未核 | 问答、效率，各有单独代价 |

[a-mae]: https://openaccess.thecvf.com/content/CVPR2022/papers/He_Masked_Autoencoders_Are_Scalable_Vision_Learners_CVPR_2022_paper.pdf#page=7
[a-maecode]: https://github.com/facebookresearch/mae/blob/main/models_mae.py
[a-park]: https://openreview.net/pdf/ad19dc82b73d87a8e38ef475dc72f82e75ea328e.pdf
[a-siam]: https://proceedings.neurips.cc/paper_files/paper/2023/file/7ffb9f1b57628932518505b532301603-Paper-Conference.pdf#page=7
[a-rvm]: https://openaccess.thecvf.com/content/CVPR2026/papers/Zoran_Recurrent_Video_Masked_Autoencoders_CVPR_2026_paper.pdf#page=7
[a-rvms]: https://arxiv.org/html/2512.13684v1#S7
[a-dino]: https://openaccess.thecvf.com/content/ICCV2021/papers/Caron_Emerging_Properties_in_Self-Supervised_Vision_Transformers_ICCV_2021_paper.pdf
[a-patch]: https://openaccess.thecvf.com/content/CVPR2022/papers/Yun_Patch-Level_Representation_Learning_for_Self-Supervised_Vision_Transformers_CVPR_2022_paper.pdf#page=6
[a-patchsup]: https://openaccess.thecvf.com/content/CVPR2022/supplemental/Yun_Patch-Level_Representation_Learning_CVPR_2022_supplemental.pdf
[a-patchcode]: https://github.com/alinlab/SelfPatch
[a-ibot]: https://openreview.net/pdf?id=ydopy-e6Dg#page=9
[a-d2]: https://arxiv.org/pdf/2304.07193#page=8
[a-d3]: https://arxiv.org/html/2508.10104v1#S4
[a-d3sup]: https://openreview.net/attachment?id=2NlGyqNjns&name=supplementary_material#page=2
[a-teach]: https://openaccess.thecvf.com/content/CVPR2023/papers/Walmer_Teaching_Matters_Investigating_the_Role_of_Supervision_in_Vision_Transformers_CVPR_2023_paper.pdf#page=8
[a-swav]: https://proceedings.neurips.cc/paper/2020/file/70feb62b69f16e0238f741fab228fec2-Paper.pdf#page=8
[a-swavs]: https://proceedings.neurips.cc/paper_files/paper/2020/file/70feb62b69f16e0238f741fab228fec2-Supplemental.pdf#page=9
[a-swavcode]: https://github.com/facebookresearch/swav/blob/main/main_swav.py
[a-prior]: https://openreview.net/pdf?id=04K3PMtMckp#page=24
[a-uota]: https://proceedings.neurips.cc/paper/2021/file/e8855b3528cb03d1def9803220bd3cb9-Paper.pdf#page=7
[a-dense]: https://openaccess.thecvf.com/content/CVPR2021/papers/Wang_Dense_Contrastive_Learning_for_Self-Supervised_Visual_Pre-Training_CVPR_2021_paper.pdf#page=6
[a-dc]: https://proceedings.neurips.cc/paper_files/paper/2023/file/56332d41d55ad7ad8024aac625881be7-Paper-Datasets_and_Benchmarks.pdf#page=7
[a-goyal]: https://openaccess.thecvf.com/content/CVPR2024/papers/Goyal_Scaling_Laws_for_Data_Filtering--_Data_Curation_cannot_be_Compute_CVPR_2024_paper.pdf#page=2
[a-fan]: https://openaccess.thecvf.com/content/ICCV2025/papers/Fan_Scaling_Language-Free_Visual_Representation_Learning_ICCV_2025_paper.pdf#page=4
[a-marks]: https://link.springer.com/article/10.1007/s11263-025-02402-w
[a-fast]: https://proceedings.neurips.cc/paper_files/paper/2025/file/30ef7106aa507365d26fa42c5b7143c3-Paper-Conference.pdf

<a id="b"></a>

### B　拆开“看见异常”“影响任务”和“必须重训”

出版年或预印本版本年　2021 年 [P20](#p20)、[P34](#p34)　·　2023 年 [P26](#p26)、[P27](#p27)、[P28](#p28)、[P32](#p32)　·　2024 年 [P21](#p21)、[P24](#p24)、[P29](#p29)、[P30](#p30)、[P35](#p35)　·　2025 年 [P22](#p22)　·　2026 年 [P23](#p23)、[P25](#p25)、[P31](#p31)、[P33](#p33)、[P36](#p36)

#### B.1　同一项定位任务，为什么一套权重值得动，另一套不值得

要把无标注图像变成候选目标框，先在特征图里找与别处最不像的区域，再沿相似区域扩展，是曾经奏效的做法。可是，如果最特殊的位置恰好落在大块重复背景，连第一颗种子都会选错。决定是否继续用这条流程的人，最该先看 [P21 表3和附录图13–14](https://proceedings.iclr.cc/paper_files/paper/2024/file/0b408293619f725fd30162af057e531a-Paper-Conference.pdf#page=8) 的 DINOv2 与 OpenCLIP 两组。只看前者很容易得出错误的通用结论。

**成立的旧经验。** Caron 等的 [P05 图1、表5](https://openaccess.thecvf.com/content/ICCV2021/papers/Caron_Emerging_Properties_in_Self-Supervised_Vision_Transformers_ICCV_2021_paper.pdf) 展示未用掩码监督也能显现轮廓，且冻结特征可做视频掩码传播。Siméoni 等直接用这类权重，在 [P20 §3、表1](https://www.bmva-archive.org.uk/bmvc/2021/assets/papers/1339.pdf) 把注意力的 key 向量构图，取正相关邻居少的点，扩展后取连通区域的框。在 VOC07、VOC12 trainval 及 COCO 子集（19,817 张）每图找一个对象，CorLoc 是预测框与至少一个真框 IoU 超过 0.5 的图像占比。作者[长版表6](https://imagine.enpc.fr/~renaud.marlet/publi/BMVC-2021-Simeoni-et-al.pdf)仅从注意力图取框的 HAIoU 规则为 46.1/47.6/40.8，用图结构为 61.9/64.0/50.7。这个成功本身给后来者提供了故障检测办法。它不要求模型认出类别或找全所有对象。

**可核的发现顺序。** [P21 §2.1 图2–5、表1](https://proceedings.iclr.cc/paper_files/paper/2024/file/0b408293619f725fd30162af057e531a-Paper-Conference.pdf#page=3)（2023 预印，ICLR 2024）是本链能核到的显式定量诊断。Darcet 等与 P08 有作者重叠。先看 40 层 DINOv2-g/14，约第 15 层开始分出高范数群，训练到约三分之一才出现。手选范数阈值 150 对应该模型双峰，异常约占序列 2%，这不是出错图像的比例。异常块在输入时与四邻相似，输出后做位置线性分类，正常/异常为 41.7/22.8，像素重建 L2 为 18.38/25.23。反过来在 Aircraft 上用单块判整图，正常 17.1、异常 79.1、CLS 87.3。**最刺眼的点很会说整张图是什么，却较难告诉你自己在哪。** 这是一组条件相关的探针，位置和纹理不同仍是混杂因素，不能由此断言局部信息被彻底删除。

**把猜测变成干预。** 作者解释为模型把冗余块借作全局计算空间。于是给输入序列留若干无空间对应的可学习向量，训练后剥离，检查异常是否转走。[P21 §3.1–3.3、图7–8、表2–3](https://proceedings.iclr.cc/paper_files/paper/2024/file/0b408293619f725fd30162af057e531a-Paper-Conference.pdf#page=6) 实验另训 ImageNet-22k 的 ViT-L（DINOv2 配方）及 ViT-B（DeiT-III），OpenCLIP-B/16 另用 Shutterstock 来源图文。不能把前面的 g 诊断当作同一 g 权重的修复。常用四个寄存器的额外 FLOPs 低于 2%（附图12），另训本身有完整成本。[官方实现](https://github.com/facebookresearch/dinov2/blob/main/dinov2/models/vision_transformer.py#L225-L250) 在加入位置编码后插入寄存器，输出分别返回寄存器与空间块。

|同一论文内读哪两行|VOC07 / VOC12 / COCO20k CorLoc ↑|正常或反向对照|允许的推论|
|---|---|---|---|
|[P21 表3](https://proceedings.iclr.cc/paper_files/paper/2024/file/0b408293619f725fd30162af057e531a-Paper-Conference.pdf#page=8) DINOv2-L 无→有|35.3/40.2/26.9 → 55.4/60.0/42.0|表2 ImageNet 84.3→84.8，ADE mIoU 46.6→47.9|VOC07 提高 55.4−35.3＝20.1 个百分点。与 P20 比仍有模型、数据与取特征差异|
|同表 OpenCLIP-B 无→有|38.8/44.3/31.0 → 37.1/42.0/27.9|零样本分类 59.9→60.1，另一个监督模型 DeiT-III 在 VOC07 11.7→27.1|表注笼统称都改善，逐行和 §3.3 正文明确有反例。没有给 CorLoc 的种子区间|
|[P22 表5](https://proceedings.neurips.cc/paper_files/paper/2025/file/51bae6441380c4c4cab87f430be89ac2-Paper-Conference.pdf#page=8) 公开 DINOv2-L/14 原样→推理干预|32.2/36.8/25.4 → 53.8/57.9/41.9|另训版 56.2/60.2/42.3，OpenCLIP-B/16 原样→干预为 30.8/35.9/23.4 → 30.9/35.9/23.6|同权重 VOC07 增 21.6 点。未证明干预与另训等效，三列差为 2.4、2.3、0.4 点|

**最便宜的反驳先查读出。** P21 对 DINOv2 用 key，对另两家用 value，并手调 Gram 矩阵偏置。附图14中未改的 OpenCLIP 的 key/query 有斑点，value 已能给出较干净的种子分数。所谓落在 value 投影零空间是作者假说。外部 Berkeley 团队 Jiang 等 [P22 §5.3、附录 A.14 图30–31](https://proceedings.neurips.cc/paper_files/paper/2025/file/51bae6441380c4c4cab87f430be89ac2-Paper-Conference.pdf#page=31) 也观察到这一区别。他们在末四层的 Q/K/V 和偏置中找最佳，故表5比较的是搜索后的可达结果，未见另设独立选层集。没有“每个异常位置必致一例漏框”的配对计数。换层能减轻一些症状，仍不足以抹去该文 DINOv2 的差距。

**对必要性的正面检验。** P22 的图2–4和算法1先追踪异常是在 MLP 后还是在注意力集中后出现，然后找在异常位置激活的少数神经元，把强激活搬去随机地块，峰值和注意力跟着移动。再把激活搬到新加的零初始化向量、在图像位置清掉对应激活。无梯度更新，仍要定位神经元、设阈值并改前向。OpenCLIP 设置见 §3（前 5 层范围、阈值 75、top 10），不能拿 P21 的 150 通用化。[代码](https://github.com/nickjiang2378/test-time-registers/blob/main/shared/hook_fn.py#L13-L25)中的默认分支与[取带符号极值函数](https://github.com/nickjiang2378/test-time-registers/blob/main/shared/utils.py#L120-L123)值得连读，后者在传入张量上整体取最大与最小再比绝对值，不能凭文字概述假定任意批量都按通道独立运行。

[P22 附表13](https://proceedings.neurips.cc/paper_files/paper/2025/file/51bae6441380c4c4cab87f430be89ac2-Paper-Conference.pdf#page=31) 另训三个线性探针种子，95% 区间下 DINOv2-L 原始→推理干预，ADE mIoU 48.27±0.15→49.13±0.11，ImageNet 86.36±0.11→86.38±0.10。这里的区间不能挪给上表。表4在 4,276 张图上把末层平均注意二值化，原始/训练/推理版 mIoU 38.3/33.9/38.9，但训练版像素准确率反而从 87.6 升到 91.4。选择“干净的图”代替选择任务指标甚至可能改变方向。

**另一个团队提出的命题更强。** Shi 等 [P23 §4.1、表1](https://openaccess.thecvf.com/content/CVPR2026/papers/Shi_Vision_Transformers_Need_More_Than_Registers_CVPR_2026_paper.pdf#page=2) 问全局向量和哪个 patch 最相似，在 ImageNet 验证集单对象标注图像中，最大余弦分数是否落入框内（PiB）。[公开脚本](https://github.com/ChengShiest/LAST-ViT/blob/main/visualization/evaluate_patch_hit.py#L18-L68) 把框坐标转成覆盖的网格集合，取 argmax 判命中，边界块也可能算入。它和预测整个框的 CorLoc 不可互换。OpenCLIP-ViT 高范数标记由有变无，PiB 39.8→37.6。DINO-ViT 没有该标记也只有 45.3。表3 DINO-v1 起点另列 44.5，不能混用。

[P23 图3–4、表2](https://openaccess.thecvf.com/content/CVPR2026/papers/Shi_Vision_Transformers_Need_More_Than_Registers_CVPR_2026_paper.pdf#page=4) 报告分类不断进步但 PiB 约 0.42→0.44。只把部分层换局部窗口再到全部换掉，ViT-S 的 PiB 50.1→52.1→59.8，分类 top-1 72.3→71.7→63.9。这能反驳“分类更好自然包含可靠定位”，还不能排除感受野、优化难度一起变。作者认为粗监督和全局传播令背景承载前景语义，于是在训练时按通道低通前后响应的稳定性选 patch 聚合。表9的标注监督模型用全部 49 个与选 7 个时，分类 64.9/64.8，VOC07 定位 15.8/32.1。这里改变了训练和读出。[README 示例](https://github.com/ChengShiest/LAST-ViT)写死 top-k 为 1，不能当成表9所有行的配置。未见按 P22 的同一组 L/14 公开权重、末四层搜索、相同 LOST 直接比较。**P21 的“消掉高范数”和 P22 的“不必训练这种向量”可以同时成立。P23 反驳的是高范数能充分描述所有定位失败。** P09 [补图20](https://openreview.net/attachment?id=2NlGyqNjns&name=supplementary_material#page=2) 在另一规模也给出压掉异常却没有改善 ADE 的例子。

**进一步反例改变了该怎样做消融。** Parodi 等 [P25 §3、表1–4](https://arxiv.org/html/2604.14433v1)（CVPR 2026 HOW 工作坊，另核[正式补表2、5](https://openaccess.thecvf.com/content/CVPR2026W/HOW/supplemental/Parodi_Zero-Ablation_Overstates_Register_CVPRW_2026_supplemental.pdf)）保持每张图像，逐层改掉四个寄存器的内容。DINOv3-S 的 ImageNet 子集线性 top-1 原值 62.0，置零 25.4，换层均值 62.1，匹配均值方差的噪声 62.0，跨图打乱 62.0。VOC12 探针原值/置零 78.5±0.00/47.6±0.08 mIoU（三种子 SD），跨图打乱 78.6。置零随机四个空间块则分类只掉约半点（五种子）。分类 40k/10k 分层，VOC 1,464/1,449，不能和标准 ImageNet 结果拼接。这反驳把置零损失全算给“该图特有内容”。匹配替换对输出 patch 的余弦仍接近 1，未排除模型重建所需内容，也没有证明位置可删。它测试已训练寄存器的内容，P22 测干预无寄存器模型，二者的因果问题不同。

**三项判断**　问题有直接支持（P21 表3、P22 表5，限对应读出）。操作有直接支持（P22 同权重，重训必要性存在相反证据）。机制分两层，移动峰值有直接支持（图4），背景为何被选、是否必须保存图像特异内容仅有间接支持且后者有反证（P25 表1）。没有公开实验日记，以上是论文论证顺序，最初灵感未知。

#### B.2　看起来都像花纹，哪一种会跟着坐标走

如果把同一图案移到另一位置，相似度随它落在哪个格子而改变，以邻近特征判断同一物体的分割者就可能把背景连成对象。要说服人，先看位置是否真的预测这种误差，再看空间任务是否同向变化。

Yang 等 [P24 图2–3、表1](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/11504.pdf#page=4) 先给特征相似度和聚类失真，再给三个对照。输入只有位置嵌入仍有网格，另训无位置嵌入的模型看不到同样图案，画面随时间改变但干扰位置相对稳定。DINOv2 原特征、分出的位置项和语义项对坐标的最大信息系数为 0.44、0.54、0.22。这个统计量能测位置依赖，定位本来就需要部分位置信息，不能规定越小越好。和 P21 相比，空间重复、可在较小模型上出现，不能用“大模型极少数块的范数超阈”代替定义。

作者用同一图的多视图，令图像内容随几何变换对应、网格项固定在输出坐标，另容纳残差。然后冻结原网络，拿 10,000 张 VOC07/12 的去噪结果教一个 Transformer 块，源图排除验证样本，不等于从没接触 VOC。按[补充 A、表 S1–S3](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/11504-supp.pdf#page=3)，单张分解约 100–160 秒，后续可复用模块约为原模型大小 8%，八卡约两小时是模块训练，不能当端到端总成本。附表 S2 的便宜替代“加固定正弦位置”平均 VOC 检测 mAP 79.2→79.0，完整处理 79.9。

最关键是看 [P24 表2 e1/e2、f1/f2 及表4脚注](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/11504.pdf#page=11)。同用公开 ViT-B 的 ADE 线性 mIoU，无寄存器 47.29→48.66，有寄存器 48.22→49.34。用后者做 LOST 时 VOC07 为 38.0→56.1。**两种处理确实放到一起试过。** 表4 a/b 是另文 ViT-L 的转引，c–f 才是该团队试验，补充说明这里用特征范数识别显著性。不可把 P22 与 P24 各自最好的分数当互斥方案的胜负。反证也在表2，DeiT-III 的 ADE 32.73→36.57，NYUv2 深度 δ1 却 72.16→71.36，绝对相对误差 0.1788→0.1802。

**三项判断**　问题有直接支持（匹配底座的分割、检测与发现），操作有直接支持（表5 逐图 kNN 只拟合内容 67.81，再分离网格 70.82，加残差 70.94，和表2线性任务分读）。位置参与有直接支持，全部损失都由位置引起仅有间接支持。多视图教师会同时带来平滑和额外信息，未见同预算、同教师、只随机打乱位置对应的独立检验。和 P21 互补不等于两个原因彼此独立。尤其别漏掉更便宜的读出对照，[P10 补表4](https://openaccess.thecvf.com/content/CVPR2023/supplemental/Walmer_Teaching_Matters_Investigating_CVPR_2023_supplemental.pdf#page=4) DAVIS 视频传播，冻结 MAE-B/16，同为第12层，普通→短边448、切224块再拼的 J&F 均值 0.29→0.54，DINO-B/16 也从 0.32→0.60。更多裁块耗费多次前向，改变了像素和上下文，未与位置分解正面对比。

#### B.3　一个判错题变成两道判对题，原来的领先还剩多少

向一位检索系统使用者承诺模型分得清“谁对谁做了什么”，至少意味着改错关系应降低匹配分，保留意思的改写仍然要排在错句前。只测第一件事，奖励的可能是“句子动过就降分”。对训练人员，这会决定是否花钱再造大量负样本。

**从旧任务反查。** [P34 原论文](https://proceedings.mlr.press/v139/radford21a.html) 的训练信号是互相配对的图文。Yuksekgonul 等 [P26 图1–2、附表3](https://openreview.net/pdf?id=KRLUvxh8uaX) 不动权重打乱 COCO 文本，CLIP-B/32 的 Text Recall@1 从 0.503 降到 0.341±0.001，Recall@5 从 0.748 到 0.608±0.005（三次打乱的 SD）。顺序有用，仍有相当多检索可利用词集合。于是作者让正确关系和属性绑定直接面对错误版本，再用 COCO 普通微调和添加难例的微调做对照。后者还引入相似图，不能把全部差距算给语序。Doveh 等 [P28 §3.7、表1和4](https://proceedings.neurips.cc/paper_files/paper/2023/file/efe406d6d2674d176cdcd958ce605d17-Paper-Conference.pdf#page=7) 在 CC3M 上改文本质量、密度及监督，CLIP→DAC-LLM 的 VL-Checklist Relation 63.05→86.41，ARO COCO 47.9→94.47。新问法是这些指标有没有奖励错误策略。

**第一种反查，遮住图。** Hsieh 等 [P27 §5.2 表5、附表8](https://proceedings.neurips.cc/paper_files/paper/2023/file/63461de0b4cb760fc498e85b18a7fe81-Paper-Datasets_and_Benchmarks.pdf#page=8) 用纯文本常识和语法打分，再对难例生成与筛选做调整。普通 COCO 微调→用 REPLACE 难负例微调，旧 REPLACE 77.06→94.51，换题后的同类 84.76→88.27，分别增 17.45 与 3.51 个百分点。RN50 从头训对应 69.93→89.04 和 69.54→74.32。不是同一批题的配对反事实。能证明得分依赖题目构造，无法把收缩比例全归到语法偏差。P27 复用了 P26 的已发布权重，也另训变体。

**第二种反查，固定图片与原来的错句，补进同样改动但意思没变的真句。** Kamath 等与 P27 共享 Hsieh、Krishna，外部检验了 P28。[P29 §2、图2、表1–2](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/02149.pdf#page=8) 取 Visual Genome 来源的 VL-Checklist 属性/关系 27,443 例，另有交换次序 28,748 例。论文摘要的 112,382 指正负改写条数，不能当独立图片数。原题只要求原句高于错句，加题后要求两个真句都高于错句，随机从 1/2 变成 1/3。更有鉴别力的是错句夹在两个真句之间的比例，以及**同一测试里方法间优势**。

|表1 REPLACE 两类平均，%|原题准确率 ↑|加题准确率 ↑|错句夹在中间 ↓|SWAP 加题 ↑|
|---|---:|---:|---:|---:|
|CLIP-B/32|61.6|46.8|23.2|49.6|
|NegCLIP|68.6|52.1|21.5|56.7|
|DAC-LLM|87.6|48.9|40.1|61.1|
|作者仅难负例|73.9|55.7|21.0|60.5|
|作者同时给难正负例|69.0|58.0|16.9|61.1|

以显示值计算，DAC-LLM 相对原 CLIP 的优势从 87.6−61.6＝26.0 点变为 48.9−46.8＝2.1 点。在 SWAP 仍有 11.5 点。表2里 DAC-LLM 给原句、错句、改写真句平均 0.160、0.134、0.131。均值与逐条翻转是不同统计量。每类抽 100 题、每题两位专家，人工估计原/加题 REPLACE 均 97%，SWAP 均 100%。[补充结果和表4、7](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/02149-supp.pdf#page=13) 承认有原始标注噪声，不能把所有错都归给模型。只看补表4中的关系与属性还会发现增益不均。

作者给 591,753 条 COCO 训练描述各构造一正一负，共 1,775,259 个例子。上表最后两行是较近对照，原题降 4.9 点、加题升 2.3 点。最难排除的是多看过正确句子和改变损失权重，表3调整比例只能部分区分。**该不该更新还要看旧用途。** 补表7依次看原始/普通 COCO/仅难负例/正负例，ImageNet 零样本 top-1 为 63.33/53.18/50.40/49.85，COCO Text R@1 为 50.14/66.76/63.98/65.02。普通微调已经有明显代价，不能把全部遗忘归给难正例，普通微调在常规检索里也很强。

**最强的外部限定。** Miranda 等 [P30 表1–3、5](https://proceedings.neurips.cc/paper_files/paper/2024/file/b8b93c48f5bfa385d071342089d70422-Paper-Datasets_and_Benchmarks_Track.pdf#page=6) 让一对图和一对文字双向匹配。相同规模下，普通 COCO 微调/NegCLIP 在 SugarCrepe 为 84.66/85.64，双向都对的 Group 为 60.96/58.75，名次互换。新系统用额外合成图到 69.25，不能声称等信息。作者直接测合成检测捷径，图像来源识别 100% 也只拿到 19.64 或 26.42 的 Group。这里有 11,732 个单向检索例，非同等数量独立组。它是对同一训练习惯的独立检验，没复跑 P29 的同义句试验。

再读 Beňová 等 [P31 表3及其脚注](https://arxiv.org/pdf/2610.40124)（2026-10-29 预印）。固定查询，把手制负例换成**其他模型**召回而经判错的候选。每方向抽 100 个查询，按存在相应负例的 75–100 个求平均，报告 bootstrap 95% 半宽及 Holm 校正。SVO 图找文，人标，SigLIP2 正确项压过负例的比例 94.6±3.0→87.8±4.9（校正后 p<0.05）。换成 COCO/SugarCrepe 的 o3 标签，方向反过来，94.6±3.5→99.2±0.8（p<0.01）。**不能说人工题一律容易。** 两库内容和裁判都变了，后者无相同规模人工复核。自己选自己的错例还会额外压低分数，故看 Other 列。这项新工作还没有在本次检索中找到独立重做，不能把局部排序当千选一召回率。

**三项判断**　问题有直接支持（P29 同题翻转，P30 读出方向改变选择）。操作有直接支持，限 P29 加题，旧能力存在相反证据。把机制概括为全模型都不懂组合则存在相反证据（P26 打乱有损失、P29 SWAP 仍获益、P31 关系换向）。对检索研究者最重要的改变是同时保留真阳性、自然竞争者与简单微调这三种对照。

#### B.4　把“框已给出”展开成由谁、对什么、画几次

**原有选择及其风险。** 标注团队预算只够每人画一次框。用真值掩码自动生成紧框，能隔离掉画框差异，却不能估计两位标注者对同一物体能否得到相同质量的掩码。这里首先有价值的是测量输入如何产生。

Kirillov 等 [P32 §3、图3、图7](https://openaccess.thecvf.com/content/ICCV2023/papers/Kirillov_Segment_Anything_ICCV_2023_paper.pdf) 已经承认提示可有多解。单中心点的 23 个数据集，默认选置信最高候选时在 16 个集超过 RITM。用真值替选三个候选中的最好者，在全部集超过。候选里存在合适答案，不保证能自己选到。Moskalenko 等 [P33 §3.1–3.5、图1、3、表1–3](https://ojs.aaai.org/index.php/AAAI/article/download/37757/41719) 改到框提示，这一组与点实验没有同协议分差。十套数据抽 500 张图，先给众包者看指定区域，每图收 50 框，桌面和手机各半，共 2,500 人、25,000 框。目标已指明，真实部署另有发现目标的成本。

同一系列 SAM ViT-B，ADE20K 紧框 IoU 79.93，实画 62.17±15.73，COCO 对应 86.95、80.83±15.98。图3可以在同一实例上看紧框与实画框的差距。表3与表1同名集是否逐例同分母未核实，因此不把两表相减当作提示效应。± 是逐图跨 50 位用户的 SD 再平均。表3还用目标掩码优化框，ADE20K 可低至 42.31 或高至 84.26，这两个极值都不能冒充真实用户均值。表1换 SAM 2.1 Hiera-B+ 实画 ADE 为 68.40±15.39，SAM-HQ B 为 68.37±14.63。换大版本未消除用户间差异，架构和训练数据也有变。[代码](https://github.com/emb-ai/BREPS/blob/main/evaluate_model_user.py#L338)的三条评测路径都设单掩码（338、444、564 行），不能把最优候选上界拿来当这张表的分母。

**三项判断**　问题有直接支持（同对象跨人差异），操作有直接支持（换提示来源改写期望 IoU），该用何种新表征未测。图5中框质量损失与分割质量关系较弱，SAM-B 总体秩相关标为 0.28，不能把错误全归结为框偏几像素。实际耗时、返工次数及不同熟练度造成的因果贡献未分离。相关操作成本的另一种直接测量见 P81。

#### B.5　当数值精度变成约束，哪种异常才真的有害

**换芯片或压低位宽之前，部署者需要知道哪些数值会让分类失效。** Seunghyeon Kim 等 [P36，ECCV 2026 正式章](https://link.springer.com/chapter/10.1007/978-3-032-37520-9_2)引用 P21、P22，复用已发布的编码器，研究另一种后果。下列位置按[作者公开稿 §3 图3、附录 J 表15](https://arxiv.org/pdf/2510.04547#page=25)，不能与原始版本的表号混用。每次只把一层的权重和激活变为 8 位，看 ImageNet-1k 分类正确率。多数模型的损失集中在一两个中段 MLP 投影层，DINOv2 还分散到其他层。与损失相遇的是 FC2 **输入**的极端分量（无穷范数），和末层图块向量的二范数属不同观测。

表15 做了比看曲线更有力的事。让极值 token 单独量化，其他 token 不再共用被它拉大的范围。SigLIP2-B/16 全精度、原共享范围、分开范围分别为 78.47、26.04、74.54%，DINOv2-B/14 为 83.26、19.20、76.58%。**对象仍在，损失大幅收回**，支持量化范围这条因果通路。不能推出极值在全精度时也有害。没有核到这条替代路径同硬件延迟。

[P36 §4、表2、6a、8](https://arxiv.org/pdf/2510.04547#page=7) 改用 ImageNet 训练集五万图找极端 token，取前 100，缓存全精度键值的均值，向若干层插入前缀，再去掉残留极端 token。无需反传，用参考任务正确率从 1–15 选重复数，朴素模拟量化搜索约需一张 RTX 4090 一小时。表中称零样本，选择过程用到了目标训练标签。朴素八位设置下，按无操作、仅前缀、仅删除、合用四列重排，SigLIP 为 69.71 / 74.37 / 42.41 / 74.38，SigLIP2 为 26.04 / 23.82 / 69.06 / 72.35。两个单项的方向互换。附表13 里 CLIP 随机前缀也能从 34.01 到 54.18，完整为 59.71。附表17 改为保留部分半精度又略高，缺可比耗时。

**最强限制来自同文更强的对手。** 在 PTQ4ViT 上叠加该干预，八位 SigLIP2 为 76.92→76.88、DINOv2 为 82.97→82.92，六位 SigLIP2 则为 41.54→69.02。未给这些差的配对区间。A6000、TensorRT、批量 64，CLIP-B/16 全精度、INT8、INT8 加干预的批延迟为 132.13、60.64、61.27 ms。大幅提速来自量化，干预另花 0.63 ms/批。问题**有直接支持**（逐层干预），操作**证据冲突**（位宽和基线改变收益），范围机制**有直接支持**（表15），跨图前缀必须承载某种语义**仅有间接支持**。这是精度约束产生的新需求，不能用来裁决 P21 的框定位问题。

#### B 的发现方式与反例索引

|首次可核的观察（本链）|受影响的判断|不受损或方向相反的场景|已区分的解释 / 尚能成立的解释|谁要改用法|
|---|---|---|---|---|
|P05 图1 → P20 表1，意外出现目标边界|无标注单框可以做|不能保证多实例召回|冻结权重足以提供信号 / 图结构本身有贡献|生成候选框的人先试读出|
|P21 图3–5、表3，①有任务损失|特定 key 读出的发现|同表 OpenCLIP value 未获益|P22 图4 排除随意选神经元同效 / 选择位置的原因仍可能多种|定位人员按投影和层验证|
|P23 图3，②先见代理异常|框内最高分比例跟不上分类|表2局部化更强却损分类|无高范数也可出现 / 框大小、背景关联可影响 PiB|解释模型时保留真正框指标|
|P24 图3、表2，①位置干扰|冻结分割|DeiT-III 深度变差|同位置纹理跨帧稳定 / 额外教师也会平滑|像素任务不能只查大范数|
|P25 表1、附表5，③消融定义修正|置零造成虚高的内容依赖估计|跨图重排近原值|确实干预了 token / 后层可重建|机制研究要有保持尺度的替换|
|P26 图2 → P27 表5 → P29 表1 → P30 表3，③评价修正|谁是更好的组合模型|SWAP 和部分新题仍有收益|纯文本可走捷径 / 错句、真句、候选库效应不同|训练人员保留普通微调和双向检索|
|P32 图7 → P33 图3、表1，③输入来源修正|单次交互质量|理想框也并非最优框|已指定对象仍有方差 / 自由寻找对象未测|标注负责人按真实输入验收|
|P36 图3、表8、附表15，①位宽约束|共享范围时分类失效|强八位对手几乎不变|单独量化仍保留对象 / 尚缺同卡成本|部署者先核数值范围和位宽|

“最早”限本次追到的原始证据。P21、P22 含重复的任务、评测实现传统和底座家族。P23 的 PiB、P24 的位置相关性和 P25 的寄存器替换均不能视作 P21 表3 的同协议重复。P29 与 P30 也只有部分测试对象和基线有交集。

<a id="c"></a>

### C　复用已有权重，先查究竟要保住哪一种能力

出版年或预印本版本年　2022 年 [P37](#p37)　·　2023 年 [P44](#p44)　·　2024 年 [P38](#p38)、[P42](#p42)　·　2025 年 [P39](#p39)、[P40](#p40)、[P43](#p43)、[P46](#p46)　·　2026 年 [P41](#p41)、[P45](#p45)

#### 从换子类掉分，到发现「位移小」也可能掉分更多

用现有标签把模型调到本地最准确，原本很合理。但假如下一批图像属于相同大类中的其他子类，按本地验证集挑出的版本可能比只拟合分类器的版本错得更多。负责选模的人需要两个测试集，还需要知道「普通微调」究竟从哪一个分类头出发。

**先看原始损失。** [P37 Kumar 等，ICLR 2022，§4 表 1、2 及附录 B.2](https://openreview.net/pdf?id=UYneFzXSJWh) 在 Living-17 用 ImageNet 无标签预训练的 MoCo-v2 ResNet-50。大类相同，子类更换，上游接触过同源图像，不能声称测试类别从未暴露。读同一列上下两张表，括号为文中三次训练的 90% 区间半宽，单位为百分点。

| 读出与更新 | 原子类准确率 % | 新子类准确率 % | 能回答的问题 |
| --- | ---: | ---: | --- |
| 随机头，全量微调 FT | 97.1 (0.2) | 77.8 (0.7) | 以原分布选模的起点 |
| 冻结骨干，线性探针 LP | 96.5 (0.2) | 82.2 (0.2) | 牺牲 97.1−96.5＝0.6 点，新子类多 82.2−77.8＝4.4 点 |
| 先 LP 后解冻 LP-FT | 97.8 (0.2) | 82.6 (0.3) | 对 FT 兼顾两端，对 LP 的新子类均值只多 0.4 点，未提供配对差区间 |

这条动机有两个容易低估的负对照。其一，换成较弱的 MoCo-v1 检查点，同一任务的 FT/LP 新子类准确率变成 71/66。其二，即使允许用偏移数据选学习率和早停，原 Living-17 的 FT/LP 仍为 78.63/82.39，而 FMoW 的 32.0/36.6 变成 40.23/37.12。后者是用目标域调参的诊断上限，部署时未必有这批标签。[P37 §4 末及附录表 4](https://openreview.net/pdf?id=UYneFzXSJWh#page=38) 还给出不换权重、只换偏移强度的线索，CIFAR-10.1 上 FT/LP 是 92.3/82.7。把作者表 2 图注里的概括与 Entity-30 列复对，LP 63.2 高于 LP-FT 62.3，应按单元格保留这个反例。

**作者怎样把现象变成解释。** [P37 §3 定理 3.2、§4](https://openreview.net/pdf?id=UYneFzXSJWh) 在过参数化两层线性网络、特定输入子空间和初始特征质量条件下分析头与骨干同时更新。作者预测，训练域方向被改写更多，头在别处不再匹配。Living-17 更新前后特征的平均欧氏距离，FT 原域/偏移域为 0.0188/0.0167，先训头再解冻为 0.0011/0.0009。先训头的做法已有先例，论文的新证据是它在这组偏移中的取舍。换头同时改了梯度路径，不能只凭距离变小确定因果中介。公开材料未给真实发现日期。

**最有鉴别力的反查是重读两篇论文对 FT 的定义。** [P38 Nam、Heo、Lee，ICLR 2024，附录 B.1 表 4b](https://proceedings.iclr.cc/paper_files/paper/2024/file/5a6e712ca15732a17039f428a4816809-Paper-Conference.pdf#page=17) 直接检验 P37 的预测。团队无作者重叠，复用同一公开模型家族及 ImageNet、V2、R、A、Sketch，代码和权重文件逐字节一致性未核。CLIP ViT-B/16，在共同的 50,000 步、峰值学习率 10⁻⁵ 下，Adam、余弦衰减、10% 预热，每千步按参考集验证表现选模。以下是同表准确率，末列是四个分布的等权平均，绝非汇总每张图。表 1 主实验报告五次测量，表 4 没给均值列的区间。

| B/16 初始头或使用方式 | ImageNet | V2 | R | A | Sketch | 偏移均值 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 全零头后微调 | 83.1 | 73.1 | 64.2 | 37.8 | 47.4 | 55.6 |
| LP 头后微调 | 82.1 | 70.8 | 62.2 | 35.4 | 44.6 | 53.3 |
| 类名文本头后微调 | 82.8 | 72.6 | 68.5 | 39.2 | 48.0 | 57.1 |
| 只训 LP | 78.6 | 67.6 | 63.2 | 44.3 | 42.3 | 54.4 |
| 原零样本模型 | 68.2 | 62.1 | 76.3 | 52.1 | 46.7 | 59.3 |

同一基础模型有文本接口，就已经有一个非随机起点。文本头相对 LP 头的偏移均值多 57.1−53.3＝3.8 点，单在 A 上仍比零样本低 52.1−39.2＝12.9 点。L/14 上两种头的均值为 68.6/64.5，方向相同。[P38 图 11、12](https://proceedings.iclr.cc/paper_files/paper/2024/file/5a6e712ca15732a17039f428a4816809-Paper-Conference.pdf) 中 LP-FT 的确压低位移，但原域变化更大的规律不稳定。这直接削弱了用位移大小选模型的理由。

两篇并非精确重复。[P37 附录 B.2](https://openreview.net/pdf?id=UYneFzXSJWh#page=37) 的 ImageNet 每配置仅跑一次，普通 FT 10 轮，学习率 10⁻⁴、3×10⁻⁴、10⁻³，LP-FT 两段各 5 轮，后段用 10⁻⁵、3×10⁻⁵、10⁻⁴。前者做增强，后者不做，作者另试去掉 FT 增强，结果两端更差。训练轮数对齐仍有两段选参和反传预算差。P38 固定日程更能比较起点，但未给每一类头各自等额重调后的最优值。这解释了为何 P38 能推翻「位移越小越稳」的普遍推论，却不能否定 P37 的具体实验或线性定理。

**后续复评也限定了反例。** [P45 Asadollahzadeh 等，ICML 2026](https://proceedings.mlr.press/v306/asadollahzadeh26a.html) 同时列 P37、P38。按[公开版 §5.2 表 2](https://arxiv.org/abs/2605.29380) 的四个偏移，B/16 直接 FT 是 57.08±0.24，LP-FT 是 59.38±0.18，P38 的随机文本约束是 62.70±0.14，三个种子，均值±标准差。前两项方向又转回来。正文给 AdamW、10 轮、批 512，未证实分类头和 LP 额外预算与 P38 相同。尤其要注意表 1 加 ObjectNet 后，连 LP-FT 的原域数字也从 82.14 变成 82.44，无法单用新增一列来解释。正文与附录 E.3 给权重衰减 0.01 和 0.1。保留表内观察，不据它裁定最佳头或蒸馏机制。

**再换验收标准。** P38 的实际操作是把图像对一批随机词序列的打分约束在原模型附近，训练时多一次参考前向。看 [P38 式 7–8、附录表 11](https://proceedings.iclr.cc/paper_files/paper/2024/file/5a6e712ca15732a17039f428a4816809-Paper-Conference.pdf#page=31)，CUB 150 个已见类/50 个未见类，原零样本 55.3/52.5，普通 FT 83.1/33.6，加约束后 82.6±0.2/48.5±0.5（三次测量，标准差）。未见类仍低于原模型。若关心换任务后**再训一个头**还能否读出来，[P39 Huang 等，ICML 2025，表 1、图 3、附表 5](https://proceedings.mlr.press/v267/huang25ac.html) 才是更贴切的检验。它直接重做 LP-FT 并引入邻域对齐。先用原特征定近邻，再让更新后的邻居靠近，加入合成特征扩充局部样本。ImageNet 微调后另在 DTD、EuroSAT、GTSRB、RESISC45、SVHN 训探针，平均准确率相对各自更新前的变化如下。这里没有沿用原分类头，不能称作保留零样本能力。

| [P39 附表 5](https://proceedings.mlr.press/v267/huang25ac.html) | 朴素微调 | LP-FT | 只对齐邻域 | 再加合成特征 |
| --- | ---: | ---: | ---: | ---: |
| DINOv2 B/14 | −2.71 | −1.86 | +0.68 | +0.85 |
| MAE B/16 | −5.10 | −4.36 | −0.08 | +0.39 |

四列单位均为百分点。朴素行用随机头，其余行用 LP 头，应先比后三列。DINOv2 上最后一步只多 0.85−0.68＝0.17 点，缺差值区间。P39 是更新权重上的相邻检验，不能替代 P38 的同标签偏移对照。

**三项判断。** 问题有直接支持，P37 原域收益与换子类损失并存。操作存在相反证据，P38 的同一日程下 LP-FT 甚至落后零向量头。机制证据冲突，P37 在线性假设内有证明，P38 的 CLIP 实验中位移与准确率脱钩，P39 的局部结构约束有用也不能证明它是唯一原因。

#### 为什么提高分辨率反而更差？先分清一个窗口能看到什么

开放词表分割希望用更大图看清小物体。若显存只容许固定窗口，窗内先判类别再拼接，增加像素也可能让同一物体被分开理解。决定要改的是窗口之间的信息交换，还是另付一次分割代价，可以从原模型的下降曲线开始。

[P40 Shi 等，ICCV 2025，表 1](https://openaccess.thecvf.com/content/ICCV2025/papers/Shi_Harnessing_Vision_Foundation_Models_for_High-Performance_Training-Free_Open_Vocabulary_Segmentation_ICCV_2025_paper.pdf) 在 Pascal VOC 上测 ProxyCLIP 配 DINO-B/16。短边从 336 到 688，窗口同为 336，去背景 mIoU 79.7→70.0，含背景 59.3→53.5。336→448 时含背景仅 59.3→59.2。224 那列窗口也变了，不用于这个推断。分辨率还改变了物体相对尺度，光看曲线无法把损失归给断窗。

再看 [P40 表 3–5](https://openaccess.thecvf.com/content/ICCV2025/papers/Shi_Harnessing_Vision_Foundation_Models_for_High-Performance_Training-Free_Open_Vocabulary_Segmentation_ICCV_2025_paper.pdf)。作者在另一个起点 MaskCLIP 上保留 SAM 特征余弦相似度，窗内各算再拼与先拼特征再全局算的八口径平均 mIoU 为 34.1/40.6，差 6.5 点。这里同时改了相关矩阵的覆盖范围。八个口径中 VOC 和 Context 各含两种背景定义，不能当八次独立复现。回到 ProxyCLIP，CLIP-B/16、SAM-B/16 配置的原始、单做精修、只做亲和聚合、两者都做分别为 41.0、43.6、44.3、45.8。最能改使用决定的是表 5 的 VOC21，已有聚合时不精修 64.5，只给预测掩码 58.3，只给预测框和点 58.9，三者合用 67.1。提示来自模型自己的粗预测，不能与人工框或真值框混算。

**可省掉什么。** [P41 Lee 等，CVPR 2026，表 1、2 及 §5.1](https://openaccess.thecvf.com/content/CVPR2026/papers/Lee_Looking_Beyond_the_Window_Global-Local_Aligned_CLIP_for_Training-free_Open-Vocabulary_CVPR_2026_paper.pdf) 是外部平行路线。用 CLIP、DINO 扩大参与注意力的窗口，再用相似标记聚合参照，动态归一化。未用 SAM 的 ProxyCLIP 配置在其表内为 42.3→44.0，逐数据集手调至 44.3。另一个手调基线 CASS 得 44.4。只读其表 2 的 30.8→43.1 会夸大单项贡献，因为同时加了跨窗键值与归一化。两篇共享基线和基准，缺同一代码、分辨率、提示、显存和时间下直接比较，不能相减排榜。P40 也按数据集选短边和步长，在验证集报告结果，选择过程未证明与评价集独立。

**三项判断。** 问题有直接支持，P40 表 1 同窗失分。先拼特征的整项操作有直接支持，表 3 同 Cos 对照。具体机制仅有间接支持，物体尺度和跨窗相似度都变了，缺同一物体在窗内及跨窗的配对错误率。两组方法没有更新原权重，旧接口仍可直接调用，但换成整套系统后的图文检索与独立提示分割能力未复测。

#### 一个学生学多个教师，学到的能力会不会随输入尺寸切换？

把检索、几何、分割交给同一编码器后，用户很自然地按任务改变输入尺寸。即使每个任务在惯用尺寸上都能用，换尺寸时仍可能突然不再像同一位教师，也会改变零样本分类。这要求检查同一学生沿分辨率轴的任务曲线。

[P42 Ranzinger 等，CVPR 2024，表 3、§4、图 4](https://openaccess.thecvf.com/content/CVPR2024/papers/Ranzinger_AM-RADIO_Agglomerative_Vision_Foundation_Model_Reduce_All_Domains_Into_One_CVPR_2024_paper.pdf) 的小实验已显出取舍。ViT-L/14 在 LAION-400M 上只改局部监督来源，无局部监督到同时学两位教师，ADE20K 线性分割 41.18→48.13，ImageNet 零样本却从 75.77 到 74.85。最终系统另用 DataComp-1B、两种 CLIP、DINOv2 和 SAM，学生在联合阶段向前几位学 432 分辨率，向 SAM 学 1024。图 4 将学生的 DINOv2 适配头插值到对应网格，与 518 像素教师比均方误差，720 像素附近突跳。单凭这张图还不知道谁会判错。

[P43 Heinrich 等，CVPR 2025，§2.2、图 2–5、表 1](https://openaccess.thecvf.com/content/CVPR2025/papers/Heinrich_RADIOv2.5_Improved_Baselines_for_Agglomerative_Vision_Foundation_Models_CVPR_2025_paper.pdf) 与 P42 有 Heinrich、Ranzinger、Kautz 等共同作者。作者说明先注意到高分辨率基准表现差，才检查特征。为快速实验用 ViT-L 重建旧配方 A，原发布主模型是 ViT-H，不能把两个阈值拼成同一条曲线。A 的零样本准确率约在 512 像素后陡降，高分辨率更像 SAM。把所有教师与各尺度学生匹配，低分辨率教师对应下采样学生特征，高分辨率教师一次处理多张拼图，裁回各小图。图 2 只做前两阶段能避开突变，高分辨率质量仍衰减。表 2 同一新模型 L 把整图改成分块，粗尺度不一致度从 0.165 升至 0.369，越低越好，属于特征代理量。

| [P43 表 1](https://openaccess.thecvf.com/content/CVPR2025/papers/Heinrich_RADIOv2.5_Improved_Baselines_for_Agglomerative_Vision_Foundation_Models_CVPR_2025_paper.pdf) 逐行检验 | ImageNet 零样本 | ADE20K | DocVQA | SAM COCO |
| --- | ---: | ---: | ---: | ---: |
| A 重建基线 | 78.35 | 50.03 | 24.19 | 73.77 |
| B 多尺度配方 | 81.21 | 52.84 | 33.99 | 75.49 |
| C 再改教师组合，含 SigLIP | 81.01 | 52.95 | 45.80 | 74.19 |

表内沿各任务原尺度横向读变化，不能把列相加。ADE 用冻结特征训探针并取三种分辨率最好成绩。C 行标题写加入 OpenAI CLIP 和 SigLIP，§2.2 基线清单已列 OpenAI CLIP，因此仅按整组变化解释。文档问答提高时分割代理反降。更关键的是 A 为 600k 步，§4 的三阶段日程合计 300k×3，尺寸和每步工作量也变，不能从 A、B 宣称等计算下单一损失的收益。未核到独立团队在相同预算复跑这条尺寸曲线。

**三项判断。** 问题有直接支持，P43 图 2 补上任务损失。操作在整套日程层面有直接支持，单独跨尺度监督仅有间接支持。教师与尺寸绑定的机制仅有间接支持，后续改日程也改变了训练量。它和 P40 不能互相代证，P40 在同一模型推理时改变了接收信息的范围。

#### 获得、保留与成本分账

| 路线与产物 | 获得 | 旧能力证据 | 可训练量 | 训练总成本线索 | 推理成本与简单替代 |
| --- | --- | --- | --- | --- | --- |
| [P37](https://openreview.net/pdf?id=UYneFzXSJWh) 任务适配 | 部分大偏移改善 | 同标签换子类，其他任务未知 | 只训头再全量 | ImageNet 5+5 轮，另有选参 | 单模型，LP 有时足够 |
| [P38](https://proceedings.iclr.cc/paper_files/paper/2024/file/5a6e712ca15732a17039f428a4816809-Paper-Conference.pdf) 图文约束 | 缓解未见类损失 | CUB 仍低于零样本 | 更新视觉侧，保留原模型作参照 | 附录第 30 页，ImageNet 50k 步 FT 175±8、KD 209±11、本文 211±18 分钟，五次，增加参考前向 | 不需在线随机文本参照，可先换类名头 |
| [P39](https://proceedings.mlr.press/v267/huang25ac.html) 可迁移特征 | 另训探针少遗忘 | 五任务重读出，零样本未知 | 端到端另加 23.6k 参数生成器，另试 16-shot 提示调整 | §4 同文 A100 端到端平均用时增 17%，仅邻域增 7%，少样本分别增 21%、9% | 去掉训练辅助分支，绝对延迟未核 |
| [P40](https://openaccess.thecvf.com/content/ICCV2025/papers/Shi_Harnessing_Vision_Foundation_Models_for_High-Performance_Training-Free_Open_Vocabulary_Segmentation_ICCV_2025_paper.pdf)、[P41](https://openaccess.thecvf.com/content/CVPR2026/papers/Lee_Looking_Beyond_the_Window_Global-Local_Aligned_CLIP_for_Training-free_Open-Vocabulary_CVPR_2026_paper.pdf) 分割系统 | 跨窗语义 | 旧任务未复测 | 0 | 不训练，仍有数据集参数选择 | 每图多个窗口，P40 另有 SAM 编码与提示解码，P41 全窗注意力需额外显存 |
| [P42](https://openaccess.thecvf.com/content/CVPR2024/papers/Ranzinger_AM-RADIO_Agglomerative_Vision_Foundation_Model_Reduce_All_Domains_Into_One_CVPR_2024_paper.pdf)、[P43](https://openaccess.thecvf.com/content/CVPR2025/papers/Heinrich_RADIOv2.5_Improved_Baselines_for_Agglomerative_Vision_Foundation_Models_CVPR_2025_paper.pdf) 通用新学生 | 多个接口 | 分类、分割、问答分别复测 | 学生及投影头，教师冻结 | P42 报 600k 步、约 614M 次采样，多教师前向不能忽略 | 单学生另接任务头。P42 表 7，A100、TensorRT 9.0.1、批 128、224²，E-RADIO-B 有/无上采样 6422/7040 图每秒，ADE 44.03/41.26 |
| [P45](https://arxiv.org/abs/2605.29380) 轨迹教师 | 对比微调时缓和遗忘 | 同标签偏移，旧任务完整保留未知 | 视觉侧与教师状态 | 表 4，H100、B/16 每轮约 22 分钟，直接 FT 约 16 分钟 | 单学生，未核实端到端延迟 |
| [P44](https://proceedings.neurips.cc/paper_files/paper/2023/file/1644c9af28ab7916874f6fd6228a9bcf-Paper-Conference.pdf) 同底座多任务权重合并 | 减少参数更新互相抵消 | 表 1 为八个已适配任务，原零样本未知 | 合并本身不反传 | 依赖八次任务微调，选系数还可能要验证集 | 一套权重。ViT-B/32 无验证集时平均权重 65.8、筛小量并统一符号 72.4，联合训练 88.9。表 3 WNLI 同任务十模型，任务算术 59.2 反超 58.8，仅是语言反例 |

表中未明列的峰值显存、端到端延迟和总能耗均未核到可比测量。P44 多任务来自共享初始化，没检验任意独立底座能否直接合并。普通预测集成在该文表 3 的 WNLI 为 45.1，不能据此判断视觉集成。

#### 只按参数量选适配器，会错误预估哪笔账？

Kwonyoung Kim 等 [P46，CVPR 2025 §5.1–5.4 表1–4](https://openaccess.thecvf.com/content/CVPR2025/papers/Kim_Faster_Parameter-Efficient_Tuning_with_Token_Redundancy_Reduction_CVPR_2025_paper.pdf#page=6) 用有监督 ImageNet-21K ViT-B/16，平行检验复用的代价。VTAB-1K 各任务训练加验证共 1,000 个有标签样本，测试 19 项分三组，最后平权平均三组。作者训练用 AdamW 100 轮。单张 A6000，显存取训练批量 64，推理取批量 256 的每图时间，不能拿去估单请求响应。

| 同一类底座 | 可调量 M，原表口径 | 测试 Top-1 % ↑ | 训练 GB ↓ | 每图 GFLOPs ↓ | 每图 ms ↓ |
|---|---:|---:|---:|---:|---:|
| 全调 | 85.8 | 68.9 | 11.9 | 17.6 | 2.62 |
| 线性 | 0，另训头 | 57.6 | 2.7 | 17.6 | 2.62 |
| LoRA | 0.29 | 75.7 | 8.4 | 17.6 | 2.62 |
| LoRA 加第六层合并 | 0.30 | 75.6 | 7.1 | 13.3 | 2.10 |

读第三行就有动机。保存的更新小了，推理仍要处理原来那么多位置。第四行增加少量可调参数，反而少算。表4 LoRA 训练时间 6.24→5.03，沿用表头 s/it，未推算全程。旧 ImageNet 能力未知，未核到各方法等额选参、样本去重、均值差的区间。不能称保真。

**哪一项改动负责提速？** 换到表3的 Bi-AdaptFormer，训练和推理均在第六层从 197 个 token 合并掉 98 个。简单二分匹配已省 0.61 ms、1.38 GB，正确率低 0.18 个百分点。学习用于匹配的键并阻断该梯度向骨干传播后省 0.62 ms、1.41 GB，低 0.05 个百分点。放通梯度低 1.70 个百分点。另见[补表6](https://openaccess.thecvf.com/content/CVPR2025/supplemental/Kim_Faster_Parameter-Efficient_Tuning_CVPR_2025_supplemental.pdf)，不同适配器仍有损失。问题**有直接支持**，减少位置数对速度的贡献**有直接支持**，复杂匹配对提速的必要性**存在相反证据**。作者提出 token 间相互拉扯，梯度开关也可能改变优化稳定性，机制**仅有间接支持**。

<a id="d"></a>

### D　换了实际观测条件，旧模型是否仍值得选

出版年或预印本版本年　2023 年 [P47](#p47)、[P50](#p50)、[P51](#p51)　·　2024 年 [P52](#p52)、[P57](#p57)、[P60](#p60)　·　2025 年 [P53](#p53)、[P54](#p54)、[P55](#p55)、[P59](#p59)　·　2026 年 [P48](#p48)、[P49](#p49)、[P56](#p56)、[P58](#p58)

#### 同一批地块多加雷达，为什么反而分得更差？

已经有能把光学与雷达对齐的权重。做农田制图时，多接一路传感器意味着还要准备、配准和汇集另一组时相。即使数据已经齐备，分类的人也需要知道，加进去能不能把同一批地块的作物分得更准。

**先核早期成功的单位。** [P47 Fuller 等，NeurIPS 2023，§4 表 3、4](https://proceedings.neurips.cc/paper_files/paper/2023/file/11822e84689e631615199db3b75cd0e4-Paper-Conference.pdf) 在约百万对 Sentinel-1/2 上同时做跨传感器对比和遮挡重建。DFC2020 用 46,152 个训练、8,874 个验证样本，裁 96²，在冻结局部编码上训练线性层。光学输入的 SatMAE-B、CROMA-B 分别为 45.53、46.67 mIoU。后者把雷达、光学、联合三组表示拼接后得到 51.58，差 51.58−46.67＝4.91 点。L 版同项 49.78→53.24。增加输入同时加宽读出，不能归因于某个预训练损失。[官方 use_croma.py](https://github.com/antofuller/CROMA/blob/main/use_croma.py) 的 PretrainedCROMA.forward 分开返回联合特征，配对输入并不指定下游只能用哪一组。

**最短的反证在一张附表。** Marsocci 等外部团队的 [P48 PANGAEA 公开稿 §4、附录 A.3 表 A3–A5](https://arxiv.org/abs/2412.04204) 直接冻结既有模型，不沿用 P47 的下游协议。PASTIS-R 包含法国 2,433 个影像块，每条时间序列等距保留六次观测，任务是像素级作物分割。时间维先做线性压缩或注意力聚合 L-TAE，再接 UPerNet。默认解码器 80 轮，验证集选检查点，测试集计分。

| 输入，100% 标注 | 线性时间融合 mIoU | L-TAE mIoU |
| --- | ---: | ---: |
| CROMA 仅光学 | 32.06 | 38.51 |
| CROMA 光学与雷达 | 27.75 | 32.32 |
| CROMA 仅雷达 | 20.68 | 21.61 |
| S12-DINO 仅光学 | 32.45 | 36.18 |
| 普通 ViT 基线，仅光学 | 36.57 | 38.53 |

同一光学底座只换时间融合，增加 38.51−32.06＝6.45 点，甚至改变它与 S12-DINO 的顺序。固定 L-TAE 加雷达，变化却是 32.32−38.51＝−6.19 点。仅 10% 标注时联合/光学为 32.80/37.24，方向仍在。普通 ViT 行是监督训练的系统对照，0.02 点差无区间，不能说两者等效。雷达单路表现差与作者的解释一致，但分支、编码层输出、观测日期和融合方式也能影响联合结果。未核到同一读出宽度、同一日期和相同波段缺失模式的复跑。P47 测地表覆盖，P48 测多时相农作物，反转限定了应用范围，两组不能拼为跨论文增减。[P48 官方仓库](https://github.com/VMarsocci/pangaea-bench) 的 2.0 更新说明还列出精确率与召回率对调、回归误差依赖批量、Prithvi 孪生解码时重初始化等修复。这里按原稿读 CROMA 的 mIoU，未核新版重算，不能把其他指标的修复自行套到此列。

**再问是否需要专用预训练。** [P59 Xu 等，ICLR 2025，表 2、18、19](https://proceedings.iclr.cc/paper_files/paper/2025/file/ffa1301939cc707d6e986e6c4124340b-Paper-Conference.pdf) 对九个卫星分类任务调监督网络的卷积核、膨胀率和超参。平均分混合 top-1 与 mAP，调过的监督流程 77.85，SatMAE-L 77.75，CROMA-L 78.03，DOFA-L 78.80。只用 20% 数据，监督流程、CROMA-L、DOFA-L 为 71.49、73.13、74.26。表 18 的卫星开发调参成本分别为 29.24、81.88、75.04 个 L40 GPU 小时，后两者以四次微调估算，均未计基础预训练。原文承认部分复现低于发布成绩。它削弱了只与未经调优小模型相比就主张重训的依据，无法代替 P48 的分割实验。

两篇 2026 年 11 月预印本提供了新权重边界，均缺长期独立复核。

- [P49 Agrawal 等，表 3、5 与 §5.1](https://arxiv.org/abs/2611.13849) 在五个 RGB 场景库以六次分层随机 10/90 划分做配对。SatMAE 减通用 MAE-L 的 k-NN 均值从原读出 −0.2 点变为末层局部向量均池化 +12.0 点，主因是通用 MAE 的该读出变差。改训线性头分别为 −4.2、−2.6 点。DINOv3-SAT 对通用 L 的注意力探针差为 −4.6 点。随机图像拆分没验证地理隔离。两项已用于 RemoteCLIP 预训练的库被排出它的比较。
- [P58 Sharma 等，§VII–VIII、表 VIII–X](https://arxiv.org/abs/2611.08003) 改测十个高分辨率任务。以三个解码器种子计，10% 标注时 SkySense 与通用 DINOv3-L 综合接近度为 65.8±0.4、64.0±0.3，全部标注时 69.2±0.1、69.5±0.1。这是按任务归一化的几何均值乘 100，非准确率。用 1,018,163 块高分辨率 RGB 影像、有放回采样约 2,000 步继续自监督，NZ Cattle 检测 10% 标注时 mAP@50 从 59.1±2.0 到 67.0±2.8，SkySense 仍有 75.6±0.7。另固定解码器种子换三次续训种子，10% 综合值 64.8±0.2。学习率选择参考了 ImageNet 近邻保持，故 71.9→72.1 不能作完全独立的保留测试。按来源与地理信息去重，作者承认仍可能重叠，未见等步数通用图像续训对照。

**三项判断。** 问题有直接支持，P48 同作物任务加输入反降。时间融合有直接支持，同一光学权重只换聚合就有变化。P58 对继续训练整套操作有直接支持。机制仅有间接支持，雷达分支的低分与训练域、配准、读出等解释仍可并存。这些实验未测制图人员返工时间或农户损失。

#### 检查错位时，正常参考库把错误也收进去了

只有一张合格品作参照，旋转它有时能覆盖真实相机视角。若元件转了方向就应判不合格，同一个操作会把应当报警的样本变得像合格品。

[P55 Damm 等，WACV 2025，§3](https://openaccess.thecvf.com/content/WACV2025/papers/Damm_AnomalyDINO_Boosting_Patch-Based_Few-Shot_Anomaly_Detection_with_DINOv2_WACV_2025_paper.pdf) 冻结 DINOv2-S，以正常局部向量库中的最近邻距离打分。先看[补充图 11、13 与附录 C](https://openaccess.thecvf.com/content/WACV2025/supplemental/Damm_AnomalyDINO_Boosting_Patch-Based_WACV_2025_supplemental.pdf)。MVTec-AD 单参照、448 像素的螺丝，旋转使图像 AUROC 从 65.6 到 89.2。图 13 同一张错位晶体管，旋转参考时漏掉，不旋转可见。前者是类别结果，后者是一张图，不能拿它估计漏检频率。

独立团队 [P56 Lendering 等，CVPR 2026，§4.3、表 1](https://openaccess.thecvf.com/content/CVPR2026/papers/Lendering_SubspaceAD_Training-Free_Few-Shot_Anomaly_Detection_via_Subspace_Modeling_CVPR_2026_paper.pdf) 沿用正常参考与局部异常聚合思想，改用 DINOv2-G 第 22–28 层均值，用正常参考拟合主成分空间，以重建残差判异。通常每张参考随机旋转 30 次，主表知道晶体管方向有意义，单独豁免。真正改变判断的是[补充表 5、11，附录 G](https://openaccess.thecvf.com/content/CVPR2026/supplemental/Lendering_SubspaceAD_Training-Free_Few-Shot_CVPR_2026_supplemental.pdf)。同库、同类、同 672 像素，单参照从豁免改为统一旋转，图像 AUROC 96.6±0.8→89.2±7.6，区域重叠 PRO 64.9±1.1→61.1±1.0，五次均值±标准差。四参照 PRO 仍从 67.8±0.5 到 62.8±0.6。未给抽样配对差区间或固定报警阈值。P55、P56 共享测试图，不是两批新工厂数据。

**最便宜的处理是取消该类增强。** P56 补表 7 换 DINOv3-7B，同为 672、单参照，VisA 图像 AUROC 92.8，主表 DINOv2-G 为 93.4±0.7。相同层号并非等相对深度，不能说新模型普遍更弱。P56 §3.5 报 672 像素单图 H100 约 300 ms，约 226 ms 用于骨干。补表 10 在 448 像素比较前作 A40、后作 H100，不据此算提速。P56 的批量零样本行还有整批未标注测试图，和逐张上线有不同信息预算。

**三项判断。** 问题有直接支持，方向敏感类别的定位和排序都损失。限制旋转有直接支持，换主成分法的独立贡献仅有间接支持，主表连骨干和先验都换了。机制有直接支持到「把方向变化当正常会影响检测」这一层，未逐缺陷分解错误，仍不能断言全部损失由错位漏检造成。

#### 仿真能否替实机选模型？先对齐能用的演示和检查点

[P50 Nair 等，CoRL 第六届，表 2](https://proceedings.mlr.press/v205/nair23a/nair23a.pdf) 用第一人称视频预训练，冻结视觉编码器做行为克隆。Franka 上 R3M 与同用 Ego4D 的 MoCo 为 53.1 (2.7) 和 42.0 (2.8)，三策略种子、多个视点及演示预算，训练过程中反复在线测并取最好成功率。[P51 Majumdar 等，NeurIPS 2023，表 2、4、图 4](https://proceedings.neurips.cc/paper_files/paper/2023/file/022ca1bed6b574b962c48a2856eb207b-Paper-Conference.pdf) 有共同作者 Rajeswaran，直接测 R3M，另以掩码自编码训练 VC-1，未继承 R3M 权重。冻结时跨基准平均 58.0 对 68.7，R3M 在 Adroit、MetaWorld、DMControl 仍领先。

**真正有后果的问题是实机上负担不起同样频繁的验证。** [P52 Silwal 等，ICRA 2024，表 I、图 3–4、§IV-B](https://pvrs-sim2real.github.io/assets/2310.02219.pdf) 与 P51 大量作者重叠。五种编码器在有真实演示的四项任务上，按模型与任务配对，CortexBench 近似任务与实机成绩的相关系数为 −0.475。换成更接近实机的仿真任务，匹配演示数、取末次检查点，升至 0.895。此处按图 3 及正文，导言另述 0.929，未核清口径。Franka 三项各三种子，每种子十个回合，取瓶子时 VC-1 Base/Large 实机成功率 83/43，导航却为 60/90。导航完全仿真训练，未混入四项相关分析。仿真成绩能否帮助选编码器，与仿真学到的策略能否直接执行，是两种问题。图 4 显示少演示模仿学习的策略直接迁移效果很弱。

独立的 [P60 Schneider 等，NeurIPS 2024，图 3–4、附录 A.1](https://proceedings.neurips.cc/paper_files/paper/2024/file/39b1126cdba0a37986fa14f568471ae8-Paper-Conference.pdf) 用基于模型的强化学习，DMC 上从头训练的卷积编码器在样本效率上优于所测冻结特征，包括 R3M、VC-1 和 DINOv2。DreamerV3 每组合六个种子，末测每种子两百回合。这里学习世界模型、可大量交互，不能推翻 P52 的少演示实机结果。**三项判断**为选模问题有直接支持，整套评测调整有直接支持，单独由检查点选择造成变化仅有间接支持，任务匹配也变了。

#### 跨领域对照表

| 观测与决策 | 要保留的信息 | 改变条件与原始损失 | 最小处理及类比失效处 |
| --- | --- | --- | --- |
| [P47](https://proceedings.neurips.cc/paper_files/paper/2023/file/11822e84689e631615199db3b75cd0e4-Paper-Conference.pdf)、[P48](https://arxiv.org/abs/2412.04204) 多时相地块→作物标签 | 生长变化 | 只加一路数据可能降 mIoU | 切换分支或聚合，不能外推至无云光学缺失时 |
| [P50](https://proceedings.mlr.press/v205/nair23a/nair23a.pdf)–[P52](https://pvrs-sim2real.github.io/assets/2310.02219.pdf) 视觉观察和演示→动作 | 位置、视角与动作反馈 | 模拟排名随预算和选模规则变化 | 同演示数、末检查点。无实机演示的导航是另一问题 |
| [P53 Qian 等，CVPR 2025，表 2](https://openaccess.thecvf.com/content/CVPR2025/papers/Qian_3D-MVP_3D_Multiview_Pretraining_for_Manipulation_CVPR_2025_paper.pdf) 四台 128² RGB-D 相机→抓手姿态 | 视点间三维关系 | RLBench 18 项，原 RVT 和只改架构均 62.9%，Objaverse 只遮 RGB 67.6%，全通道遮挡 64.4% | 用任务自身 RLBench 数据预训练也达 67.5%。未直接测强二维预训练，仿真无噪声相机不能代表实机 |
| [P54 Hasson 等，ICCV 2025，图 3、表 5](https://openaccess.thecvf.com/content/ICCV2025/papers/Hasson_SciVid_Cross-Domain_Evaluation_of_Video_Models_in_Scientific_Applications_ICCV_2025_paper.pdf) 视频片段→动物行为或点轨迹 | 有些行为凭外观可判，跟踪需要同一点的位移 | 相同任务读出，DINOv2-L、VideoMAE-L、V-JEPA-L 在 CalMS21 的 mAP 为 0.867/0.779/0.829，在 STIR 的点定位精度为 0.191/0.456/0.408，简单缩图读出已达 0.280 | 在另一个 4DS-e 上打乱帧再训练读出，跟踪降幅大，台风任务变化在噪声内。没有给这三者各自的同对象乱序因果分解 |
| [P55](https://openaccess.thecvf.com/content/WACV2025/papers/Damm_AnomalyDINO_Boosting_Patch-Based_Few-Shot_Anomaly_Detection_with_DINOv2_WACV_2025_paper.pdf)、[P56](https://openaccess.thecvf.com/content/CVPR2026/papers/Lendering_SubspaceAD_Training-Free_Few-Shot_Anomaly_Detection_via_Subspace_Modeling_CVPR_2026_paper.pdf) 合格图与待检图→报警及定位 | 装配方向 | 增强可直接改变异常定义 | 按类决定是否旋转，工件允许任意转动则结论反向 |
| [P57 Liu 等，TACL 2024，表 1、图 7、9、§4](https://aclanthology.org/2024.tacl-1.9.pdf) 词元序列→取值或回答 | 位置改变时仍能提取同一证据 | 每长度 500 例，GPT-3.5-Turbo 16K 在 300 对键值任务最差位置 45.6%，首尾都给查询可达 100% | 多文档问答不随之同幅改善。与 P40 可比的是保持内容、改可见上下文，真实问答还有证据选择，不能从取值成功推导推理成功 |

P53 引入新的预训练资料与重建任务，P54 主要贡献在检验旧能力和改变测量。两者都没有证明换一个新底座是满足三维或时序需求的唯一办法。

<a id="e"></a>

### E　显微和病理中的三种“保留”

出版年或预印本版本年　2024 年 [P61](#p61)、[P62](#p62)、[P66](#p66)　·　2025 年 [P63](#p63)、[P65](#p65)　·　2026 年 [P64](#p64)、[P67](#p67)、[P68](#p68)、[P69](#p69)、[P70](#p70)、[P71](#p71)、[P72](#p72)

#### 从同一细胞分得准，到同一作用能否找回来

一套表征可以极善于认出某次实验的图，换块板就认不出原处理。药筛人员仍可能用它从另一批化合物里找到相同作用的候选。只看模型能否认出处理，可能同时高估它的复现性、低估它的生物学用途。

先看 Moshkov 等 [P61，图 2A–D](https://pmc.ncbi.nlm.nih.gov/articles/PMC10881515/)。在 BBBC037、022、036 上，以处理身份监督单细胞分类。随机抽细胞验证，模型看过同板其他细胞。每种处理留两个完整重复孔、按板分开验证，处理种类仍在训练中，验证 F1 却明显落后。**再移到 D**，两组模型在孔级校正后的生物匹配很接近。换了验证分组，也换了下游问题，不能由此推断每个单细胞都恢复了正确标签。图 6B 更有鉴别力，横轴最左是未校正，右侧加强用阴性对照估计的白化，纵轴是生物匹配 mAP。作者报告平均约提高 50%（相对量），正文对补图 5 的说明称 Harmony 和梯度反转未赶上它。以对照孔的大方差方向代表干扰是明确假设，真实处理也可能沿这些方向变化。

换到自蒸馏，Moutakanni 等 [P63，图 7、表 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC12826486/) 直接复测了 P61 的 CP-CNN，还测了 OpenPhenom 和 SubCell。LINCS 的 A549 五通道荧光单细胞按视野、孔、处理逐层取均值，白化在孔后、处理平均前。看 **With / Without B.C.** 两列，十次实验的作用机制分类 PR-AUC 按原表尺度分别为 Cell-DINO 7.67±0.29 / 5.48±0.33，CP-CNN 7.32±0.21 / 5.54±0.17，OpenPhenom 6.40±0.15 / 4.09±0.25，SubCell 7.65±0.17 / 6.18±0.19。去掉校正，前两者均值次序翻转，差距很小。表称前者下降 28.45%，按显示值算 (7.67−5.48)/7.67≈28.55%，精确分母未见。作者及实验资源有交叠，不能算四次独立复现。表 3 的 kNN 还在同一视野级 HPA 数据给出另一种反例。Cell-DINO 对 SimCLR 蛋白定位 F1 为 76.8 / 34.8，换成细胞系识别为 84.4 / 87.6。作者[训练配置](https://github.com/facebookresearch/dinov2/blob/main/docs/README_CELL_DINO.md)的 HPA 示例以 ALL 自监督训练，再做 TRAIN/VAL 读出，切勿自动解释为预训练未见验证图。

**两个会改变结论的反查。** Arevalo 等 [P62，图 3、5、6](https://pmc.ncbi.nlm.nih.gov/articles/PMC11297288/) 与 P61 共有 Carpenter、Singh，评的是 JUMP 孔均值 CellProfiler 特征。多实验室、多显微系统、少重复的场景 5 含 82,412 种化合物、60 批、5 个实验室。Seurat CCA 去批次强，Seurat 系列和 Harmony 保存生物变化的指标高。场景 4 相对 2，批次指标掉得比生物指标明显。用化合物身份做代理、改特征和批次构成，足以使“哪种校正最好”失去通用答案。这里没有对同一份 P61 特征的正面反驳。

另一组 Abdelmoula 等 [P64，表 1，图 2、4，Methods 的 compound retrieval](https://pmc.ncbi.nlm.nih.gov/articles/PMC13736651/) 在 JUMP 预训练中完整留出来源 6，训练用 119,876 个化合物、353,607 个孔，每孔抽一个视野。权重固定后，跨批找同一化合物（PNSB）与跨批找**同靶的另一化合物**（NSCB）分开测。看表 1 的两重复组（669 种）和至少六重复组（307 种），无需把仅 6 种化合物的中间组合并。来源 6 涵盖 59,145 种化合物、246 块板、13 个实验批次，符合重复条件的只是其中一部分。下列均为 PNSB 的平均 mAP（%），箭头左为原值、右为后处理。

| 原表行 | 两重复 | 至少六重复 |
| --- | --- | --- |
| CellProfiler | 0.07 → 8.67 | 0.82 → 30.17 |
| MAE ViT-B/16 | 2.16 → 3.05 | 6.02 → 16.40 |
| DINO ViT-B/16 | 2.74 → 13.93 | 10.92 → 41.63 |
| DINOv2 ViT-B/16 | 3.03 → 13.72 | 12.82 → 41.95 |
| 同规格、跨批采样 | 4.61 → 15.39 | 18.02 → 44.25 |
| 跨批采样、去掉增强 | 4.24 → 11.76 | 14.58 → 37.17 |

在两重复组，原配方的后处理差为 13.72−3.03＝10.69 个百分点。校正后再比较训练采样是 15.39−13.72＝1.67 个百分点。后者只是一组均值。回看旧配方也有反例，校正后 DINO 在两重复组略高，至少六重复组则略低，原表没有给出这两组差的置信区间。深度特征依次做 DMSO 白化、按板中位数绝对偏差归一化及 Harmony，需要该批样本统计量。经典特征有自己的预处理，跨行比较包含整套流程。所有模型的复现指标都受益，图 2 中生物相关性显著提高却仅见于 CellProfiler 和 DINO 类。PNSB 没排除孔位，兼排孔位的 PNSBW 在 JUMP 各来源共同可用的阳性对照仅 14 种。跨站点 HepG2 验证中，图 4 报告 DINO 与传统特征共同找到的作用机制占 59%。这些测试没有给出命中候选最终获药理验证的比例。P64 与 P62 共享 JUMP 资源，P64 的 DINOv2 表示训练路线，未见直接继承 P63 参数的证据。

**把图像张数与覆盖分开。** P64 的 Experimental settings 明列来源 3 每孔取九个视野，共 591,101 个五通道视野、58,662 种化合物。七来源方案每孔只取一个，视野反降至 353,607，化合物却增至 119,876。表 1 两重复组同 B/16 校正后，单源 11.71%、多源 13.72%。两边 400 轮，采样总量、来源和化学多样性一起变，只能说更多视野未保证更好。跨批正对还用到处理元数据。

**三项判断。** 问题有直接支持，P63 表 4 在下游读到了损失。校正操作有直接支持，P64 固定编码器复测，同时有经典特征超过 MAE 的反例。彻底分离技术与真实变化的机制仅有间接支持，P62 两组指标可分离，P64 孔位残留及 NSCB 反例仍在。真正改变的决定是用哪项任务挑表征、在何时估计技术变化。作者最早从哪张图起意未知。

#### 同一组织中心换尺度，怎样证明真的妨碍分类

病理研究者若按不同倍率下特征“最相似”选编码器，有可能选到换倍率后分类最不稳的一类候选。需要在相同留出切片上，分别测特征的接近程度和原决策能否继续使用。

先看两种传统验证的边界。Chen 等 [P66，正式版](https://doi.org/10.1038/s41591-024-02857-3) 的 UNI 是可复用切块编码器。[公开全文关于数据污染的段落、图2图注和 Methods 的 NSCLC subtyping](https://pmc.ncbi.nlm.nih.gov/articles/PMC11403354/)把 TCGA 内部留出和异源测试并列。用注意力多实例学习区分肺腺癌与肺鳞癌，TCGA 按标签分层为 848/97/98 张训练、验证、测试切片，CPTAC 另有 1,091 张（578/513）。按作者对补表23的正文报告，REMEDIS 平衡准确率从 97.3% 到 79.0%，UNI 从 94.7% 到 96.3%。同文的胶质瘤 IDH1 预测也出现逆转，TCGA 上 REMEDIS/UNI 为 81.9/80.8%，EBRAINS 为 79.2/85.6%（正文引补表31–32）。前者预训练接触大量 TCGA 切片。两处都换了队列和评测对象，不能由排名变化估计预训练暴露的净效应。

Neidlinger 等 [P67，图 2c–g、Results、Methods](https://doi.org/10.1038/s41551-025-01516-3) 直接测 CTransPath、Phikon、UNI、Virchow、CONCH、Prov-GigaPath 等 19 个模型。TCGA 上训练聚合器，向外测 CPTAC、DACHS 等，31 项中 5 项形态、19 项标志物、7 项预后。聚合器改成 ABMIL 平均 AUROC 低 0.01，排名大体稳定（正文对 Extended Data Fig. 3 的报告）。但把切片编码器处理过的块再交给统一多实例学习流程，未超过原始块。它限制的是这个读取接口，不能否定整片模型原生输出。Bareja 等 [P68，表 2、4，图 3a–c](https://pmc.ncbi.nlm.nih.gov/articles/PMC13507134/) 则在各队列内按患者 70/30 分开训练和测试切片任务，20× 取块、冻结编码器、训练线性头，另有按原划分的外部切块任务。病理视觉组与通用视觉组的 AUROC 组间差异未显著，通用 DINO 在异源 MGMT 任务可居首。这个结果无法推翻 P67 跨队列迁移。两篇复用了 TCGA、CPTAC 资源，不作重复计票。

Su [P69，图 8A–D、Mixed-Magnification、Limitations](https://doi.org/10.1007/s10278-026-02354-8) 直接控制被观察的组织。71 张 TCGA 切片、8 种癌，固定位置、224 像素，在 40×、10×、2.5× 取块。物理视野随之改变，[作者清单说明](https://github.com/Great-sophie/PathScaleBench)也专门强调这一点。冻结八个编码器，各倍率均值池化、L2 归一，训练折标准化、正则固定的逻辑回归。按患者分组，重复十次五折。用同一批留出切片比较在原倍率测试和换倍率测试的平衡准确率（BA），对六个有方向的变化取均值。

| 已发布编码器 | 原倍率 BA | 换倍率 BA | 原表差距 |
| --- | ---: | ---: | ---: |
| Virchow | 0.7196 | 0.2875 | 0.4321 |
| Virchow2 | 0.8328 | 0.6516 | 0.1812 |

差距少了 0.2509，即 25.09 个百分点，六个方向一致（配对符号翻转 p＝0.03125，方向共享切片）。但新版的全局核对齐 CKA 和邻域保持反而更低。按病例、模型和同一对倍率匹配的局部检索相似度与概率稳健性（真实类别负对数似然恶化的相反数）也只弱相关，ρ＝0.159，95% CI 0.059–0.264。1,704 条是 71×8×3 的重复观测。剔除明确用过 TCGA 的 Phikon、Midnight 后，各指标仍没有统一赢家。这比凭特征图挑模型多了一道实测，但器官和癌种纠缠，尚不能外推到罕见分型。

**三项判断。** 错倍率损失有直接支持，已有权重间换版差异有直接支持。混合倍率预训练的独立贡献仅有间接支持，训练集、优化与读出约定没有锁死。全局对齐越高就越稳的解释存在相反证据。此项 2026 年 10 月上线，未查到原队列独立复跑。另看 Akebli 等 [P70，表 5、6，§2.2.5](https://pmc.ncbi.nlm.nih.gov/articles/PMC13514156/)，同为 20×，UNI2-h 在 SemiCOL 混合来源与留扫描仪的整片 AUROC 为 0.998±0.001 / 0.995±0.005，在 BEETLE 切块宏 F1 为 0.859±0.039 / 0.714±0.119。两组任务、组织和读数均变。作者将复扫标本配对隔离，但这些均值仍不能区分仪器和中心构成。

#### 两个能打断类推的新对照

Mantes 等 [P71，CVPR 2026 表 2、4](https://openaccess.thecvf.com/content/CVPR2026/papers/Mantes_MuViT_Multi-Resolution_Vision_Transformers_for_Learning_Across_Scales_in_Microscopy_CVPR_2026_paper.pdf) 在合成图上让类别取决于在环内还是环外。单尺度均值 Dice 0.5003，双尺度用错坐标 0.3864，正确对齐 0.9538。相同双输入把“只是多看图”与“需要知道这些局部对应何处”分开了。真实鼠肾 KPIS 相同 UNETR 头单尺度 0.8492、双尺度 0.8958，表 4 缺少同样的错位行。对齐机制在构造任务有直接支持，真实分割只有间接支持。它也没有直接复测 P69 的人类切片分类。

Jiayuan Chen 等 [P72，CVPR 2026 表 2、3、图 3](https://openaccess.thecvf.com/content/CVPR2026/papers/Chen_Intervention-Aware_Multiscale_Representation_Learning_from_Imaging_Phenomics_and_Perturbation_Transcriptomics_CVPR_2026_paper.pdf) 的 RxRx3 同一 ViT 路线上，额外按药物分子做对齐，未见干预的单样本 Top-1 从 DINO 的 4.82% 升到 5.16%，而已知药靶关联检索 AP 从 .300 降到 .252。引入利用转录组和处理元数据的教师、测试仅用图像，分别为 5.62% 和 .317。图 3 变配对数量及教师是否微调，两者一同看比只报终值有用。配对增加也带来新图，任务二使用全体特征，未证实在新药物上的因果机制。

#### E 表　每一层的证据在哪儿停下

| 观察单位 | 直接比较和决策 | 不能推出 |
| --- | --- | --- |
| 亮场类器官、人机交互 | Archit 等 [P65 图 6a、User studies](https://pmc.ncbi.nlm.nih.gov/articles/PMC11903314/) 五位标注者。光镜通用版自动起步较快，交互掩码偏大，研究者后续选原 SAM。微调后与 CellPose 时间、质量相近，独立测试集趋势有别 | 特定工作流更快不能保证测试分割更好 |
| 活细胞实例、荧光核轨迹 | [P65 图 2、6c](https://pmc.ncbi.nlm.nih.gov/articles/PMC11903314/) LIVECell 随机纠错评测跑五次。荧光每三帧取一帧，单人用光镜版交互追踪优于原版，比 TrackMate 加人工修订慢、质量较好 | 亮场和荧光未配对同一对象，单人结果不能替代跨操作者检验 |
| 单细胞、视野到孔 | P61 图 2、P63 表 3–4 明确分开蛋白定位、处理预测和机制分类 | 聚合后找得回不能保证稀有亚群保留 |
| 批次、处理、实验室 | P62 图 5–6、P64 表 1 和图 2 同时看去批次、复现、同靶检索 | 新实验室与新化合物是不同的留出 |
| 切块、整片、患者 | P66–P70 比较预训练接触、聚合、来源、倍率。P67 真正训练后换队列 | 同片复测与跨人群比较不可互代，未证实改变治疗获益 |

<a id="f"></a>

### F　影像决策的反例往往在输入端

出版年或预印本版本年　2022 年 [P77](#p77)　·　2023 年 [P73](#p73)　·　2024 年 [P78](#p78)、[P79](#p79)、[P82](#p82)　·　2025 年 [P81](#p81)　·　2026 年 [P74](#p74)、[P75](#p75)、[P76](#p76)、[P80](#p80)、[P83](#p83)、[P84](#p84)

#### 眼底筛查只留视盘，在原队列好用，换中心会怎样

筛查团队只关心视盘杯盘比，把图裁到视盘似乎可以排除干扰。可若以同样高的特异度筛出要转诊的眼，内部验证推荐的操作，在另一组照片上却会漏掉更多目标。

回到 Zhou 等 [P73，图 1、2、扩展图 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC10550819/)。ImageNet 自监督初始化后分别用 904,170 张眼底彩照、736,442 个 OCT 样本继续掩码预训练，再按任务加标签微调。论文已对照从零开始的眼科自监督、纯 ImageNet 自监督与监督权重，每项五个随机种子。它没有穷尽后来可选的自然图权重。Hou 等 [P74，图 2、7、10、11](https://pmc.ncbi.nlm.nih.gov/articles/PMC12548085/) 沿用微调路线，和 P73 共享 Zhou 等作者、若干数据及代码来源。Glaucoma Fundus 内测 DINOv2-B/S 的 AUROC 为 0.958，RETFound 0.940。换到 PAPILA，正文对补图 S6A、补表 S5 的说明给出 DINOv2-L 0.625、RETFound 0.558。**两处领先的模型尺寸不同**，不能把 0.958 与 0.625 当作同一权重的内外测差值。两套标签定义也异。MEH-AlzEye 三年心衰预测则是 RETFound 0.796、DINOv2-B 0.771。缺血性卒中中最小校准误差 ECE 来自 DINOv2-B（0.024）。论文以 100 次 bootstrap 的标准差再除以 √100 构造标准误，区间不可当独立患者外推误差，亦非百次训练。名次随用途改变，尚未定位“眼科细微知识”的机制。

**最能改变操作的是另一团队的两张表。** Bolo 等 [P75，表 2、3，Algorithm Development](https://pmc.ncbi.nlm.nih.gov/articles/PMC12809483/) 用 8,996 张训练、3,002 张验证，分别训练和测试裁剪与全图版本，裁剪含模板匹配、分类器选区和人工复核。LAC DHS 内测 500 人 1,000 图，与开发集按人分开。USC 外测 203 人 300 图。训练把人级结论传给双眼，内测由专科组按眼重判。外部病例和对照另有选择条件。目标是按杯盘比等定义的可转诊标签，不能等同于确诊或进展。

| 表 2 / 表 3 同列 | 内测 AUROC [95% CI] | 外测 AUROC [95% CI] | 特异度 95% 时的敏感度，内 / 外 |
| --- | --- | --- | --- |
| RETFound 裁剪 | .911 [.892,.930] | .797 [.746,.848] | .614 / .193 |
| RETFound 全图 | .889 [.868,.909] | .886 [.849,.924] | .412 / .460 |
| VGG-19 裁剪 | .924 [.907,.940] | .767 [.712,.822] | .614 / .453 |
| VGG-19 全图 | .898 [.879,.917] | .634 [.571,.697] | .520 / .153 |

同一底座，裁剪的敏感度差从 (.614−.412)×100＝+20.2 个百分点变成 (.193−.460)×100＝−26.7 个百分点。VGG-19 方向却没反转，外测裁剪后 .453 与 .460 很近。这里是在各测试 ROC 上取定特异度，没有验证一个部署阈值。两种模型都关注视盘的显著图无法预测反转。表 2 和摘要对最佳阈值下敏感度与特异度的数值顺序不一致，故选固定特异度行。图 2 的小样本优势不能覆盖全样本内测，裁剪两模型的 AUROC 比较 p＝.07 不证明等效。

**三项判断。** 问题有直接支持，固定误报比例时敏感度反转。裁剪流程的贡献在不同条件存在相反证据。保留周边信息是原因仅有间接支持，视野、相机、病例和标签构成都在变，另有人工裁剪质控。未见同眼逐因素干预或原划分 DINOv3 比较。P74 和 P75 并非同一病种定义下的两次复跑。

#### 体数据少看几片，会漏掉哪一类对象

若病变在中央截面外，只把中央一张交给模型，换再强的单图权重也无法直接看到它。即便病变在中央，周围连续变化还可能改变解释。证明前一句需要在具体漏判对象上找病灶，证明后一句还要排除模型本身的不同。

Judkiewicz 等 [P76，图 4、表 2–4、Methods](https://doi.org/10.1038/s41746-026-02496-7) 独立比较 P73 的 OCT 版、VisionFM、DINOv2 和现成视频模型。先看按 F1 最大化阈值分出的两组黄斑变性病例。单图 DINOv2 真阳性中几乎都能在中央看到异常。单图漏而体积判对的**交集里仍有 57%** 中央可见，其余才位于中央之外。该段未给可核的交集例数，不能把 43% 当全体漏诊率。各模型分别微调，没有同权重遮住周边片的对照，57% 也不能全归为上下文救回。

最强反证在表 3。把同一二维底座逐片提特征后拼接，用注意力探针聚合。它与直接取中片、以及从体积均匀采 16 片含中片、裁到 224² 的视频方案比较时，读出和可见信息都变了。下列为各表标注的五折中位 AUROC，括号为最小至最大，Methods 另称均值，故不与图 2 的精细数值混算。

| 扫描与任务 | DINOv2 中片 | RETFound / VisionFM 中片 | 从头 3D CNN | DINOv2 多片聚合 | V-JEPA 多片 |
| --- | --- | --- | --- | --- | --- |
| CirrusOCT 1,110 扫描、624 人，青光眼性视神经病变 | .87 (.82–.91) | .79 / .88 | .85 | .93 (.92–.95) | .94 (.92–.96) |
| HYMC 798 扫描，同任务 | .74 (.69–.78) | .73 / .76 | .57 | .82 (.74–.87) | .80 (.77–.83) |
| A2A 384，黄斑变性 | .99 | .98 / .98 | .85 | .99 | .99 |

每套数据当地训练、验证选轮数后再训，按患者可用标识分折，GAMMA 缺患者 ID 而用既有划分。五套数据没有组成一次锁权重跨院测试。表 4 在 CirrusOCT 用 8、16、32 片分别 .92、.94、.93。文中报单 A100 单片和体积延迟 .012、.06 秒，预处理是否计入的文字口径不一，不推实际吞吐。作者[代码说明](https://github.com/aim-lab/oct-fm-slices-to-volumes)列出了切片数与聚合模式。补表 1 固定特异度 80% 的结论只核到正文转述，未取出逐中心原值。

**三项判断。** 输入覆盖问题有直接支持，图 4 定位具体漏判对象。多片加聚合在部分数据上有直接支持，视频预训练的必要性存在相反证据。跨片上下文这一独立机制仅有间接支持，尚缺同等预训练和同读出对照。这里帧序对应空间深度，不能类推成心动时序。

#### 提示甲给、乙用，消耗的是谁的时间

Ma 等 [P79，图 3–4、Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC10803759/) 用含 1,570,263 个图像掩码对的资源开发和验证，初始化 SAM-B、冻结提示编码器、更新图像编码器与解码器，训练框从专家标注扰动 0–20 像素生成。CT/MRI 按体、视频按序列分，保障同序列不跨内部划分。外部 T1 右肾上原 SAM 的 Dice 已达 90.1%，高于两种专用基线的 85.3% 和 86.4%。由标注推框不能估计实际交互代价。

Magg 等 [P80，2026 预印本，§3.2–4.4、表 4–5](https://arxiv.org/abs/2603.10541) 固定 49 次骨科 CT 中选定的 404 张轴位起始片，20 位医学生在观察研究中给框、点。先据理想提示筛选模型，再在入选者上换成人给。二维框下 MedicoSAM2D Dice 从 90.74±7.7% 到 86.12±13.6%，SAM2.1 B+ 从 90.60±8.1% 到 87.86±12.8%，前者减 4.62、后者减 2.74 个百分点。MedicoSAM2D 与 P79 的 MedSAM 为不同模型。三维 Med-SAM2 框从 79.56 到 76.80，nnInteractive 组合提示从 75.92 到 75.59，不能把不同提示当同一输入。点、框各平均耗时 4.22、11.37 秒。该文未覆盖从空白体积找起始片到迭代修订结束，公开 TotalSegmentator 子集存在上游接触不明的问题。

Chao 等 [P81，表 1、4，图 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC12144204/) 直接比较 P79。已知心超收缩末及舒张末帧，用真值框，EchoNet-Dynamic 的 7,460 例做适配。分辨率和训练同为 1024²、70 轮时，SAM 与 MedSAM 内测 Dice 分别 0.935±0.031、0.936±0.030，训练约 40、50 小时。Mayo 床旁超声为 0.842±0.056、0.839±0.062。CAMUS 已进入 MedSAM 训练，不能当其全新外测。另取 100 张测试图，两位专家、一位学生各做手描和自己给最小框再修订，辅助用的是 112 版。平均标注时间少 50%，专家少 39.2%、学生少 66.0%，Dice 差异未显著。这个读者实验直接测时间，但没有比较两种初始化对时间的影响。

**三项判断。** 提示来源有直接支持，P80 在入选模型内换人给提示就变分。辅助操作有直接支持，P81 图 3 测到时间差。医学预训练带来该时间收益的机制未测。CT 证据来自学生、心超证据来自三人，均不能外推至实际诊断结果。

#### F 表　哪一步仍然值得比较

| 应用与原表 | 通用底座 | 前代专用底座 | 常规或强专用方法 | 可据此采取的判断 |
| --- | --- | --- | --- | --- |
| 转诊与 OCT，P73–P76 | 自然图和视频权重 | RETFound、VisionFM | VGG-19、3D CNN 分见上表 | 按输入覆盖和外部工作点选用。尚未证明必须另训底座 |
| 胸片短语定位，[P77 表 5](https://www.ecva.net/papers/eccv_2022/papers_ECCV/papers/136960001.pdf#page=12)、[P78 表 6–7](https://doi.org/10.1038/s41467-024-51749-0) | 同输入通用模型未比较 | BioViL 全局训练 CNR 1.027±.02，局部加强 1.142±.04，四种子 | GLoRIA .930±.03。P78 表 6 中 MaCo 对 BioViL 全局版，CNR 1.144 / 1.027，mIoU 25.5% / 26.6% | 区内外对比强不等于阈值后更重合。表 7 在自己系统加相关性加权，mIoU 21.2%→25.5%。未对齐前作局部版 |
| CT、MRI 和心超交互，P79–P81 | SAM、SAM2.1 | MedSAM 等 | P81 表 1 EchoNet 视频 .915，SAM 微调 112 版加框 .911，U-Net 无框 .640 | 见上文，视频输入和框信息不同。内镜息肉 P79 图 3 原 SAM 中位 Dice 91.3%，属静帧结果 |
| 心超稀标注，[P82 表 3](https://openaccess.thecvf.com/content/CVPR2024/papers/Deng_MemSAM_Taming_Segment_Anything_Model_for_Echocardiography_Video_Segmentation_CVPR_2024_paper.pdf#page=7)、[P83 表 1、3](https://openaccess.thecvf.com/content/CVPR2026/papers/Fang_Semi-supervised_Echocardiography_Video_Segmentation_via_Anchor_Semantic_Awareness_and_Continuous_CVPR_2026_paper.pdf#page=6) | 裸 SAM 同接口未比较 | SAMUS 作为 P82 的 SAM 部分，P83 测了 P82 | P83 预训练 ResNet-50 加时序学习，CAMUS-Semi mDice 94.89，对表内 MemSAM 93.26 | P82 自己表 3 去首帧点 93.31→93.17，去记忆提示则至 91.11。此处多帧信息比单点更有鉴别力 |
| MRI 切片，[P84 §2.1–3.2、表 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC13706082/) | ImageNet ResNet50 F1 .9888 | RadImageNet 同架构 .9738 | 从零和 RadiologyNET 同测，强体模型未比较 | 10 配对种子。去掉 9 个缩放后重复的测试切片不等于按人隔离。分类头和归一化使纯权重归因受限 |

**两个容易误读的关系。** P77 新建的 1,153 对 MS-CXR 用胸片加描述短语定位，句子由外部提供，不能直接替代无文本筛查。[P77 §4 数据段](https://www.ecva.net/papers/eccv_2022/papers_ECCV/papers/136960001.pdf#page=9) 只纳入有印象段的正位图，明确为下游样本保留测试集。P78 用所有可配对 MIMIC-CXR v2，而 MS-CXR 源于其中，未核到逐例剔除，零样本定位不能解释为图像绝未见过。[P78 代码](https://github.com/SZUHvern/MaCo/blob/main/Phrase%20Grounding.py)分别记录 iou 与 cnr。P82 和 P83 共享 Wu、Qin，后者直接比较前者、另起骨干。[P82 §4.1](https://openaccess.thecvf.com/content/CVPR2024/papers/Deng_MemSAM_Taming_Segment_Anything_Model_for_Echocardiography_Video_Segmentation_CVPR_2024_paper.pdf#page=4) 的 Semi/Full 区分训练仅用两端或全帧，测试都用完整标注。[P83 §4.1–4.2](https://openaccess.thecvf.com/content/CVPR2026/papers/Fang_Semi-supervised_Echocardiography_Video_Segmentation_via_Anchor_Semantic_Awareness_and_Continuous_CVPR_2026_paper.pdf#page=5) 训练都用两端，测试才分两端或全帧，EchoNet 也改为 7/1/2。两篇都先定位心动端点，P82 还从首帧前景抽点。[测试脚本](https://github.com/dengxl0520/MemSAM/blob/main/test_video.py)有点数开关，随机点不代表人工给点成本。只做文内比较，不拿同名列算代际增幅。

<a id="cross"></a>

## 3. 跨领域比较哪些动机和论证经得起检验

**最有解释力的分界，是出错那一步还能接触到什么信息。** 有些困难源于输入里没有证据，有些证据仍在、读取代价变了，还有些是研究者验收了另一件事。三者可以在同一个任务里同时出现。下面用已发表的干预区分它们。判断是本文依据公开结果所作的比较，论文之间用“相邻”连接时不暗示合作、继承或直接复现。

### 3.1 同一问题，不同解法

#### 要得到可靠的局部结果，谁有理由重训？

一位用户只有全图预训练的权重和第一帧标签，另一位用户要交付一个能被许多未知任务读取的编码器。两人都可能看到局部匹配失败，前者先要知道今天给定的模型能不能用，后者还需要知道模型在训练的哪一步变坏。

| 真实约束 | 值得先读的反事实 | 已有证据把解决办法推进到哪一步 |
|---|---|---|
| 允许多次前向，没有新标签 | [P10 补表4](https://openaccess.thecvf.com/content/CVPR2023/supplemental/Walmer_Teaching_Matters_Investigating_CVPR_2023_supplemental.pdf) 固定 MAE-B/16 第12层，DAVIS J&F .29→.54 | 同一权重改变分块和输入像素就能读出更多。普通输入的数字低估了这个使用条件。若每帧只能前向一次，优势未必可用 |
| 可以控制推理内部激活 | [P22 表5、图4](https://proceedings.neurips.cc/paper_files/paper/2025/file/51bae6441380c4c4cab87f430be89ac2-Paper-Conference.pdf) 固定公开权重，先搬移极端激活，再测单框 | 对这批权重和读出，重新预训练寄存器的必要性已被削弱。目标发现依然不是逐像素分割 |
| 有训练数据，可以改局部约束 | [P06 表4](https://openaccess.thecvf.com/content/CVPR2022/papers/Yun_Patch-Level_Representation_Learning_for_Self-Supervised_Vision_Transformers_CVPR_2022_paper.pdf#page=6) 同样挑四块，从局部改为全图 57.0→47.3 | 空间范围有独立作用，比“加局部目标后涨分”强。强头和长日程能大幅缩小下游优势，尚无同成本对付所有任务的证据 |
| 需要可迁移的新检查点 | [P09 图5–9](https://arxiv.org/html/2508.10104v1#S4) 原训练后段分类与分割分叉，再固定教师时刻改教师分辨率 | 干预训练阶段有直接依据。图9b 中 53.6→55.7 还表明教师可见的细节有价值，不能把 50.3→55.7 全归于回到早期 |
| 可以用其他模型和多次提示 | [P40 表3–5](https://openaccess.thecvf.com/content/ICCV2025/papers/Shi_Harnessing_Vision_Foundation_Models_for_High-Performance_Training-Free_Open_Vocabulary_Segmentation_ICCV_2025_paper.pdf) 先拼再算亲和，[P41 表1](https://openaccess.thecvf.com/content/CVPR2026/papers/Lee_Looking_Beyond_the_Window_Global-Local_Aligned_CLIP_for_Training-free_Open-Vocabulary_CVPR_2026_paper.pdf) 跨窗传播 | 能改变局部描述与可用上下文。前一条借 SAM，后一条在一些配置不用它，缺相同硬件和窗口下的正面比较 |

这几条路线没有一个可相减的总排名。最接近平等竞争的是 [P24 表2 e、f 行和表4](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/11504.pdf)，同一研究同时试有无寄存器以及有无位置分解，两种底座都还能获益。它说明前一项没有耗尽后一项所能利用的信号。尚不能推出两个原因完全独立。更关键的缺口是，[P09 正式补图21](https://openreview.net/attachment?id=2NlGyqNjns&name=supplementary_material#page=2) 用**成品**检查层选择，并没有在原先退化最重的检查点上给按层、按读出搜索的同预算上限。以此认定只能重训，证据仍差一步。

#### 希望学新任务，又不愿丢旧能力，至少有三份验收表

1. **旧接口原样能否继续使用。** [P38 附表11](https://proceedings.iclr.cc/paper_files/paper/2024/file/5a6e712ca15732a17039f428a4816809-Paper-Conference.pdf#page=17) 的 CUB 未见类仍用原有文本接口。随机文本约束把未见类从 33.6 拉回 48.5，原模型是 52.5。实际用户若没有新类标注，剩余的 4.0 点就是还没保住的能力。
2. **另给一些标注，旧信息还能否读出。** [P39 附表5](https://proceedings.mlr.press/v267/huang25ac.html) 允许在五个其他任务上重学线性头，DINOv2 加邻域对齐的平均变化从同为 LP 头起步的 −1.86 到 +0.68。此处的成功与上一条仍有损失完全相容。若看 [P67 图2及扩展图3的正文说明](https://doi.org/10.1038/s41551-025-01516-3)，把整片编码后的块重新交给统一聚合器也只是验证该接口，不能据此裁决整片原生预测。
3. **一次部署能否覆盖多个工作条件。** [P42 图4](https://openaccess.thecvf.com/content/CVPR2024/papers/Ranzinger_AM-RADIO_Agglomerative_Vision_Foundation_Model_Reduce_All_Domains_Into_One_CVPR_2024_paper.pdf) 和 [P43 图2–5、表1](https://openaccess.thecvf.com/content/CVPR2025/papers/Heinrich_RADIOv2.5_Improved_Baselines_for_Agglomerative_Vision_Foundation_Models_CVPR_2025_paper.pdf) 发现同一个学生会随分辨率改变接近的教师。表1 B→C 的 DocVQA 上升而 SAM COCO 下降，平均起来会漏掉验收失败。[P44 表1、3](https://proceedings.neurips.cc/paper_files/paper/2023/file/1644c9af28ab7916874f6fd6228a9bcf-Paper-Conference.pdf) 的单权重部署则要先付多次任务微调的费用，联合训练仍更强。尚无在相同标注、教师和推理预算下三条路线的总对决。

**三份验收表与成本相连。** [P46 表1](https://openaccess.thecvf.com/content/CVPR2025/papers/Kim_Faster_Parameter-Efficient_Tuning_with_Token_Redundancy_Reduction_CVPR_2025_paper.pdf) 证明少存参数不保证少做前向，[P36 表6、8及附表15](https://arxiv.org/pdf/2510.04547#page=25) 证明能加速的量化和能恢复精度的干预分属不同开关，[P19 表1、7](https://proceedings.neurips.cc/paper_files/paper/2025/file/30ef7106aa507365d26fa42c5b7143c3-Paper-Conference.pdf) 证明能少花训练卡天也未必降低最终所需的峰值显存。它们改变的是保存多少份模型、买什么显存的卡、能否按时返回结果三个不同决定。不能用一个“高效”概括。

### 3.2 相似症状，不同原因

#### 图块有亮点，究竟是哪一种量失常？

| 假如解释成立，应观察到什么 | 最有区分力的原始对照 | 证据留下的边界 |
|---|---|---|
| 少数强激活改变注意力去向 | [P22 图4](https://proceedings.neurips.cc/paper_files/paper/2025/file/51bae6441380c4c4cab87f430be89ac2-Paper-Conference.pdf) 搬到另一位置，峰值也过去。[P21 附图14](https://proceedings.iclr.cc/paper_files/paper/2024/file/0b408293619f725fd30162af057e531a-Paper-Conference.pdf) 换看 value 时斑点可以弱很多 | 支持局部干预控制峰值，尚未证明网络选择这块背景的目的 |
| 固定坐标本身带来重复图案 | [P24 图2–3、表1](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/11504.pdf) 去掉图像内容仍有图案，换画面后图案相对坐标稳定 | 支持位置参与，不能因此移除所有位置依赖。定位本来就需要坐标 |
| 少量数值迫使普通 token 共用不合适的量化范围 | [P36 附表15](https://arxiv.org/pdf/2510.04547#page=25) 保留极端位置，改为单独量化，DINOv2 19.20→76.58 | 极值造成低精度损失有直接证据，不能推断全精度下会损害相同图像 |
| 全局语义在背景扩散，范数正常也可能定位差 | [P23 表1–2](https://openaccess.thecvf.com/content/CVPR2026/papers/Shi_Vision_Transformers_Need_More_Than_Registers_CVPR_2026_paper.pdf) 无高范数仍有框外峰值，缩小窗口会提高框内命中却损分类 | 支持两项性能可以分开，感受野、优化难度和框分布的贡献未拆清 |

这里有一条明确的反驳链。若“删掉有用的图像内容”足以解释将寄存器置零后的巨大损失，那从其他图换来错误内容也应受损。[P25 表1、附表5](https://arxiv.org/html/2604.14433v1) 用跨图置换和匹配统计量的噪声都几乎复原。该结果削弱了**图像特定内容不可替代**的解释，并未检验完整训练中能否没有这个位置。再把它与 [P21 表3](https://proceedings.iclr.cc/paper_files/paper/2024/file/0b408293619f725fd30162af057e531a-Paper-Conference.pdf) 对读，能同时接受“训练时留位置有用”和“已经训好的位置未必存着每幅图不可替代的内容”。对部分模型通过测试时修改就能恢复定位，才是 [P22 表5](https://proceedings.neurips.cc/paper_files/paper/2025/file/51bae6441380c4c4cab87f430be89ac2-Paper-Conference.pdf) 对训练必要性的直接挑战。三篇强标题没有在同一个实验上给出三个互斥答案。

#### 加了更多上下文，怎么还会掉分？

[P40 表1](https://openaccess.thecvf.com/content/ICCV2025/papers/Shi_Harnessing_Vision_Foundation_Models_for_High-Performance_Training-Free_Open_Vocabulary_Segmentation_ICCV_2025_paper.pdf) 加像素却把同一对象拆到更多窗口，[P48 表A3–A5](https://arxiv.org/pdf/2412.04204) 加雷达却要融合另一种时间序列，[P76 图4、表3](https://pmc.ncbi.nlm.nih.gov/articles/PMC13076996/) 加切片则可能第一次把病灶放进输入。第一项有先拼后算的对照，第二项有同一光学输入只改时间聚合的对照，第三项由读者查看中央是否可见。只有第三项直接检查了**错误对象上原输入有没有证据**。即便在那里，体积方案救回的子集中仍有 57% 的中央切片可见异常，覆盖不能独自解释全部改善。

对照 [P57 表1、图7、9](https://aclanthology.org/2024.tacl-1.9.pdf) 更清楚。键值对序列中答案早已出现，挪动它在上下文中的位置就改变正确率，重复给查询可让简单提取恢复。多文档问答没有同样恢复。它能反驳“给过信息就必能用上”，不能解释雷达配准、跨切片形态或跨窗视觉错误的物理成因。

#### 特征变化小，也可能损害任务表现

[P37 §4](https://openreview.net/pdf?id=UYneFzXSJWh) 和 [P38 图11–12、附表4](https://proceedings.iclr.cc/paper_files/paper/2024/file/5a6e712ca15732a17039f428a4816809-Paper-Conference.pdf#page=17) 在更新前后看特征距离，[P69 图8](https://doi.org/10.1007/s10278-026-02354-8) 在同一组织变倍率后看整个表征空间的对齐。两边都有更接近却没有更好决策的反例。两者最值得借用的是**再测那一次具体决策**。位移可以集中在不影响类别排序的方向，这是可能解释，原表未直接分解判别方向，不能把它写成共同机制。[P78 表6](https://doi.org/10.1038/s41467-024-51749-0) 还提供更贴近输出端的独立例子，区内外对比升高而阈值后重叠下降，连更接近答案的代理也可能误导。

### 3.3 已有领域模型以后，哪些理由还成立？

为避免事后倒推，下表左侧只写该工作当时实际比较过的候选，右侧写截至检索日能核到的后续或同期反证。没有误差检验的“接近”只描述点估计。所谓领域优势，至少要说出**对谁、提供相同什么输入、在多少标签下、留出什么对象**。

| 场景 | 当时已经面对的强对手 | 后来或同期能推翻什么 | 今天仍值得追问的部分 |
|---|---|---|---|
| 地球观测 | [P47 表3–4](https://proceedings.neurips.cc/paper_files/paper/2023/file/11822e84689e631615199db3b75cd0e4-Paper-Conference.pdf) 已测 SatMAE，同为光学有小幅差距，联合输入另算 | [P59 表2](https://proceedings.iclr.cc/paper_files/paper/2025/file/ffa1301939cc707d6e986e6c4124340b-Paper-Conference.pdf) 调好的监督流程接近多种专用模型。[P58 表VIII–X](https://arxiv.org/abs/2611.08003) 全标注通用 DINOv3-L 综合点估计略高于 SkySense，少标签时次序相反 | [P48 表A3–A5](https://arxiv.org/pdf/2412.04204) 真测过 CROMA、S12-DINO、普通 ViT。观测日期、融合与稀标注仍改变决定。P58 是近期预印，不能据综合值宣布全任务追平 |
| 机器人与工业 | [P51 表2](https://proceedings.neurips.cc/paper_files/paper/2023/file/022ca1bed6b574b962c48a2856eb207b-Paper-Conference.pdf) 明测 R3M，[P55 补图13](https://openaccess.thecvf.com/content/WACV2025/supplemental/Damm_AnomalyDINO_Boosting_Patch-Based_WACV_2025_supplemental.pdf) 的底座是通用 DINOv2，后者没有重训工业底座 | [P52 图3–4](https://pvrs-sim2real.github.io/assets/2310.02219.pdf) 限定何时仿真可选实机模型。[P60 图3–4](https://proceedings.neurips.cc/paper_files/paper/2024/file/39b1126cdba0a37986fa14f568471ae8-Paper-Conference.pdf) 从头学在可交互环境胜出。[P56 补表7、11](https://openaccess.thecvf.com/content/CVPR2026/supplemental/Lendering_SubspaceAD_Training-Free_Few-Shot_CVPR_2026_supplemental.pdf) 新权重在 VisA 未胜，晶体管方向反例则在原权重上测得 | 前两篇团队交叠。工业后作直接测前代系统，仍共享工件与测试图。缺真实生产报警分母 |
| 显微表型 | [P63 表4](https://pmc.ncbi.nlm.nih.gov/articles/PMC12826486/) 已把 CP-CNN、OpenPhenom、SubCell 放在同一批读出下 | [P64 表1](https://pmc.ncbi.nlm.nih.gov/articles/PMC13736651/) 同时包含传统特征和多种新预训练，校正后的传统特征超过表内 MAE-B/16，DINO 与 DINOv2 的次序依重复组改变。用 DINOv2 配方另训与直接拿自然图权重是两件事 | 证实应对齐板、孔和独立来源。没有证实同一操作也会保住异物同靶检索。[P72 表2–3](https://openaccess.thecvf.com/content/CVPR2026/papers/Chen_Intervention-Aware_Multiscale_Representation_Learning_from_Imaging_Phenomics_and_Perturbation_Transcriptomics_CVPR_2026_paper.pdf) 恰有相反移动 |
| 组织病理 | [P66 正文引补表23、31–32](https://pmc.ncbi.nlm.nih.gov/articles/PMC11403354/) 已比较强领域权重，[P67 图2](https://doi.org/10.1038/s41551-025-01516-3) 系统复测多种已发布模型 | [P68 表2、4](https://pmc.ncbi.nlm.nih.gov/articles/PMC13507134/) 通用模型在部分任务可领先。[P69 图8](https://doi.org/10.1007/s10278-026-02354-8) 同片转倍率仍见明显版本差异 | P68 队列内患者隔离与 P67 训练后换队列不同。前者没有推翻后者。[P71 表2、4](https://openaccess.thecvf.com/content/CVPR2026/papers/Mantes_MuViT_Multi-Resolution_Vision_Transformers_for_Learning_Across_Scales_in_Microscopy_CVPR_2026_paper.pdf) 的合成对齐与鼠肾任务没直接测上述人类切片权重 |
| 眼底与 OCT | [P73 图2](https://pmc.ncbi.nlm.nih.gov/articles/PMC10550819/) 已含多种 ImageNet 初始化及本域从零自监督 | [P74 图2、7、10](https://pmc.ncbi.nlm.nih.gov/articles/PMC12548085/) 通用模型若干检测任务领先，心衰预测相反。[P75 表3](https://pmc.ncbi.nlm.nih.gov/articles/PMC12809483/) 裁剪 VGG 与全图 RETFound 在特定工作点接近。[P76 表3](https://pmc.ncbi.nlm.nih.gov/articles/PMC13076996/) 多片二维聚合可超过视频模型 | 能实证的是中心、可见范围和操作选择。未证明特定疾病知识靠什么预训练目标获得，也没测实际转诊改善 |
| 语言辅助与人机交互 | [P78 表6](https://doi.org/10.1038/s41467-024-51749-0) 比较了前代全局版，未纳入 [P77 表5](https://www.ecva.net/papers/eccv_2022/papers_ECCV/papers/136960001.pdf#page=12) 更强的局部版。[P81 表1、4](https://pmc.ncbi.nlm.nih.gov/articles/PMC12144204/) 直接比较了 SAM、MedSAM 和专用系统 | 心超中同分辨率、同适配轮数的通用与专用结果很近。[P83 §4.1、表1](https://openaccess.thecvf.com/content/CVPR2026/papers/Fang_Semi-supervised_Echocardiography_Video_Segmentation_via_Anchor_Semantic_Awareness_and_Continuous_CVPR_2026_paper.pdf#page=6) 比较了 P82，改变了测试定义 | 应分开胸片的外给短语、超声的端点和交互框。[P33 表1](https://ojs.aaai.org/index.php/AAAI/article/download/37757/41719) 测通用系列，[P80 表4](https://arxiv.org/abs/2603.10541) 才在 CT 比医学版本，二者均不能代替完整读者流程 |

**哪个结论最坚实？** 已有专用模型之后，外部研究者最容易独立确认的是原来被概括成一个数字的任务，实际包含了几种不同决策。[P64 表1](https://pmc.ncbi.nlm.nih.gov/articles/PMC13736651/) 两重复组把跨批找同一化合物的 mAP 从 3.03 做到 13.72，大部分可见改善在固定权重后出现。不能把 10.69 和 1.67 两个差值直接分成“百分之多少来自训练”，因为基线、顺序及交互效应不同。这个例子同时保留了一个正面结果，跨批采样在有、无后处理两列的均值都更好。因此，廉价处理可以先做，又不抹去采样选择的价值。

**什么情况下还缺决定性证据？** [P69 图8](https://doi.org/10.1007/s10278-026-02354-8) 真正测了前代与新代的表现，却缺同样本同优化只换倍率配方。[P81 图3](https://pmc.ncbi.nlm.nih.gov/articles/PMC12144204/) 真正测了人省多少时间，却没随机比较两种初始化能各省多少。[P58 §VIII](https://arxiv.org/abs/2611.08003) 真正测了继续预训练后的新任务，却没有等步数继续看普通图的对手。三种缺口分别阻止把收益归给配方、专用权重和领域数据。这些结论的实用价值依旧存在。

### 3.4 哪些研究手法值得借鉴？

#### 让两种解释预测不同的错误

**把“应当不变”和“此时必须变”成对地放回任务。** [P29 图2、表1](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/02149.pdf#page=8) 的对象是同一张图和描述，操作是改动措辞。若模型真能分辨关系，两句真话都应赢。若模型只是讨厌改写，错句就可能夹在两句真话之间。DAC-LLM 的夹入率 40.1%，原 CLIP 23.2%。这一列比加题后总分下降更有用，因为总分还受多一道要求、随机基线改变影响。[P30 表3](https://proceedings.neurips.cc/paper_files/paper/2024/file/b8b93c48f5bfa385d071342089d70422-Paper-Datasets_and_Benchmarks_Track.pdf) 进一步换检索方向，展示“赢过这句假话”并不保证反向也成功。[P31 表3](https://arxiv.org/pdf/2610.40124) 则把人工对手换成其他模型实际召回的错项，结果依库和裁判而变。

[P55 补图11、13](https://openaccess.thecvf.com/content/WACV2025/supplemental/Damm_AnomalyDINO_Boosting_Patch-Based_WACV_2025_supplemental.pdf) 和 [P56 补表5、11](https://openaccess.thecvf.com/content/CVPR2026/supplemental/Lendering_SubspaceAD_Training-Free_Few-Shot_CVPR_2026_supplemental.pdf) 提供相邻领域的实证。旋转本身没有固定的好坏，关键是这类工件转向后是否仍合格。前一篇从同一错位品开关旋转，后一篇把反例扩成单类五次抽样的总体差。它比 [P13 表5](https://proceedings.neurips.cc/paper/2021/file/e8855b3528cb03d1def9803220bd3cb9-Paper.pdf#page=7) 仅说明低权重裁剪在特征上易被认出，更接近直接检查语义。**不可类推处**在于图文真伪需核对文本与图像，工业方向是否违规由装配规范决定。若对象本来可自由转动，取消旋转也会伤害识别。

#### 在同一批对象上换一件事，再用另一类任务检查副作用

[P12 附录J表5](https://openreview.net/pdf?id=04K3PMtMckp#page=24) 固定 iNat18 的评测，换预训练来源，原型占用先验的方向翻转。说明仅根据目标集长尾就选先验理由不足。[P08 表3](https://arxiv.org/pdf/2304.07193#page=8) 在同一配方去掉一个训练项，同时读分割和检索，显示两项收益方向可以分开。[P72 表2、3](https://openaccess.thecvf.com/content/CVPR2026/papers/Chen_Intervention-Aware_Multiscale_Representation_Learning_from_Imaging_Phenomics_and_Perturbation_Transcriptomics_CVPR_2026_paper.pdf) 则在同一药物成像任务族里，看到干预识别和药靶检索反向。共同可借用的判断是，**同一操作的受益者和受损者要各有一列**。这三篇没有共同的类别定义，不能拿药靶检索来验证聚类的理论。

更严格的对象控制见 [P69 图8](https://doi.org/10.1007/s10278-026-02354-8) 与 [P33 图3、表1](https://ojs.aaai.org/index.php/AAAI/article/download/37757/41719)。前者以患者和同一组织中心为锚，后者以指定对象和图为锚。它们分别削弱了“只是换了人群”和“不同人找了不同目标”的解释。同时要保留反驳的分寸。固定中心并未固定物理视野，指定了对象也省去了自己搜索目标的难度。[P75 表2、3](https://pmc.ncbi.nlm.nih.gov/articles/PMC12809483/) 只在各中心内部比较流程，没有同眼同相机重新采集，因而最适合证明选择会反转，不适合证明周边组织是唯一原因。

#### 给消融一个同样有破坏力、却不包含所声称机制的对手

| 被检验的解释 | 原作者或后作实际加了什么比较 | 排除到哪里 |
|---|---|---|
| 只有正确的局部对应才能让检测更好 | [P14 表5](https://openaccess.thecvf.com/content/CVPR2021/papers/Wang_Dense_Contrastive_Learning_for_Self-Supervised_Visual_Pre-Training_CVPR_2021_paper.pdf#page=6) 原基线 54.7、随机匹配 56.0、正常匹配 56.7 AP | 随机也有效，限制了正确匹配能独占的改进 |
| 每张图的寄存器内容不可少 | [P25 表1](https://arxiv.org/html/2604.14433v1) 置零对照跨图互换和同统计量噪声 | 替换结果相差很大，原始置零过强。后层可能重建，位置本身仍在 |
| 学到的匹配是主要加速来源 | [P46 表3](https://openaccess.thecvf.com/content/CVPR2025/papers/Kim_Faster_Parameter-Efficient_Tuning_with_Token_Redundancy_Reduction_CVPR_2025_paper.pdf) 在同一层合并同样多位置，简单匹配和学习版几乎同速 | 能把提速和减少精度损失拆开，不能证明两者精度等效 |
| 双尺度只要给更多像素即可 | [P71 表2、4](https://openaccess.thecvf.com/content/CVPR2026/papers/Mantes_MuViT_Multi-Resolution_Vision_Transformers_for_Learning_Across_Scales_in_Microscopy_CVPR_2026_paper.pdf) 合成任务给同样两幅图，换错坐标就失效 | 支持对应关系在构造任务中有作用。真实组织缺错位行，机制不能直接移植 |

#### 先问结论针对的是哪一群错误

[P76 图4](https://pmc.ncbi.nlm.nih.gov/articles/PMC13076996/) 逐例审核的是“单图错而多片对”的交集。[P21 §2.1](https://proceedings.iclr.cc/paper_files/paper/2024/file/0b408293619f725fd30162af057e531a-Paper-Conference.pdf) 报告异常 token 占比。[P33 §3](https://ojs.aaai.org/index.php/AAAI/article/download/37757/41719) 在每张指定图收集 50 个框。三个分母依次是被救回的病例、局部向量、同图重复测量，任何一个都不能代表全体用户出错的比例。[P52 图3](https://pvrs-sim2real.github.io/assets/2310.02219.pdf) 又增加一层难度，相关的是模型与任务的配对成绩，某个模拟环境能预测选模次序并不意味着策略可直接在实机成功。这类限定决定了能否从诊断走向需求估计。

### 3.5 还有一种成果，改变的是谁能提出问题

**一次意外成功会创造后续研究所需的测量工具。** [P05 图1](https://openaccess.thecvf.com/content/ICCV2021/papers/Caron_Emerging_Properties_in_Self-Supervised_Vision_Transformers_ICCV_2021_paper.pdf) 使“没有密集监督，图块还能透露什么”成为可查的问题。[P20 §3、表1](https://www.bmva-archive.org.uk/bmvc/2021/assets/papers/1339.pdf) 把图块变成单框，使几年后的人能用同一任务追查异常。[P77 §4、表5](https://www.ecva.net/papers/eccv_2022/papers_ECCV/papers/136960001.pdf#page=12) 给胸片短语和定位框提供配对测量，后来 [P78 表6](https://doi.org/10.1038/s41467-024-51749-0) 才能在这套测量里看到区域对比和实际交叠背离。[P15 §3.2](https://proceedings.neurips.cc/paper_files/paper/2023/file/56332d41d55ad7ad8024aac625881be7-Paper-Datasets_and_Benchmarks.pdf#page=7) 公开候选池与训练约束，[P16 图2](https://openaccess.thecvf.com/content/CVPR2024/papers/Goyal_Scaling_Laws_for_Data_Filtering--_Data_Curation_cannot_be_Compute_CVPR_2024_paper.pdf#page=2) 才能固定池而放宽采样预算。前作交付了一个后人能独立否定其广义结论的环境。这部分贡献无法从新模型的最终涨幅读出。

还有一种少见的明确证据涉及**作者怎样发现问题**。[P43 §2.2](https://openaccess.thecvf.com/content/CVPR2025/papers/Heinrich_RADIOv2.5_Improved_Baselines_for_Agglomerative_Vision_Foundation_Models_CVPR_2025_paper.pdf) 主动交代高分辨率基准先变差，随后检查学生与各教师的关系。这比读者事后沿图号编出的“发现时间线”可靠。其余案例可以复原公开论证，无法从排版顺序推断作者当时先有灵感还是先有失败。

#### 末尾核对框　两篇血液学论文的关系

> **结论为背景引用，共享一个评测数据集名。** Ye 等 [P86 第2页](https://papers.miccai.org/miccai-2026/paper/0787_paper.pdf#page=2)称前者较少探索单克隆浆细胞细分，[文献7](https://link.springer.com/chapter/10.1007/978-3-032-38098-2_59)确为 P85。表1–3没有 DinoBloom 行，未见权重继承、把它当教师或同条件击败它的证据。
>
> **Koch 等 P85（MICCAI 2024）**　[图1、§3、表1–3](https://papers.miccai.org/miccai-2024/paper/3584_paper.pdf#page=4) 用已预训练的 DINOv2 S/B/L/G 继续自监督训练，去掉全局与局部裁剪间的损失。对手含 ResNet50、原 DINOv2、CTransPath、Phikon。Acevedo 留出于表征训练，仍用 kNN 或带标签线性探针做单细胞分类。B 版线性加权 F1 为 90.7，原 B 为 87.8。另有 BMC 细胞分类及患者划分的 AML Hehr 多实例分型，后者不能记到单细胞外测名下。
>
> **P86（MICCAI 2026，9月25日上线）**　[§2.1–2.2、§3.1、表1–3](https://papers.miccai.org/miccai-2026/paper/0787_paper.pdf#page=4) 冻结 DINOv3 ViT-B，训练空间适配、频率选择哈希注意力与分类端。6,961 张裁出的单细胞做六分类，表1对 InceptionNeXt、RMT、LSNet、MedMamba、Swin-UMamba、DINOv3。表2无模块/只加空间/只加频域/两者 F1 为 82.13/86.31/85.87/87.13，可训练量 0.65/1.81/10.04/11.23M。论文说不能按患者追踪，代码按图像类别分层五折。外部 Acevedo 八分类**全体重训**，训练/验证/测试 3∶1∶1。表3 原 DINOv3 与完整模型 F1 为 93.51、94.91，重算差 **1.40** 个百分点，§3.5 的 1.96 与表不符。未测患者诊断，不能与 P85 跨表排序。
>
> [训练脚本 255–292 行](https://github.com/yzygit1230/SF-DINO/blob/main/train_5fold.py#L255-L292)虽传入 `pretrained=False`，[模型 86–93 行](https://github.com/yzygit1230/SF-DINO/blob/main/model/SFDINO.py#L86-L93)仍调用 [vit_base 346–367 行](https://github.com/yzygit1230/SF-DINO/blob/main/model/dinov3/models/vision_transformer.py#L346-L367)，其内部直接读本地 DINOv3-B/16 文件并按键合并，再冻结骨干。不能仅看布尔值判定从零训练。当前脚本用 AdamW，论文 §3.1 写 Adam，未取得当次权重哈希与实际运行配置。

<a id="read"></a>

## 4. 下一次打开论文，先看哪里

如果组会只够读三组，按下面前三项读。它们分别回答为什么值得做、操作到底改了什么、何时应撤回过强解释。后一栏的“再读”包括真实反驳和只补上一项缺测的相邻研究，两者在文字中区分。

| 顺序 | 先打开，比较哪两处 | 能回答什么 | 再读哪一处，怎样限制它 |
|---|---|---|---|
| 1　**动机证据最强** | [P29 图2、表1–2](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/02149.pdf#page=8)。看 CLIP-B/32 与 DAC-LLM 的 REPLACE 原题、加题和错句夹入列 | 同一批图的高分能否保证正确改写被接受？看完再决定值不值得继续造错句 | [P30 表3](https://proceedings.neurips.cc/paper_files/paper/2024/file/b8b93c48f5bfa385d071342089d70422-Paper-Datasets_and_Benchmarks_Track.pdf) 查双向都对的 Group，[P31 表3](https://arxiv.org/pdf/2610.40124) 查 Other 而非 Self，换候选来源仍会变 |
| 2　**操作归因最清楚** | [P36 附表15、表8](https://arxiv.org/pdf/2510.04547#page=25)。先保留极值 token只分开量化，再读两代 SigLIP 的两个单项 | 能否把共享数值范围造成的损失与前缀的必要性分开？ | 回到同篇表2 PTQ4ViT 的 6 位和 8 位，强基线收掉部分动机。[P22 图4](https://proceedings.neurips.cc/paper_files/paper/2025/file/51bae6441380c4c4cab87f430be89ac2-Paper-Conference.pdf) 提供全精度下的相邻干预，独立同位宽复评尚缺 |
| 3　**负结果最有启发** | [P37 表1–2](https://openreview.net/pdf?id=UYneFzXSJWh) 看 Living-17 与 Entity-30，再开 [P38 附表4b、图11–12](https://proceedings.iclr.cc/paper_files/paper/2024/file/5a6e712ca15732a17039f428a4816809-Paper-Conference.pdf#page=17) 比全零、线性和文本头 | 先训头能否普遍降低偏移损失？特征位移能否代替旧能力测试？ | [P45 表2](https://arxiv.org/pdf/2605.29380) 方向再变，读附录 E.3 后保留日程歧义。[P39 附表5](https://proceedings.mlr.press/v267/huang25ac.html) 用重训探针补另一种遗忘 |
| 4 | [P01 图9](https://openaccess.thecvf.com/content/CVPR2022/papers/He_Masked_Autoencoders_Are_Scalable_Vision_Learners_CVPR_2022_paper.pdf#page=7) 横移一格，再查 [编码器和解码器函数][a-maecode] 对占位符的处理 | 为何更新一层就能改变排序，为什么训练时间真能省 | [P18 图2、5](https://link.springer.com/article/10.1007/s11263-025-02402-w) 给架构反例，[P10 补表4](https://openaccess.thecvf.com/content/CVPR2023/supplemental/Walmer_Teaching_Matters_Investigating_CVPR_2023_supplemental.pdf) 冻结条件也能改变读出 |
| 5 | [P21 表3、附图14](https://proceedings.iclr.cc/paper_files/paper/2024/file/0b408293619f725fd30162af057e531a-Paper-Conference.pdf) 对 DINOv2 和 OpenCLIP，再查 [P22 表5](https://proceedings.neurips.cc/paper_files/paper/2025/file/51bae6441380c4c4cab87f430be89ac2-Paper-Conference.pdf) 未训练和训练行 | 哪一项定位损失值得处理，是否真需再训练 | [P23 表1](https://openaccess.thecvf.com/content/CVPR2026/papers/Shi_Vision_Transformers_Need_More_Than_Registers_CVPR_2026_paper.pdf) 查另一指标，[P24 表2 e/f](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/11504.pdf) 查可叠加的处理，[P25 表1](https://arxiv.org/html/2604.14433v1) 查置零与跨图替换 |
| 6 | [P09 图5、9b](https://arxiv.org/html/2508.10104v1#S4) 先看哪条曲线先掉，再看教师时刻固定与尺寸固定两个方向 | 能否把训练后期的问题和特定修复的理由分开 | [P09 正式补图20–21](https://openreview.net/attachment?id=2NlGyqNjns&name=supplementary_material#page=2) 削弱范数解释，[P06 补表1](https://openaccess.thecvf.com/content/CVPR2022/supplemental/Yun_Patch-Level_Representation_Learning_CVPR_2022_supplemental.pdf) 提醒强头会收缩优势。无等规模独立重训 |
| 7 | [P15 表3](https://proceedings.neurips.cc/paper_files/paper/2023/file/56332d41d55ad7ad8024aac625881be7-Paper-Datasets_and_Benchmarks.pdf#page=7) 区分子集大小和累计采样，[P16 图2](https://openaccess.thecvf.com/content/CVPR2024/papers/Goyal_Scaling_Laws_for_Data_Filtering--_Data_Curation_cannot_be_Compute_CVPR_2024_paper.pdf#page=2) 沿横轴找全池反超点 | 数据筛选结果能否跨算力预算复用 | [P08 表2](https://arxiv.org/pdf/2304.07193#page=8) 看等量数据在 iNat 与 ADE 的相反方向，[P64 表1](https://pmc.ncbi.nlm.nih.gov/articles/PMC13736651/) 查另一领域中覆盖与张数的分离 |
| 8 | [P11 的 distributed_sinkhorn][a-swavcode] 与 [P12 附录J表5](https://openreview.net/pdf?id=04K3PMtMckp#page=24)。固定 iNat18 下游，换预训练集 | 改聚类占用率究竟在帮助谁 | [P13 表3、5](https://proceedings.neurips.cc/paper/2021/file/e8855b3528cb03d1def9803220bd3cb9-Paper.pdf#page=7) 换的是视图权重，提示还有另一条解释，未独立复跑幂律边际 |
| 9 | [P55 补图13](https://openaccess.thecvf.com/content/WACV2025/supplemental/Damm_AnomalyDINO_Boosting_Patch-Based_WACV_2025_supplemental.pdf) 对同一错位部件，[P56 补表5、11](https://openaccess.thecvf.com/content/CVPR2026/supplemental/Lendering_SubspaceAD_Training-Free_Few-Shot_CVPR_2026_supplemental.pdf) 只比单参照晶体管 | 一张图的异常能否扩展为可重复的类别损失 | 回到 P55 补图11 看螺丝相反方向，再查 P56 补表7 的新权重，未测固定阈值漏报 |
| 10 | [P48 附表A3–A5](https://arxiv.org/pdf/2412.04204) 固定光学换时间融合，再固定融合加雷达 | 多一个传感器和更会使用已有传感器，谁贡献更大 | [P59 表2、18](https://proceedings.iclr.cc/paper_files/paper/2025/file/ffa1301939cc707d6e986e6c4124340b-Paper-Conference.pdf) 补调好的监督系统，[P58 表VIII–X](https://arxiv.org/abs/2611.08003) 补少标签新权重。任务不同 |
| 11 | [P64 表1、图2](https://pmc.ncbi.nlm.nih.gov/articles/PMC13736651/) 先看同一行后处理，再看跨批采样，最后换成同靶不同化合物 | 复现性提高时，药物关联能否一起改善 | [P62 图5–6](https://pmc.ncbi.nlm.nih.gov/articles/PMC11297288/) 查多实验室，[P72 表2–3](https://openaccess.thecvf.com/content/CVPR2026/papers/Chen_Intervention-Aware_Multiscale_Representation_Learning_from_Imaging_Phenomics_and_Perturbation_Transcriptomics_CVPR_2026_paper.pdf) 查识别和关联反向 |
| 12 | [P69 图8](https://doi.org/10.1007/s10278-026-02354-8) 固定切片，看 Virchow 两代的对齐与换倍率 BA，再查 [P71 表2、4](https://openaccess.thecvf.com/content/CVPR2026/papers/Mantes_MuViT_Multi-Resolution_Vision_Transformers_for_Learning_Across_Scales_in_Microscopy_CVPR_2026_paper.pdf) 的坐标开关 | 如何把相似度代理与可用分类器分开 | [P67 图2](https://doi.org/10.1038/s41551-025-01516-3) 补外部队列，不能替代同片复测 |
| 13 | [P75 表2、3](https://pmc.ncbi.nlm.nih.gov/articles/PMC12809483/) 只看 95% 特异度行，在两中心各作裁剪减全图，换 VGG 再算一次 | 哪一个操作随中心反转，是否所有模型如此 | [P76 图4、表3](https://pmc.ncbi.nlm.nih.gov/articles/PMC13076996/) 在另一种成像中直接核查原输入是否看得见病灶，未复跑原中心 |
| 14 | [P33 图3、表1](https://ojs.aaai.org/index.php/AAAI/article/download/37757/41719) 看同对象多位画框者，[P80 表4–5](https://arxiv.org/abs/2603.10541) 看真人与理想框 | 何时误把提示上限当作可交付表现 | [P81 图3](https://pmc.ncbi.nlm.nih.gov/articles/PMC12144204/) 追到修改时间，再看 [P65 图6](https://pmc.ncbi.nlm.nih.gov/articles/PMC11903314/) 不同操作者和工作流的取舍 |

<a id="search"></a>

## 5. 查证记录

检索采用有目标的追踪。先用任务、观察量与失败条件找路线，然后用模型、论文题名和指定入口补缺。后引通过题名、方法名、作者、相同表格对象及引用关系追踪，未取得完整引用图。独立团队指本次能核的作者与研究关系。不同团队共享公开权重、测试图和评测程序时，算法检验可属外部评测，样本仍然重复。下表第一列为行名，四个证据列的作用分别是找到既有做法、核对同条件差异、改变一个任务约束、检验更一般的解释。重复编号只占一条题录。

| 专题 | field | protocol | neighbor | general |
|---|---|---|---|---|
| A | P05、P07、P11 目标与分配 | P01、P08、P15–P17、P19 容量、采样与时间 | P03–P04 对应到动作，P14 检测 | P02、P10、P12–P13、P18 先验、代理与反转 |
| B | P20–P21、P26、P32 旧任务与新异常 | P22、P29、P33 固定权重或对象 | P24、P30–P31、P36 分割、检索与量化 | P10、P23、P25、P27 读出、充分性及负对照 |
| C | P42、P43 多教师重训 | P37、P39、P46 头、遗忘与成本 | P40、P41 提示和跨窗 | P38、P45 反向结果，P44 权重干扰 |
| D | P47、P50、P51 专用权重 | P48、P52、P58 传感器、实机与标注预算 | P53、P54、P57 视点、顺序和证据位置 | P49、P55、P56、P59、P60 读出、增强和强基线 |
| E | P63、P66、P72 训练来源 | P64、P67 跨批和外测 | P65、P69、P71 同位置与任务迁移 | P61、P62、P68、P70 验证分组、便宜反例与复扫隔离 |
| F | P73、P77、P79 专用模型及训练边界 | P74、P75、P80、P81 换权重、中心及提示者 | P76、P82–P83 截面到体积及帧到视频 | P78、P84 指标冲突与普通初始化，P74 校准、P75 工作点 |

#### A　预训练

首轮不加模型名，分别查 `self-supervised visual pretraining learning transferable features visual representation learning clustering CVPR ICLR architecture teacher emergent`、`controlled pretraining comparison visual self supervision matched compute data curation vs scaling linear probing vs fine-tuning performance benchmarks vision models`、`dense transfer self supervised image level patch level pixel correspondence localization depth instance retrieval SSL visual representations dense prediction`、`invariance vs equivariance visual representations information preservation self-supervised representation collapse clustering imbalance`。比较路线找到 P17、P18，像素对应找到 P14，泛词先出综述，改用 `"SwAV" "uniform" hidden uniform cluster prior SwAV imbalance self-supervised learning site:openreview.net` 才找到 P12 附录的真正继承。另从多裁剪消融找到 P13 的官方代码复跑。

向后查 P01→P03→P04，回查 P04 表3对单帧的定义。P05 由 P06、P07 的基线和教师说明反查，P08 表1移植 P07，P09 §4又指向 P17。P15 后查 `site:openaccess.thecvf.com DataComp filter CLIP score limitations 2025 2026 equal compute pretrained filtering`，由 P16 §3 反核原池。反查 `SiamMAE re-evaluation comparison DINOv2 frozen features DAVIS DINOv2 simple baseline probe intermediate layers` 找到 P04。另查 `"SwAV" "power-law" prior iNat18 reproduction other approach imbalanced cluster distribution`、`"Gram anchoring" alternative DINOv3 training simpler time EMA snapshots CVPR 2026 site:arxiv.org`，没找到同规模独立复训。BEiT、SimCLR、BYOL、MoCo 的证据取自重跑或对手行，未把每个原始发布稿都精读入库。

近一年以 365 天筛选及年份限定回查 CVF、ICLR/OpenReview、PMLR、NeurIPS、ECVA 等入口。P04 为 CVPR 2026 主会，[TMLR 论文目录](https://jmlr.org/tmlr/papers/)列 P08 为 2024-01、P09 为 2026-05。[NeurIPS 期刊轨道公告](https://blog.neurips.cc/2026/10/15/) 把 P09 列在 JMLR 小标题下第五项，链接仍是同一 OpenReview ID。出版身份依期刊目录与补件确定为 TMLR，未按 JMLR 或主会重复计。ICML、ECCV 最新届检索未在这几条线上确认更贴近的同条件复评。P02 虚拟海报、部分 CVF 详情页及 OpenReview 论坛直连受限，改读正式 PDF 和官方补件。另查 Springer 期刊正文、GitHub 作者仓库，P01、P11 查到训练函数，P06 查到启动命令与权重表。其余仓库仅检查可用性或记录原文链接。所有入选条目均有正文或对应补件选读，未本地运行。未遍历所有后引，无完整检索分母。

#### B　评测与诊断

- 首轮分别用 `failure modes emergent properties self-supervised features dense prediction dissecting feature artifacts visual pretraining transformer CVPR`（P05），`frozen visual representations layer-wise probing pooling readout sensitivity benchmark classification nearest neighbor linear probing vision`（先命中领域比较，追加 `layer selection change ranking "MAE" DINO frozen features dense correspondence benchmark layer readout CVPR best layer comparison` 才定位 P10 补表4），`vision language compositionality benchmark hard negatives image retrieval word order shortcuts text-only evaluation`（P29–P31），`promptable segmentation evaluation confounds annotation ambiguity robustness prompts stability failure negative results benchmark`（P33）。后两路给出了指定清单以外的完整案例。
- 从 P29 表1 回看 P26、P28，向后查 P27 与 P30 的共享测试、P31 的候选池。P35 只核 NeurIPS 专轨摘要。P21 表3反查 BMVA 与作者版 P20，再查 P22 附表13、P23 的 CVF 主文、P24 ECVA 补表 S1–S3。反查 `"Vision Transformers Need Registers" "Denoising" outliers high-norm not harmful downstream tasks DINOv3 registers flaws 2026` 引到 P25，再读 arXiv v1 及 HOW 正式补表。另查 `"test-time registers" "LOST" DINOv3 feature maps updating registers zero-shot ablation 2026` 和 `"BREPS" real users prompt variability Segment Anything user prompts benchmark SAM3`，未核到末四层同搜索或同批用户的独立新版复验。
- 近一年先按 365 天检索视觉评测与捷径，另按年度查 CVF 2026、ICCV 2025、ICLR/ICML/ECCV/NeurIPS 2026。新增 P23、P25、P31、P33，P31 是 10 月预印本。部分虚拟会议页只返回下载目录，未因此认证主会。[AAAI 卷40第10期](https://aaai.org/proceeding/aaai-40-2026/) 对应 Computer Vision VII，结合官方论文首页及卷期核 P33。个别 CVF 与 AAAI 网页直连受限，通过检索命中的该站正式 PDF 阅读。P21、P22、P23、P33 读代码，P24、P29 读补充，P20–P34 均有正文选读。代码按本日公开分支，核查用的文件对象 SHA 前八位依次含 34694244、2ff411d0、9796348b、75748a8e。文末核对单独打开 MICCAI 两篇正式 PDF、Springer 文献表及 P86 三处公开源码（34378c14、fd81c2aa、c5acd8e0）。这些是文件版本标识，均未重跑。

- 从 [ECCV 2026 正式清单](https://eccv.ecva.net/Conferences/2026/AcceptedPapers) 查 `Registers`，以 `"Prefixing Registers" quantization "registers" accuracy baseline counterexample 2026 CLIP DINOv2 smoothing` 反查 P36，未核到同设定独立复跑。核[修订记录](https://arxiv.org/abs/2510.04547)（2025-10-06 v1，2026-07-08 v5）、2026-10-02 正式章与公开稿附表13–17。另以 `site:ijcai.org image retrieval compositionality CLIP hard positives benchmark spatial mismatch 2026`、`site:dl.acm.org "MM '26" "CLIP" compositionality evaluation negatives bias` 和 IEEE 站点加期刊名、DINOv2、outlier、localization 补查，见噪声配对类工作，未核到更贴近同题同权重复评。

#### C　权重复用

初检 `multiple foundation teachers vision distillation feature alignment zero shot image spatial tasks` 引到 P42，再以教师切换追 P43。`vision transfer full fine-tuning beats linear probing out-of-distribution revisiting learning rates` 和 `training free open vocabulary semantic segmentation patch visual-language models attention CVPR` 分别引出头初始化与开放词表分割。`model merging failed model soups negative transfer task arithmetic interference` 结果混杂，补查 NeurIPS 论文集的干扰消融 P44。反向搜 `"LP-FT" "Kumar" out of distribution ID fine tuning counterexample reproducing SGD AdamW CLIP initialization`，沿 P38 附 B.1 回查 P37 附 B.2，按 DINOv2 和 MAE 追到 P39 附表 5。另限 365 天查 LP-FT、SigLIP、DINOv3，查 ICML 2026 目录后回到 P45，CVPR 2026 的跨窗路线补出 P41。没核到 DINOv3 与 P37 的四偏移按头等额调参复跑，P43 未见同日程独立复核。另查 [P37 官方 README](https://github.com/AnanyaKumar/transfer_learning) 的运行示例和结果汇总入口，脚本正文提取受限。指定 ICLR 2022 海报页未能直接加载，改读 [OpenReview 正式 PDF](https://openreview.net/pdf?id=UYneFzXSJWh)。P45 按 PMLR 题录及公开全文复核，正式 PDF 下载未通。P40–P43 部分 CVF 详情页未稳定打开，记录采用正式论文集 PDF。

用 `"fine-tuning" "parameter-efficient" CLIP classification benchmark simple baseline strong parameter efficient transfer linear probing site:proceedings.mlr.press OR site:openaccess.thecvf.com CVPR accuracy VTAB` 补参数效率，读 P46 主文与补表6。再查 `"Faster Parameter-Efficient Tuning with Token Redundancy Reduction" overhead accuracy VTAB speed-up reproduction counter CVPR table 2026 slower`，未核到同卡同批量重测。

#### D　其他非医学领域

初检 `remote sensing foundation models benchmark comparisons resolution generalist multispectral`、`frozen encoder control benchmarking robot visual representations real manipulation generalist`、`3d pretraining benchmark sample efficiency multiview consistency 3d vision pretraining generalists`、`industrial visual anomaly detection few-shot benchmarks unseen normal references`。去模型名搜 `temporal order sensitivity video pretraining shortcut benchmark`、`long context evaluation position key retrieval short context`，再限 CVF 查 VideoMAE 与 V-JEPA 同表得 P54。P47 从光学比较追 SatMAE，再搜 `"CROMA" "PASTIS-R" multimodal optical SAR segmentation radar reversal Fusion 2026`，用 P48 附录拆模态。反向查 ICLR 专用模型与监督基线得 P59，NeurIPS 机器人表征反例得 P60。由 P51 反查 P50、后查 P52，核 [IEEE ICRA 论文集目录](https://www.proceedings.com/content/075/075181webtoc.pdf#page=109) 和[作者公开稿](https://pvrs-sim2real.github.io/assets/2310.02219.pdf)。P48 以[仓库题录及评测勘误](https://github.com/VMarsocci/pangaea-bench)核对公开稿与 2026 卷期，P47 实查 [pretrain_croma.py](https://github.com/antofuller/CROMA/blob/main/pretrain_croma.py) 和 [use_croma.py](https://github.com/antofuller/CROMA/blob/main/use_croma.py)。近 365 天搜 `"AnomalyDINO" Normal references few-shot industrial anomaly segmentation MVTec AD 2 DINOv3 benchmark`，P56 补表 11 反查 P55 补图 13。搜 `"DINOv3" geospatial generalist remote sensing benchmarks Sentinel-2 TerraTorch PANGAEA frozen encoder` 补出 P49、P58。尚缺 P48 更新后全表、地理隔离复核和 P52 的新版同硬件配对。

#### E　细胞显微与病理

初查用 `microscopy foundation models image-based profiling self supervised cell morphology` 和 `computational pathology models whole slide representation independent evaluation benchmark` 找到 P64、P67、P68。以 `image based profiling perturbation retrieval benchmark normalization cross batch Cell Painting` 回溯 P61。`whole slide aggregation multi resolution slide transfer magnification benchmark independent` 找到 P69。`batch effects biological variation overcorrection reproducibility morphological features benchmarking correction` 出现大量其他组学，改搜 `Cell Painting multi laboratory overcorrection benchmark batch correction performance biological signal JUMP CellProfiler` 进入 P62。另从活细胞与亮场、荧光分割比较到 P65，再核[署名勘误](https://pmc.ncbi.nlm.nih.gov/articles/PMC12240812/)。检索 `CTransPath Phikon UNI Virchow CONCH Prov-GigaPath external independent benchmark slide test aggregation mean pooling`，从 P67 对比表反查 P66，补查同标本扫描仪排除规则 P70。

反查 `'Cell-DINO' 'OpenPhenom' CellProfiler LINCS 'Sphering' ablation 2026 retrieval mean average precision no correction` 到 P63。另搜 `'PathScaleBench' Virchow 'DINOv3' WSI external robustness multiscale comparable 71 slide 2026 follow-up` 未找到同片重跑。近一年回查 CVF、MICCAI、PMC、Nature、Springer 与 PubMed，`site:openaccess.thecvf.com/content/CVPR2026 microscopy image-based profiles Batch correction Cell Painting` 找到 P71、P72。P63、P64、P68–P72 在近一年有正式上线或主会论文，P67 较早上线。MICCAI 个别正文访问受限，未据摘要提取数值。P66 先读早稿，再查 `"Towards a general-purpose foundation model for computational pathology" "79.0" REMEDIS site:pmc.ncbi.nlm.nih.gov`，核期刊对应的公开正文与 NSCLC 划分。P64 另回看表1图注的 669、6、307 三个分母。其余编号均选读正文，P63、P66、P69、P71 另核仓库配置、脚本或清单，P72 首页脚注[仓库](https://github.com/The-Real-JerryChen/BioMicroscopyProfiler)展示的是另一篇工作。尚缺同一活细胞明场和荧光配对的高质量复查、统一下游下逐例上游接触审计及原实验独立复跑。

#### F　其他医学影像

首轮查 `retinal foundation models optical coherence tomography benchmarking`、`radiology vision language chest xray foundation models`，另用 `interactive segmentation CT MRI 2D vs 3D benchmark realistic user prompts` 找到 P80。由 `dynamic ultrasound video endoscopy static frames foundation models comparison medical imaging` 与 `paired vs unpaired image report alignment chest x ray external evaluation grounding` 转查心超和短语定位。一般检索 `calibration under shift threshold selection risk prediction external validation benchmarks prompt sensitivity` 偏离具体图像，改用 `ophthalmology calibration foundation models RETFound site shift threshold validation specificity`，找到 P75 旧题，追到改题正式版。沿 P73 查直接使用者 P74、P76，另以 `"0.625" "0.958" "PAPILA" DINOv2 Hou` 对正式结果段核对内外测的权重尺寸，沿 P77 回查 P78 表内对手，沿 P79 查 P81 与 P82。P82 引文反查到 P83，两篇需先核 §4.1。查过 ECVA、CVF、MICCAI、Nature、PMC、PubMed、arXiv 和作者仓库。

反查 `RadImageNet ImageNet model comparison transfer learning benchmark external validation radiology` 找到 P84。另以 `'BioViL-L' CNR MaCo phrase grounding comparison '1.142' 2026 progress benchmark medical imaging method` 查强局部版，未获同权重复算全套定位指标。近一年检索 `retina DINOv3 versus OCT volume slice V-JEPA classification 2.5D finetune generalist 2026 original datasets`、`site:papers.miccai.org/miccai-2026 retinal benchmarks DINOv3 vs RETFound ophthalmology 2026` 和 `site:openaccess.thecvf.com CVPR2026 'MemSAM' CAMUS EchoNet points Anchor semi-supervised video segmentation CAMUS`，重点保留 P76、P80、P83、P84。P74–P75 按 2026 卷期计，已在 2025 上线。编号论文均选读正文。P76、P78、P81、P82 查实现或命令，P83 [仓库](https://github.com/YunPeng-Fang/EchoForge)读取时只见待发布说明。未核到 P75 同眼同阈值前瞻验证、P76 同五集新通用模型配平训练、P80 正式版本或完整交互负担。动态部分以心超为主，内镜查到静帧及视频入口，未完成视频同协议链。

**阅读与版本口径。** 共 68 篇记作 full-text，17 篇记作 full-text+code。前者表示取得全文并读到相应证据，含明确标出的选读，后者还核对作者实现、配置或可运行命令。仓库首页存在不代表执行过代码。只核到摘要的 P35 留在简表。题录补查用英文原题限定 arXiv、IEEE Xplore 与正式会刊，辅助用 [DBLP](https://dblp.org/) 和 [ML Anthology](https://mlanthology.org/) 交叉匹配 DOI。复评窗口从首次公开起算，正式年仅供归档。2026 年新近上线条目，特别是 10–11 月预印本，尚缺长期复核。

**非论文入口。** [MAE 中的编码与解码][a-maecode]、[SwAV 软分配][a-swavcode]、[DINOv2 的序列准备与输出](https://github.com/facebookresearch/dinov2/blob/main/dinov2/models/vision_transformer.py)、[CROMA 的输出说明](https://github.com/antofuller/CROMA/blob/main/use_croma.py)、[PANGAEA 更正日志](https://github.com/VMarsocci/pangaea-bench)、[Cell-DINO 训练与读出](https://github.com/facebookresearch/dinov2/blob/main/docs/README_CELL_DINO.md)、[OCT 多片聚合配置](https://github.com/aim-lab/oct-fm-slices-to-volumes)。版本变更以各文的 evidence_loc 和 limitations 为准，不把源码文件当额外论文。

<a id="catalog"></a>

## 6. 逐篇入库建议

版本合并后按主用途编号。点击正文各专题下方的编号可跳至记录，正文图表链接另指原文。预印本在没有已核正式版时用所读版本年份，专轨在 venue 另注。AUTO 依据可核主会研究或指定范围顶刊。CoRL、ICRA、MICCAI 按本领域主会，BMVC、WACV、TMLR、专轨、其他期刊与预印本逐条说明独有价值。分组不等同于结论强弱。unknown 表示未核实，不能据此断言不存在。

| 建议 | 篇数 | 编号 |
|---|---:|---|
| AUTO | 53 | P01、P02、P03、P04、P05、P06、P07、P10、P11、P12、P13、P14、P16、P17、P18、P19、P21、P22、P23、P24、P26、P28、P29、P32、P33、P34、P36、P37、P38、P39、P40、P41、P42、P43、P44、P45、P46、P47、P50、P51、P52、P53、P54、P56、P59、P60、P71、P72、P77、P82、P83、P85、P86 |
| FULL | 25 | P08、P09、P15、P30、P48、P55、P57、P58、P61、P62、P63、P64、P65、P66、P67、P68、P69、P73、P74、P75、P76、P78、P79、P80、P81 |
| ALGO | 5 | P20、P25、P31、P49、P84 |
| DATA | 2 | P27、P70 |
| SHALLOW | 1 | P35 |
| DROP | 0 | 无 |
| CHECK | 0 | 无 |

### AUTO　53 篇

<a id="p01"></a>

```paper
title: Masked Autoencoders Are Scalable Vision Learners
year: 2022
venue: CVPR
venue_type: conference-main
url: https://openaccess.thecvf.com/content/CVPR2022/html/He_Masked_Autoencoders_Are_Scalable_Vision_Learners_CVPR_2022_paper.html
doi: 10.1109/CVPR52688.2022.01553
arxiv: 2111.06377
code: https://github.com/facebookresearch/mae
track: protocol
relevance: P01 A/B 掩码基线，直接对照 MoCo v3、BEiT，P03 借思想
paper_category: general-algo
problem_and_setting: 能更新一块时，线性筛选可能误淘汰较好的初始化
data_and_splits: IN1K 训练图预训、目标有标签，验证分类，ViT-L/16 主消融800轮
method_summary: 只编码可见块，解码补齐并重建像素，比较不同解冻深度
practice: 直接检验占位符、离散目标及线性评测
counterevidence: P18 平均排序仍支持线性筛选，P10 冻结对应不占优
key_findings: 图9 MAE/MoCo v3 线性73.5/77.6%，更新一块81.0/79.9%，无区间
read_depth: full-text+code
evidence_loc: 选读§4、图5/9、表1–3、脚注2，main 的 models_mae.py 中 forward_encoder 与 forward_decoder
limitations: 训练配方不同，不能等同无监督非线性读出
exception_note: P01 | AUTO | 解冻预算逆转排名并有同机计时
```

<a id="p02"></a>

```paper
title: What Do Self-Supervised Vision Transformers Learn?
year: 2023
venue: ICLR
venue_type: conference-main
url: https://iclr.cc/virtual/2023/poster/11292
doi: unknown
arxiv: 2305.00729
code: https://github.com/naver-ai/cl-vs-mim
track: general
relevance: P02 A/B 独立分析多种自监督目标，未见承接 P06
paper_category: general-algo
problem_and_setting: 图像判别与图内位置区分对后层的需求不同
data_and_splits: IN1K 验证图，主比 ViT-B/16 MoCo v3 与 SimMIM，另用已有成绩和百轮复训
method_summary: 分析注意距离、互信息、谱和层间线性探针，另训混合损失
practice: 直接检查分类、稠密表现和中间层，部分沿用已发结果
counterevidence: P10 冻结 DAVIS 最佳层下对比法可领先 MAE，P18 架构混杂
key_findings: 图4后层 MoCo 查询依赖降低，图11线性优势分层反转，图12混合训练优于两端，曲线未读小数
read_depth: full-text
evidence_loc: 选读 OpenReview 正式 PDF 图1–7、10–12、附表A.1及参考文献
limitations: 没单独操纵注意同质性，非对 P06 的独立复现
exception_note: P02 | AUTO | 抗衡按目标名称概括表征的倾向
```

<a id="p03"></a>

```paper
title: Siamese Masked Autoencoders
year: 2023
venue: NeurIPS
venue_type: conference-main
url: https://proceedings.neurips.cc/paper_files/paper/2023/hash/7ffb9f1b57628932518505b532301603-Abstract-Conference.html
doi: 10.52202/075280-1771
arxiv: 2305.14344
code: unknown
track: neighbor
relevance: P03 A/D 沿用 P01 重建思想，P04 直接复刻单源帧条件
paper_category: general-algo
problem_and_setting: 有首帧标签的视频传播要保留跨帧对应
data_and_splits: Kinetics-400 帧对预训，间隔4–48帧，DAVIS 2017、JHMDB、VIP，下游视频重叠未排除
method_summary: 同编码器分帧处理，交叉注意重建被遮未来帧，冻结近邻传播
practice: 检验对称遮挡及联帧编码，使用队列和空间邻域
counterevidence: 表1 ViT-S/16 DINO 已达61.8，P04 新增历史的收益依任务变化
key_findings: 表2 400有效轮，对称和非对称90%为51.4、58.4 J&F，表1主实验2000轮62.0，无区间
read_depth: full-text
evidence_loc: 选读§4.1–4.3、表1–3、图6
limitations: 遮挡方式变更也改变可见量，未确认初始化权重
exception_note: P03 | AUTO | 直接解剖图像重建向对应任务迁移
```

<a id="p04"></a>

```paper
title: Recurrent Video Masked Autoencoders
year: 2026
venue: CVPR
venue_type: conference-main
url: https://openaccess.thecvf.com/content/CVPR2026/html/Zoran_Recurrent_Video_Masked_Autoencoders_CVPR_2026_paper.html
doi: unknown
arxiv: 2512.13684
code: https://rvm-paper.github.io/
track: neighbor
relevance: P04 A/D 外部团队沿 P03 复刻，新增多源帧
paper_category: general-algo
problem_and_setting: 相似性可传掩码，未必可判细粒度动作
data_and_splits: 含 SSv2 和 Kinetics-700 的五源预训练混合，未核逐视频去重。读出用16帧和目标标签
method_summary: 从头无蒸馏，顺序聚合源帧并重建未来，冻结编码器训练注意力读出
practice: 表3a复刻一源帧，表3b同层数和参数比自注意力
counterevidence: 表2 VIP 小模型35.9低于 P03 的37.3，P08 蒸馏小模型39.4
key_findings: 表3a 500M例，1/2/4源帧 SSv2 41.02/47.23/52.34%，Kinetics 39.28/39.02/39.72%，未给区间
read_depth: full-text
evidence_loc: 选读CVPR §4、表2–3、图4，arXiv v1 附表4及读出协议
limitations: Kinetics 版本文字有冲突，按附录取700。没做等帧时间打乱，后续窗口短
exception_note: P04 | AUTO | 控制旧方案后任务间方向分化
```

<a id="p05"></a>

```paper
title: Emerging Properties in Self-Supervised Vision Transformers
year: 2021
venue: ICCV
venue_type: conference-main
url: https://openaccess.thecvf.com/content/ICCV2021/html/Caron_Emerging_Properties_in_Self-Supervised_Vision_Transformers_ICCV_2021_paper.html
doi: 10.1109/ICCV48922.2021.00951
arxiv: 2104.14294
code: https://github.com/facebookresearch/dino
track: field
relevance: P05 A/B 直接比较 P11，成为 P06、P07 的目标起点
paper_category: general-algo
problem_and_setting: 无像素监督的整图特征意外支持场景定位和检索
data_and_splits: IN1K 预训，验证分类，DAVIS 2017 视频传播，跨源近重复未知
method_summary: 学生预测跨视图教师分布，教师由移动平均更新，近邻读出
practice: 与 SwAV、BYOL、MoCo 等配方比较并移除动量等成分
counterevidence: P06 局部检验，P10 对应任务可由 MoCo v3 领先
key_findings: 表2 ViT-S 近邻74.5%、线性77.0%，同表 SwAV 近邻66.3%，无区间
read_depth: full-text
evidence_loc: 选读图1–2、§4–5、表2/5/7
limitations: 注意图主体不等于像素标注，跨方法未等成本
exception_note: P05 | AUTO | 确立意外成功及可复用基线
```

<a id="p06"></a>

```paper
title: Patch-Level Representation Learning for Self-Supervised Vision Transformers
year: 2022
venue: CVPR
venue_type: conference-main
url: https://openaccess.thecvf.com/content/CVPR2022/html/Yun_Patch-Level_Representation_Learning_for_Self-Supervised_Vision_Transformers_CVPR_2022_paper.html
doi: 10.1109/CVPR52688.2022.00817
arxiv: 2206.07990
code: https://github.com/alinlab/SelfPatch
track: field
relevance: P06 A/B 将 P05 整图目标扩展到邻域，外部重训
paper_category: general-algo
problem_and_setting: 图块查询注意图同质，需确认是否影响稠密任务
data_and_splits: IN1K 主训，消融用 COCO train2017 预训200轮，DAVIS 冻结传播
method_summary: 相似邻块作正对，自适应聚合加局部监督，旧权重为对手
practice: 比较全图候选、平均池化及零权重
counterevidence: 补表1 UPerNet 160k 后 ADE 差距缩为0.9点，未独立控制头和步数
key_findings: 表4 小模型 DAVIS，基准55.1、邻域57.0、全图47.3 J&F，无区间
read_depth: full-text+code
evidence_loc: 选读图1、表1–4/6、补充A–E，官方 README 的预训练命令及权重表
limitations: 主表300对200轮，补表2双方标300轮。异常样本损害率未知
exception_note: P06 | AUTO | 正样本范围可令方向反转
```

<a id="p07"></a>

```paper
title: iBOT: Image BERT Pre-Training with Online Tokenizer
year: 2022
venue: ICLR
venue_type: conference-main
url: https://openreview.net/forum?id=ydopy-e6Dg
doi: unknown
arxiv: 2111.07832
code: https://github.com/bytedance/ibot
track: field
relevance: P07 A 沿用 P05 自蒸馏，P08 直接吸收局部损失
paper_category: general-algo
problem_and_setting: 预测视觉符号时需决定是否额外预训分词器
data_and_splits: IN1K，ViT-S/16 消融300轮，预测率0.3，无多裁剪
method_summary: 移动平均教师提供未遮挡图块软目标，联合分类符号蒸馏
practice: 直接检验离线教师和去整图项
counterevidence: P01 像素也能微调成功，P08 表3检索不随局部项受益
key_findings: 第9页 固定 DINO 分词器与联合方案近邻44.3%、69.1%，单独掩码项9.5%，无区间
read_depth: full-text
evidence_loc: 选读图2–3、表1、页8–9及附表10，题名按官方仓库文本去装饰图符
limitations: 不能据一配置否定所有纯掩码训练，教师计算另计
exception_note: P07 | AUTO | 原始在线目标及直接消融
```

<a id="p10"></a>

```paper
title: Teaching Matters: Investigating the Role of Supervision in Vision Transformers
year: 2023
venue: CVPR
venue_type: conference-main
url: https://openaccess.thecvf.com/content/CVPR2023/html/Walmer_Teaching_Matters_Investigating_the_Role_of_Supervision_in_Vision_Transformers_CVPR_2023_paper.html
doi: 10.1109/CVPR52729.2023.00723
arxiv: 2212.03862
code: https://github.com/wmalmer-umd/vit_analysis
track: general
relevance: P10 A/B 独立逐层复评 P01、P05 等，无需新底座
paper_category: general-algo
problem_and_setting: 冻结读取哪一层会改变任务排名
data_and_splits: 公开 ViT-B/16，IN1K 20-NN、ROxford5k、DAVIS 首帧传播、SPair-71k 配对关键点，预训接触不同
method_summary: 逐层取 CLS 或空间特征，局部任务使用稠密提取
practice: 直接对照最后层和遍历层峰值
counterevidence: P05 在 DAVIS 最佳层仍为12，不能一律前移
key_findings: 表1 DAVIS MoCo v3 0.61第11层，MAE 0.54第12层，SPair CLIP 30.70第8层，未给区间
read_depth: full-text
evidence_loc: 选读§4–6、表1、图9–10、补表4–5
limitations: 各任务峰值含选层优势，非等算力预训练
exception_note: P10 | AUTO | 区分注意图和读出任务的证据
```

<a id="p11"></a>

```paper
title: Unsupervised Learning of Visual Features by Contrasting Cluster Assignments
year: 2020
venue: NeurIPS
venue_type: conference-main
url: https://proceedings.neurips.cc/paper/2020/hash/70feb62b69f16e0238f741fab228fec2-Abstract.html
doi: unknown
arxiv: 2006.09882
code: https://github.com/facebookresearch/swav
track: field
relevance: P11 A 在线聚类起点，P12、P13 各自改约束和权重
paper_category: general-algo
problem_and_setting: 不能反复遍历的图像流需要在线分配
data_and_splits: ImageNet 无标注训练，冻结线性验证，另测非策划大数据，跨源重叠未知
method_summary: 批内平衡分配，跨裁剪预测，联合更新骨干和原型
practice: 同增强尝试对齐 SimCLR、DeepCluster-v2，检验有无多裁剪
counterevidence: 补表9 固定随机原型73.1%，学习73.9%，P12 长尾反转
key_findings: §5 800轮八裁剪 DeepCluster-v2 75.2%、SwAV 75.3%，表3小批200轮72.7%，无区间
read_depth: full-text+code
evidence_loc: 选读§3–5、图3、表3、附C表8–9，main_swav.py 的 train 和 distributed_sinkhorn
limitations: 在线优势依数据遍历约束，近似分数不能证明等效
exception_note: P11 | AUTO | 强旧基线揭示在线的实际意义
```

<a id="p12"></a>

```paper
title: The Hidden Uniform Cluster Prior in Self-Supervised Learning
year: 2023
venue: ICLR
venue_type: conference-main
url: https://openreview.net/forum?id=04K3PMtMckp
doi: unknown
arxiv: 2210.07277
code: unknown
track: general
relevance: P12 A 与 P11 有共作者，直接重训 SwAV，另有 PMSN
paper_category: general-algo
problem_and_setting: 原型均匀使用可能抑制长尾语义
data_and_splits: iNat18、IN1K 分别自监督训练，冻结线性评测含 iNat18、CLEVR，未独立复核同源重叠
method_summary: SwAV 的 Sinkhorn 目标换幂律，RN50 各100轮，另在合成数据干预 PMSN
practice: 命题4 说明约束聚类联系，附录 J 改分配边际
counterevidence: 同下游换预训练源即反向，iNat18 预训后距离分类也变差
key_findings: 附表5 iNat18 线性均匀→幂律，iNat18 预训33.8→35.3%，IN预训44.4→42.6%，各仅见一跑
read_depth: full-text
evidence_loc: 选读命题4、§5图3和表3、附D.2、J表5，临近叙述误写表6
limitations: 两自然数据源差异非仅类别频率，原型不是类别
exception_note: P12 | AUTO | 直接改变 SwAV 先验并出现方向反转
```

<a id="p13"></a>

```paper
title: Improving Self-supervised Learning with Automated Unsupervised Outlier Arbitration
year: 2021
venue: NeurIPS
venue_type: conference-main
url: https://proceedings.neurips.cc/paper/2021/hash/e8855b3528cb03d1def9803220bd3cb9-Abstract.html
doi: unknown
arxiv: 2112.08132
code: https://github.com/ssl-codelab/uota
track: field
relevance: P13 A 外部按 P11 代码复现，扩到 MoCo v2、BYOL
paper_category: general-algo
problem_and_setting: 多裁剪可能引入内容偏离视图，是否应等权
data_and_splits: IN100 的 RN18、IN1K 的 RN50 均200轮，线性测试，后者4张V100
method_summary: 以多视图中心及协方差计算权重，训练中减弱偏离样本
practice: 重跑同批量同视图基线，对比加权与其他损失
counterevidence: 表5 连最高权重的增强组也易与干净图分开，未验证语义真值
key_findings: 表1 IN100 SwAV 10次预训练均值±标准差81.1±0.2→82.2±0.2%，表6 IN1K 72.7→73.5%
read_depth: full-text
evidence_loc: 选读图1、§4表1–6及第9页训练时间
limitations: IN100 反复调参，没证实破坏语义的样本比例
exception_note: P13 | AUTO | 十次预训练与完整规模的对应验证
```

<a id="p14"></a>

```paper
title: Dense Contrastive Learning for Self-Supervised Visual Pre-Training
year: 2021
venue: CVPR
venue_type: conference-main
url: https://openaccess.thecvf.com/content/CVPR2021/html/Wang_Dense_Contrastive_Learning_for_Self-Supervised_Visual_Pre-Training_CVPR_2021_paper.html
doi: 10.1109/CVPR46437.2021.00304
arxiv: 2011.09157
code: https://github.com/WXinlong/DenseCL
track: neighbor
relevance: P14 A/B 基于 MoCo v2 配方重训，P06 拿公开权重对照
paper_category: general-algo
problem_and_setting: 分类不保证多目标场景中的检测与定位
data_and_splits: COCO train2017 800轮或 IN 训练200轮。VOC trainval07+12 调检测，test07 评估，分类另用 train07
method_summary: 在整图对比项外加入按骨干相似匹配的局部对比项
practice: 调强 COCO 基线学习率，两方法同机计时，换随机匹配
counterevidence: 表5 随机也有56.0 AP，表4 稠密权重过大损害分类
key_findings: 表1 VOC AP 54.7→56.7，五次试验均值，无区间，表4 权重0.9分类77.8 mAP
read_depth: full-text
evidence_loc: 选读§3.1–3.4、表1、3–5、8
limitations: 试验次数不等于独立重训数，稠密监督收益不能都归于匹配
exception_note: P14 | AUTO | 强基线、随机对应以及原能力同时测
```

<a id="p16"></a>

```paper
title: Scaling Laws for Data Filtering-- Data Curation cannot be Compute Agnostic
year: 2024
venue: CVPR
venue_type: conference-main
url: https://openaccess.thecvf.com/content/CVPR2024/html/Goyal_Scaling_Laws_for_Data_Filtering--_Data_Curation_cannot_be_Compute_CVPR_2024_paper.html
doi: 10.1109/CVPR52733.2024.02142
arxiv: 2404.07177
code: https://github.com/locuslab/scaling_laws_data_filtering
track: protocol
relevance: P16 A 外部复用 P15 medium 池，改变采样总量
paper_category: general-algo
problem_and_setting: 小预算最佳筛法在大预算可能反超或落后
data_and_splits: 128M 候选，ViT-B/32 累计32M–640M，18项平均，沿用数据池清理
method_summary: 改变保留比例、采样量与分桶，重训 CLIP 并拟合曲线
practice: 直接重跑 LAION 规则与全池，另比较 T-MARS
counterevidence: 低预算仍宜严格过滤，P15 跨档结果未被同协议推翻
key_findings: 图2 约450M次采样后全池领先，图3 前10%–20%与前40%由32M到640M倒序，无交点区间
read_depth: full-text
evidence_loc: 选读§3–4、图2–5及附图8、11
limitations: 18项非38项，分桶质量与内容相关，交点无法直接迁移
exception_note: P16 | AUTO | 给出固定初始数据池后的预算反转
```

<a id="p17"></a>

```paper
title: Scaling Language-Free Visual Representation Learning
year: 2025
venue: ICCV
venue_type: conference-main
url: https://openaccess.thecvf.com/content/ICCV2025/html/Fan_Scaling_Language-Free_Visual_Representation_Learning_ICCV_2025_paper.html
doi: 10.1109/ICCV51701.2025.00042
arxiv: 2504.01017
code: https://github.com/facebookresearch/webssl
track: protocol
relevance: P17 A/C 同机构扩展 P08 思想，P09 引其规模讨论
paper_category: general-algo
problem_and_setting: 问答差距有多少属于视觉预训练阶段的语言监督
data_and_splits: MC-2B 图像池自带文本策划，视觉端冻结后同 Llama-3 8B Instruct 流程，跨源重复未排除
method_summary: 按图像池和容量训练对比视觉自监督与 CLIP，扫描累计样本
practice: 固定7B看曝光次数，另变分辨率和过滤
counterevidence: 图4 视觉中心任务约2B后趋平，语言信息仍参与下游
key_findings: 图4 累计1B至8B，OCR与图表持续提升，表2 Web-DINO 7B 224及518分辨率对应39.4与55.1，未给区间
read_depth: full-text
evidence_loc: 选读§2–4、图3–4、7、表1–2
limitations: 同曝光未等计算，表2分辨率行不能当数据消融
exception_note: P17 | AUTO | 区别文本监督与文本策划、独立图像与曝光
```

<a id="p18"></a>

```paper
title: A Closer Look at Benchmarking Self-supervised Pre-training with Image Classification
year: 2025
venue: IJCV
venue_type: journal
url: https://link.springer.com/article/10.1007/s11263-025-02402-w
doi: 10.1007/s11263-025-02402-w
arxiv: 2407.12210
code: https://github.com/manuelknott/ssl_eval_protocols
track: general
relevance: P18 A/B 外部统计复评 P01、P05 等
paper_category: general-algo
problem_and_setting: 研究者需要判断哪些便宜指标足以筛迁移候选
data_and_splits: 26个模型，IN1K 域内与11个迁移集，部分为复刻权重，接触未全排除
method_summary: 归一化后做线性、近邻与不同标注率微调，比较 Spearman 秩相关
practice: 直接检验代理指标，另比同方法 RN50 与 ViT-B/16
counterevidence: P01 图9 单个同架构模型对仍可反转
key_findings: 图2 线性与近邻的域外平均相关0.85与0.84，仅部分选择做三次重复
read_depth: full-text
evidence_loc: 选读§3、§4图2、5及代码可用性声明
limitations: 平均排名不保单次决策，架构与配方可能混杂
exception_note: P18 | AUTO | 提供线性评估仍有价值的反证
```

<a id="p19"></a>

```paper
title: FastDINOv2: Frequency Based Curriculum Learning Improves Robustness and Training Speed
year: 2025
venue: NeurIPS
venue_type: conference-main
url: https://proceedings.neurips.cc/paper_files/paper/2025/hash/30ef7106aa507365d26fa42c5b7143c3-Abstract-Conference.html
doi: 10.52202/085713-1147
arxiv: 2507.03779
code: https://github.com/KevinZ0217/fast_dinov2
track: protocol
relevance: P19 A 外部按 P08 配方复训小规模模型
paper_category: general-algo
problem_and_setting: 有限硬件下能否缩短训练且保留干净和腐蚀准确率
data_and_splits: IN1K 训练与验证，ImageNet-C 派生腐蚀，另有 IN100 小实验
method_summary: 前150轮低分辨率、50轮全尺寸，结合高斯噪声处理，重训 ViT-B/16
practice: 同200轮基线计时，分阶段给单卡峰值
counterevidence: 全尺寸仍33.5GB，干净准确率降低，IN100 表2与§4.2轮次不一致
key_findings: 表1 16.64→10.32 L40S天，线性77.8→76.2%，腐蚀错误56.5→56.7%，大实验无误差条
read_depth: full-text
evidence_loc: 选读表1–2、6–7、§4与 checklist 误差条答复
limitations: 小规模分割不能证明大版保留，未做等效检验
exception_note: P19 | AUTO | 完整时间、峰值显存及精度代价
```

<a id="p21"></a>

```paper
title: Vision Transformers Need Registers
year: 2024
venue: ICLR
venue_type: conference-main
url: https://proceedings.iclr.cc/paper_files/paper/2024/hash/0b408293619f725fd30162af057e531a-Abstract-Conference.html
doi: unknown
arxiv: 2309.16588
code: https://github.com/facebookresearch/dinov2
track: field
relevance: P21 A B 与 P08 有作者重叠，借 P20 流程实测干预
paper_category: general-algo
problem_and_setting: 背景异常令冻结模型目标发现退化
data_and_splits: 诊断 g/14，干预用 IN22k ViT-L 和 B，图文另用 Shutterstock。VOC07/12 与 COCO20k
method_summary: 新训练加入可学额外 token，输出分离，比较无此项配方
practice: 查层、训练时刻与任务，再看非异常对照
counterevidence: 同表 OpenCLIP 三列下降，P22 不另训可恢复大部
key_findings: 表3 DINOv2 VOC07 35.3→55.4，OpenCLIP 38.8→37.1 CorLoc，无逐图 CI
read_depth: full-text+code
evidence_loc: 正文选读 §2–3，图3–8，表1–3，附录图12–15、表5。dinov2/models/vision_transformer.py 225–250
limitations: 干预与诊断规模不同，读出投影和偏置要选
exception_note: P21 | AUTO | 有反例的主会机制研究
```

<a id="p22"></a>

```paper
title: Vision Transformers Don't Need Trained Registers
year: 2025
venue: NeurIPS
venue_type: conference-main
url: https://proceedings.neurips.cc/paper_files/paper/2025/hash/51bae6441380c4c4cab87f430be89ac2-Abstract-Conference.html
doi: 10.52202/085713-1891
arxiv: 2506.08010
code: https://github.com/nickjiang2378/test-time-registers
track: protocol
relevance: P22 B C 外部团队直接干预 P21 所述现象，复用公开权重
paper_category: general-algo
problem_and_setting: 已部署骨干需恢复发现能力且避免全量重训
data_and_splits: DINOv2-L/14，OpenCLIP-B/16，VOC07/12、COCO20k、ADE20K、NYUd 和 ImageNet，探针有监督
method_summary: 定位异常神经元，前向把激活转移到额外 token，无梯度
practice: 同底座原始和编辑直接对照，另训寄存器为不同权重
counterevidence: 表5 OpenCLIP 改变很小，P25 限定置零解释
key_findings: 表5 原/训练/推理 DINOv2 VOC07 32.2/56.2/53.8，附表13 ADE 原48.27±0.15、推理49.13±0.11（三种子95% CI）
read_depth: full-text+code
evidence_loc: 选读 §3–5、算法1–2、表2–5、13、图30–31。shared/hook_fn.py 13–25 和 utils.py 120–123
limitations: 要校准神经元和搜索层，不是零开销。代码取极值范围需按实际调用确认
exception_note: P22 | AUTO | 主会外部复评直接测试重训必要性
```

<a id="p23"></a>

```paper
title: Vision Transformers Need More Than Registers
year: 2026
venue: CVPR
venue_type: conference-main
url: https://openaccess.thecvf.com/content/CVPR2026/html/Shi_Vision_Transformers_Need_More_Than_Registers_CVPR_2026_paper.html
doi: unknown
arxiv: 2602.22394
code: https://github.com/ChengShiest/LAST-ViT
track: general
relevance: P23 A B 独立追问 P21 的充分性，另建框内命中评价
paper_category: general-algo
problem_and_setting: 高分类分数未保证最高响应位于主体
data_and_splits: ImageNet 单对象标注验证子集，另测 VOC 等。数据预暴露依底座
method_summary: 比较局部窗口和全局依赖，在训练时聚合通道稳定度靠前的块
practice: 表1 直接列无和有寄存器，不是 P22 干预复跑
counterevidence: 表2 缩小窗口提高 PiB 但分类损失，表9 选7可缓解
key_findings: 表1 OpenCLIP-ViT PiB 39.8→37.6%，表9 K49→7 的 VOC07 15.8→32.1，无多种子区间
read_depth: full-text+code
evidence_loc: 选读 §4–6、表1–3、7–9、图3–4。visualization/evaluate_patch_hit.py 18–68、README 聚合示例
limitations: PiB 非整框质量。表1和表3的 DINO 起点不同，复评窗口短
exception_note: P23 | AUTO | 正式主会用另一任务检验现象是否充分
```

<a id="p24"></a>

```paper
title: Denoising Vision Transformers
year: 2024
venue: ECCV
venue_type: conference-main
url: https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/11504_ECCV_2024_paper.php
doi: 10.1007/978-3-031-73013-9_26
arxiv: 2401.02957
code: https://github.com/Jiawei-Yang/Denoising-ViT
track: neighbor
relevance: P24 B C 与 P21 平行，表2、4 实测有和无寄存器底座
paper_category: general-algo
problem_and_setting: 网格干扰局部相似性，影响分割与物体发现
data_and_splits: VOC07/12 去验证图抽一万训练去噪器。ADE20K、NYUv2 等另测，读出用标签
method_summary: 多视图分解坐标与语义，冻结 ViT 拟合一个新块
practice: 用位置嵌入输入和另训无位置模型作对照
counterevidence: 表2 DeiT-III 深度 δ1 72.16→71.36。附表S2 只加位置均值也不升
key_findings: 表2 公开 DINOv2-reg-B 的 ADE mIoU 48.22→49.34，未报 CI
read_depth: full-text
evidence_loc: 选读 图2–3、§5 表1–6，补充 A/B、表S1–S3、图S8
limitations: 多视图信号、额外参数与平滑作用未完全分解
exception_note: P24 | AUTO | 主会原始位置实验和与寄存器交叉的直接对照
```

<a id="p26"></a>

```paper
title: When and why vision-language models behave like bags-of-words, and what to do about it?
year: 2023
venue: ICLR
venue_type: conference-main
url: https://openreview.net/forum?id=KRLUvxh8uaX
doi: unknown
arxiv: 2210.01936
code: https://github.com/mertyg/vision-language-models-are-bows
track: field
relevance: P26 B C 使用 P34，P27、P29 与 P30 检验其评测与更新
paper_category: general-algo
problem_and_setting: 通常检索可能凭关键词成功，忽视属性绑定
data_and_splits: Visual Genome、COCO 和 Flickr30k，训练变体用 COCO，基座接触未完全排除
method_summary: 固定模型打乱语序，再用相似图和改写错句微调 CLIP-B/32
practice: 同时做普通微调以拆出数据适应
counterevidence: P27 表5、P30 表2，换题与方向优势可缩小或反向
key_findings: 附表3 COCO Text Recall@1 原0.503，打乱全部词0.341±0.001（三次 SD）
read_depth: full-text
evidence_loc: 选读 §2–4、图1–3、附表3，按正式 PDF 首页
limitations: 有序信息仍有用，打乱还改变自然度
exception_note: P26 | AUTO | 主会研究提供可被后作推翻的实测假设
```

<a id="p28"></a>

```paper
title: Dense and Aligned Captions (DAC) Promote Compositional Reasoning in VL Models
year: 2023
venue: NeurIPS
venue_type: conference-main
url: https://proceedings.nips.cc/paper_files/paper/2023/hash/efe406d6d2674d176cdcd958ce605d17-Abstract-Conference.html
doi: 10.52202/075280-3327
arxiv: 2305.19595
code: unknown
track: neighbor
relevance: P28 B C 复用 P34，P29 的直接复评对象
paper_category: general-algo
problem_and_setting: 稀疏的配对描述不能直接教会局部关系区分
data_and_splits: CC3M 微调，VL-Checklist 与 ARO 等测试，五轮，训练预算随配置变
method_summary: BLIP2 补描述，再用语言模型或分割增加密度，加入负例与多实例信号
practice: 与 CLIP 和 NegClip 等比较，表4分项消融
counterevidence: P29 表1 原题优势在加同义句后显著缩小，交换类仍有效
key_findings: 表1 Relation 63.05→86.41%，ARO COCO 47.9→94.47%，未给该格种子区间
read_depth: full-text
evidence_loc: 选读 §3.7、表1、2、4–5
limitations: 额外教师、文本、训练批量联动。不可用此表证明全局组合理解
exception_note: P28 | AUTO | 主会的强正例，是后续改变评测时的重要被测对象
```

<a id="p29"></a>

```paper
title: The Hard Positive Truth about Vision-Language Compositionality
year: 2024
venue: ECCV
venue_type: conference-main
url: https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/2149_ECCV_2024_paper.php
doi: 10.1007/978-3-031-72630-9_3
arxiv: 2409.17958
code: https://github.com/amitakamath/hard_positives
track: protocol
relevance: P29 B C 与 P27 部分同作者，重评 P26、P28
paper_category: general-algo
problem_and_setting: 改写真句仍要比错句排得高，否则检索者换说法就找不到
data_and_splits: 27,443 替换、28,748 交换题，源于 Visual Genome。另用 COCO 591,753 描述构造训练数据
method_summary: 固定旧图和负例补同义句，再对比只给难负例与同时给难正例的训练
practice: 直接重算旧指标与加题指标，另测标准零样本与检索
counterevidence: 表1 SWAP 中 DAC-LLM 仍强，补表7 普通 COCO 微调常规检索更好
key_findings: 表1 REPLACE 原/增强，CLIP 61.6/46.8，DAC-LLM 87.6/48.9%。人工抽两组各100题，未给模型 CI
read_depth: full-text
evidence_loc: 选读 §2–4、图2、表1–3，补充表4–7
limitations: 新题更严、随机率变，原始关系标签有误，按属性与关系平均
exception_note: P29 | AUTO | 主会给同一批对象添加必要的正对照，并公开旧能力损失
```

<a id="p32"></a>

```paper
title: Segment Anything
year: 2023
venue: ICCV
venue_type: conference-main
url: https://openaccess.thecvf.com/content/ICCV2023/html/Kirillov_Segment_Anything_ICCV_2023_paper.html
doi: 10.1109/ICCV51070.2023.00371
arxiv: 2304.02643
code: https://github.com/facebookresearch/segment-anything
track: field
relevance: P32 B C F 可提示分割基座，P33 复用，医学应用另查
paper_category: general-algo
problem_and_setting: 提示有歧义时输出可用掩码与正确选出它是不同要求
data_and_splits: SA-1B，23 个点提示测试集，单点与多点，未逐图审计暴露
method_summary: 图像、提示编码加掩码解码，生成多个候选并按质量分选择
practice: 将自动结果与真值选最佳结果分列
counterevidence: P33 表1 对框输入给出真实人群变异，不是单点复现
key_findings: 图7b 单中心点高于 RITM 的数据集16/23，真值选最优时23/23。非独立试验次数
read_depth: full-text
evidence_loc: 选读 §3、图3–4、图7及单点结果
limitations: 点的 oracle 没有部署时的真值，不能外推人工框用时
exception_note: P32 | AUTO | 原始主会直接测到候选选择带来的评价缺口
```

<a id="p33"></a>

```paper
title: BREPS: Bounding-Box Robustness Evaluation of Promptable Segmentation
year: 2026
venue: AAAI
venue_type: conference-main
url: https://ojs.aaai.org/index.php/AAAI/article/view/37757
doi: 10.1609/aaai.v40i10.37757
arxiv: 2601.15123
code: https://github.com/emb-ai/BREPS
track: protocol
relevance: P33 B F 外部团队直接测 P32 和更新系列对画框者的敏感性
paper_category: general-algo
problem_and_setting: 标注者对同一对象一次画框所得质量分散
data_and_splits: 十集500图，2500人各批次共25000框，每图50。对照真值紧框
method_summary: 不更新模型，既收人画框又单独优化框，分别报告
practice: 同对象多用户与传统理想提示直接比较
counterevidence: 表3 更好的非紧框存在，SAM2.1 同样有方差
key_findings: 表1和3 ADE20K SAM-B 人框62.17±15.73、紧框79.93 IoU（百分制），±为逐图用户SD的均值
read_depth: full-text+code
evidence_loc: 选读 §3–4 表1–3、图3、5，evaluate_model_user.py 第338、444、564行。AAAI卷40第10期 Computer Vision VII
limitations: 众包预先指定对象，不能代表自由寻找或专家交互时间
exception_note: P33 | AUTO | 主会独立真实输入评测，有同图多标注者分母
```

<a id="p34"></a>

```paper
title: Learning Transferable Visual Models From Natural Language Supervision
year: 2021
venue: ICML
venue_type: conference-main
url: https://proceedings.mlr.press/v139/radford21a.html
doi: unknown
arxiv: 2103.00020
code: https://github.com/openai/CLIP
track: field
relevance: P34 A B C P26、P28 的基础图文对齐工作，版本需另核
paper_category: general-algo
problem_and_setting: 文字指定类别可零样本分类，为低成本复用提供起点
data_and_splits: 约4亿网络图文对，ImageNet 等下游。未开放完整训练清单
method_summary: 对比训练图文编码器，类名提示替代拟合目标标签
practice: 与早期自然语言监督及监督视觉特征比较
counterevidence: P26 图2、P29 表1 组合条件另有盲区
key_findings: §3.1 表1 最强版本 ImageNet 零样本 top-1 76.2%，非 B/32 的承诺，未给该格 CI
read_depth: full-text
evidence_loc: 选读 ICML 正文 §2–3 表1、任务间比较
limitations: 上游语料与对手差异大，不能单独归因于对比损失
exception_note: P34 | AUTO | 正式主会的旧能力起点
```

<a id="p36"></a>

```paper
title: Activation Quantization of Vision Encoders Needs Prefixing Registers
year: 2026
venue: ECCV
venue_type: conference-main
url: https://link.springer.com/chapter/10.1007/978-3-032-37520-9_2
doi: 10.1007/978-3-032-37520-9_2
arxiv: 2510.04547
code: https://github.com/spbob0418/RegCache
track: neighbor
relevance: P36 B、C 引用 P21、P22，独立检验低精度代价
paper_category: general-algo
problem_and_setting: 部署低位宽编码器，原分类可能失效
data_and_splits: ImageNet-1k 训练集五万参考图，选择时看训练分类，测试分类及另测检索。上游接触未知
method_summary: 冻结编码器，缓存极端 token 的键值前缀并删去剩余异常
practice: 逐层量化看分类，另做单独数值范围对照
counterevidence: 附表15 分开量化亦有效，表2 强八位底座未增益
key_findings: 表8 朴素八位 SigLIP2-B/16 26.04，前缀 23.82，删 69.06，合 72.35%，未见配对区间
read_depth: full-text
evidence_loc: ECCV 录用清单与正式章。选读作者 v5 §3–4 图3 表2、6、8，附表13–15、17
limitations: v1 于 2025-10-06 公开，v5 于 2026-07-08 更新，2026-10-02 正式上线。低精度的损害不能外推到全精度定位
exception_note: P36 | AUTO | 主会有可干预的部署后果和强反例
```

<a id="p37"></a>

```paper
title: Fine-Tuning can Distort Pretrained Features and Underperform Out-of-Distribution
year: 2022
venue: ICLR
venue_type: conference-main
url: https://openreview.net/forum?id=UYneFzXSJWh
doi: unknown
arxiv: 2202.10054
code: https://github.com/AnanyaKumar/transfer_learning
track: protocol
relevance: P37 C 起点，直接比较同一预训练权重的更新方式，P38 外部复评
paper_category: general-algo
problem_and_setting: 本地验证选出的分类器在新子类出错
data_and_splits: Living-17 同源 ImageNet 无标注预训练，子类隔离，另含九种偏移，按原域验证集选参
method_summary: 冻骨干训头后全量解冻，与直接全调和只训头比
practice: 微调具备更强拟合能力，直接测训练域外代价
counterevidence: 弱 MoCo-v1 在新子类 FT/LP 71/66，P38 表 4 反转
key_findings: 表 1–2 Living-17 原域 FT 97.1±0.2、LP 96.5±0.2，偏移域 77.8±0.7、82.2±0.2%，三次，90% CI
read_depth: full-text
evidence_loc: 选读 §3–4、附 B.2、表 4，另核官方 README 的 Living-17 启动与汇总示例
limitations: ImageNet 每配置一次，学习率网格、增强与解冻时长有别，ICLR 海报页受限，以正式 OpenReview 论文页眉及原表核对
exception_note: P37 | AUTO | 主会诊断含反转对照和有条件的线性理论
```

<a id="p38"></a>

```paper
title: Lipsum-FT: Robust Fine-Tuning of Zero-Shot Models Using Random Text Guidance
year: 2024
venue: ICLR
venue_type: conference-main
url: https://proceedings.iclr.cc/paper_files/paper/2024/hash/5a6e712ca15732a17039f428a4816809-Abstract-Conference.html
doi: unknown
arxiv: 2404.00860
code: https://github.com/cs-giung/lipsum-ft
track: general
relevance: P38 C 独立检验 P37 位移解释和分类头初始化
paper_category: general-algo
problem_and_setting: 有类名文本时，预训练模型换头会同时影响本域与偏移表现
data_and_splits: CLIP B/32、B/16、L/14，DomainNet、ImageNet 各四个偏移，另 CUB 150/50 类，预训练重叠未知
method_summary: 比较全零头、线性头、文本头，用随机词序列约束更新前后的图文打分
practice: 重测微调前后欧氏位移及相同日程的 LP-FT
counterevidence: 表 4b 不更新的零样本 B/16 偏移均值 59.3 高于三种头微调
key_findings: 附录表 4b，B/16 三头偏移准确率均值 55.6/53.3/57.1%，无平均值区间。表 11 CUB 未见类 FT 33.6±0.8、加约束 48.5±0.5%，三次标准差
read_depth: full-text
evidence_loc: 选读 §4.1、式 7–8、表 1 和 11、附录 B.1 表 4 与图 11–12，另对 OpenReview 版
limitations: 共同学习率不等于分别充分调参，未验证在线更新场景
exception_note: P38 | AUTO | 主会反证拆开了特征位移与错误率
```

<a id="p39"></a>

```paper
title: Proxy-FDA: Proxy-based Feature Distribution Alignment for Fine-tuning Vision Foundation Models without Forgetting
year: 2025
venue: ICML
venue_type: conference-main
url: https://proceedings.mlr.press/v267/huang25ac.html
doi: unknown
arxiv: 2505.24088
code: unknown
track: protocol
relevance: P39 C 直接比 P37 的策略，以其他任务可重新读出性测遗忘
paper_category: general-algo
problem_and_setting: 单任务优化后仍需给其他任务提供视觉特征
data_and_splits: 十任务轮换，附表 5 ImageNet 微调后在另外五库训探针，预训练重叠未知
method_summary: 更新视觉编码器，约束原近邻结构并生成代理特征，另试少样本提示微调
practice: 同表测全量微调、LP-FT 和点对点约束
counterevidence: 附表 5 只约束邻域时 DINOv2 已有 +0.68 点，额外生成作用小
key_findings: 附表 5 DINOv2-B 的五任务均值变化，普通 −2.71、LP-FT −1.86、加完整约束 +0.85 点，未列差值区间
read_depth: full-text
evidence_loc: 选读 §3–4、表 1、图 3、附表 5，PMLR 原文及正式镜像
limitations: 朴素与其他行头初始化不同，重新训头用到目标监督
exception_note: P39 | AUTO | 主会同时测跨任务保留及训练开销
```

<a id="p40"></a>

```paper
title: Harnessing Vision Foundation Models for High-Performance, Training-Free Open Vocabulary Segmentation
year: 2025
venue: ICCV
venue_type: conference-main
url: https://openaccess.thecvf.com/content/ICCV2025/papers/Shi_Harnessing_Vision_Foundation_Models_for_High-Performance_Training-Free_Open_Vocabulary_Segmentation_ICCV_2025_paper.pdf
doi: 10.1109/ICCV51701.2025.02180
arxiv: 2411.09219
code: https://github.com/YuHengsss/Trident
track: neighbor
relevance: P40 C 直接复用 CLIP、DINO、SAM，P41 平行复查相邻问题
paper_category: general-algo
problem_and_setting: 大图分窗处理导致像素预测退步
data_and_splits: VOC、Context 等八口径验证集，标签背景口径重复，预训练接触未知
method_summary: 冻结三套模型，拼接特征后按 SAM 相关性聚合，用预测点框掩码精修
practice: 实测 ProxyCLIP 分辨率扫描及 MaskCLIP 上同相关性对照
counterevidence: 表 5 VOC21 只给预测掩码 58.3，低于无精修 64.5
key_findings: 表 1 固定 336 窗，短边 336→688 无背景 mIoU 79.7→70.0，表 3 同 Cos 34.1→40.6，未报区间
read_depth: full-text
evidence_loc: 选读表 1、3–5 与实现设置，CVF 正式论文 PDF
limitations: 分辨率按库设定，多模型多窗推理，无同预算端到端速度复核
exception_note: P40 | AUTO | 主会给出精修伤害与跨窗对照
```

<a id="p41"></a>

```paper
title: Looking Beyond the Window: Global-Local Aligned CLIP for Training-free Open-Vocabulary Semantic Segmentation
year: 2026
venue: CVPR
venue_type: conference-main
url: https://openaccess.thecvf.com/content/CVPR2026/papers/Lee_Looking_Beyond_the_Window_Global-Local_Aligned_CLIP_for_Training-free_Open-Vocabulary_CVPR_2026_paper.pdf
doi: unknown
arxiv: 2603.23030
code: https://github.com/2btlFe/GLA-CLIP
track: neighbor
relevance: P41 C 与 P40 共享 ProxyCLIP 起点，未核到直接重跑 P40
paper_category: general-algo
problem_and_setting: 窗口局部表征如何跨窗聚合
data_and_splits: 八种开放词表分割口径，CLIP ViT-B/16 和 DINO，预训练重叠未知
method_summary: 不更新权重，扩展键值，聚合参照并动态归一化
practice: 直接比较窗内注意力与扩展方案
counterevidence: 表 1 允许库别调参 CASS 44.4，高于默认方案 44.0
key_findings: 表 1 ProxyCLIP 与加 GLA 平均 mIoU 42.3 和 44.0，按库手调 44.3，未见区间
read_depth: full-text
evidence_loc: 选读 §4.2、§5.1、表 1–2、局限，CVF 正式论文 PDF
limitations: 部分消融多项同改，跨窗注意力的显存成本未拉齐，外部复评期短
exception_note: P41 | AUTO | 主会给出不依赖 SAM 的相邻验证
```

<a id="p42"></a>

```paper
title: AM-RADIO: Agglomerative Vision Foundation Model Reduce All Domains Into One
year: 2024
venue: CVPR
venue_type: conference-main
url: https://openaccess.thecvf.com/content/CVPR2024/papers/Ranzinger_AM-RADIO_Agglomerative_Vision_Foundation_Model_Reduce_All_Domains_Into_One_CVPR_2024_paper.pdf
doi: 10.1109/CVPR52733.2024.01187
arxiv: 2312.06709
code: https://github.com/NVlabs/RADIO
track: field
relevance: P42 C 以 CLIP、DINOv2、SAM 为教师，P43 同团队追问
paper_category: general-algo
problem_and_setting: 多任务共用编码器且输入分辨率可变
data_and_splits: 主模型用 DataComp-1B，表 3 改用 LAION-400M 学生实验，教师预训练重叠未知
method_summary: 冻结教师，学生及适配头匹配全局与局部特征
practice: 表 3 分开局部教师，图 4 检查分辨率
counterevidence: P43 图 2 检查零样本损失，P42 表 3 零样本未同步改善
key_findings: 表 3 无局部到双教师，ADE20K 41.18→48.13，零样本 75.77→74.85，未见差值区间
read_depth: full-text
evidence_loc: 选读 §4、表 1、3、7、图 4，CVF 正式论文 PDF
limitations: 误差突跳本身只测教师匹配，不能替代任务测试
exception_note: P42 | AUTO | 主会首次在本系列记录分辨率突变
```

<a id="p43"></a>

```paper
title: RADIOv2.5: Improved Baselines for Agglomerative Vision Foundation Models
year: 2025
venue: CVPR
venue_type: conference-main
url: https://openaccess.thecvf.com/content/CVPR2025/papers/Heinrich_RADIOv2.5_Improved_Baselines_for_Agglomerative_Vision_Foundation_Models_CVPR_2025_paper.pdf
doi: 10.1109/CVPR52734.2025.02094
arxiv: 2412.07679
code: https://github.com/NVlabs/RADIO
track: protocol
relevance: P43 C P42 同团队重建旧配方，另比较引入 SigLIP 的组合
paper_category: general-algo
problem_and_setting: 高分辨率分类与多教师能力保留
data_and_splits: DataComp1B，ImageNet 零样本、ADE20K 冻结探针、COCO 等，和 P42 共用数据源
method_summary: 多尺寸匹配教师，插值学生或裁教师特征，更新学生与投影
practice: 以 ViT-L 重建 ViT-H 原配方，检验切图替代
counterevidence: 表 1 B→C DocVQA 提升但 SAM COCO 75.49→74.19
key_findings: 表 1 A→B 零样本 78.35→81.21%，ADE20K 50.03→52.84，未见配对区间
read_depth: full-text
evidence_loc: 选读 §2.2、§3–4、图 2–5、表 1–2，CVF 正式论文 PDF
limitations: A 与三阶段日程不等步数，OpenAI CLIP 清单与 C 行标题有歧义
exception_note: P43 | AUTO | 主会把前作代理异常接到可用性与代价
```

<a id="p44"></a>

```paper
title: TIES-Merging: Resolving Interference When Merging Models
year: 2023
venue: NeurIPS
venue_type: conference-main
url: https://proceedings.neurips.cc/paper_files/paper/2023/hash/1644c9af28ab7916874f6fd6228a9bcf-Abstract-Conference.html
doi: 10.52202/075280-0310
arxiv: 2306.01708
code: https://github.com/prateeky2806/ties-merging
track: general
relevance: P44 C 以共享 CLIP 底座独立微调后的参数为输入，权重合并路线
paper_category: general-algo
problem_and_setting: 多任务部署尽量少保留独立模型
data_and_splits: CLIP 八个分类任务，两种尺寸，分有无验证集，预训练重叠未知
method_summary: 删小更新，按符号一致性合并保留项，原微调仍需执行
practice: 比较直接平均、任务算术、联合训练，另在语言同任务试集成
counterevidence: 表 3 WNLI 任务算术 59.2、本文 58.8
key_findings: 表 1 无验证集 ViT-B/32 直接平均 65.8、本文 72.4，联合训练 88.9，八任务均值，无区间
read_depth: full-text
evidence_loc: 选读方法及表 1、3，视觉全调与同任务多检查点
limitations: 未证独立底座可合，旧零样本未核
exception_note: P44 | AUTO | 主会对合并保留失败作可测比较
```

<a id="p45"></a>

```paper
title: TRACER: Persistent Regularization for Robust Multimodal Finetuning
year: 2026
venue: ICML
venue_type: conference-main
url: https://proceedings.mlr.press/v306/asadollahzadeh26a.html
doi: unknown
arxiv: 2605.29380
code: https://github.com/HesamAsad/TRACER
track: general
relevance: P45 C 独立表列 P37 与 P38，并对比静态与动态教师
paper_category: general-algo
problem_and_setting: 保留 CLIP 在图像分布变化时的分类能力
data_and_splits: ImageNet 训练，四种常见偏移，另表增 ObjectNet，预训练重叠未知
method_summary: 对比目标叠加按学生历史加权的教师蒸馏
practice: 直接比微调、LP-FT、静态蒸馏与多种约束
counterevidence: P38 附录表 4b 的 LP 头排序不同，日程与头设置未完全对齐
key_findings: 公开版表 2 B/16 四偏移准确率均值 FT 57.08±0.24、LP-FT 59.38±0.18、随机文本 62.70±0.14%，三种子标准差
read_depth: full-text
evidence_loc: PMLR 题录，公开稿选读 §5.2 表 1–4、附 E.3
limitations: LP-FT 两表原域分数不同，权重衰减正文和附录不一，终版 PDF 未逐项核，不据此推断机制
exception_note: P45 | AUTO | ICML 主会，保留同列多种基线及其协议疑点
```

<a id="p46"></a>

```paper
title: Faster Parameter-Efficient Tuning with Token Redundancy Reduction
year: 2025
venue: CVPR
venue_type: conference-main
url: https://openaccess.thecvf.com/content/CVPR2025/papers/Kim_Faster_Parameter-Efficient_Tuning_with_Token_Redundancy_Reduction_CVPR_2025_paper.pdf
doi: 10.1109/CVPR52734.2025.02810
arxiv: 2503.20282
code: unknown
track: protocol
relevance: P46 C 平行复用研究，直接测可调量与实际耗时，与 P36 的部署开销互补
paper_category: general-algo
problem_and_setting: 多任务适配，少参数仍有推理瓶颈
data_and_splits: 监督 ImageNet-21K ViT-B/16，VTAB-1K 各千例训练加验证，测试三组均值，上游重叠未知
method_summary: 冻结主干参数，训练适配器和键修正，第六层合并 token
practice: 直接比较线性、全调和多种适配器
counterevidence: 表3 简单二分匹配得到近同速度，取消梯度阻断损失更大
key_findings: 表1、2 单 A6000 LoRA 转合并版 75.7→75.6%，8.4→7.1 GB，2.62→2.10 ms/图，无差值区间
read_depth: full-text
evidence_loc: 选读 §4–5 表1–4 及补表6
limitations: 训练和推理批次 64、256，未复核旧任务保留或总 GPU 时
exception_note: P46 | AUTO | 主会在同设备区分存储与运行成本
```

<a id="p47"></a>

```paper
title: CROMA: Remote Sensing Representations with Contrastive Radar-Optical Masked Autoencoders
year: 2023
venue: NeurIPS
venue_type: conference-main
url: https://proceedings.neurips.cc/paper_files/paper/2023/hash/11822e84689e631615199db3b75cd0e4-Abstract-Conference.html
doi: 10.52202/075280-0241
arxiv: 2311.00566
code: https://github.com/antofuller/CROMA
track: field
relevance: P47 D 直接测 SatMAE，P48 外部评测其光学、雷达与联合输出
paper_category: general-algo
problem_and_setting: 地表覆盖分割要决定是否接入配准雷达
data_and_splits: SSL4EO 约百万对，DFC2020 训练 46152 验证 8874，96² 裁块，地理重叠未知
method_summary: 跨模态对比加掩码重建，冻结后拼接两路及联合表示再线性读出
practice: 与仅光学输入和上一代专用模型比较
counterevidence: P48 表 A3 作物分割反转
key_findings: 表 3–4 DFC2020 ViT-B 光学 46.67、联合 51.58 mIoU，未见差异区间
read_depth: full-text+code
evidence_loc: 选读 §4 表 3–4、附录，main 的 use_croma.py 中 PretrainedCROMA 的 modality 和 forward 返回，以及 pretrain_croma.py 两路重建和 logits 计算
limitations: 额外波段和读出宽度一起变化，未隔离目标贡献
exception_note: P47 | AUTO | 主会多传感器任务的正面原始对照
```

<a id="p50"></a>

```paper
title: R3M: A Universal Visual Representation for Robot Manipulation
year: 2023
venue: CoRL
venue_type: conference-main
url: https://proceedings.mlr.press/v205/nair23a.html
doi: unknown
arxiv: 2203.12601
code: https://github.com/facebookresearch/r3m
track: field
relevance: P50 D P51、P52、P60 直接评测的前代视觉权重
paper_category: general-algo
problem_and_setting: 少演示条件下从图像和本体信息预测动作
data_and_splits: Ego4D 预训练，Franka 和 Adroit 等，演示与训练视角分组，预训练重叠未知
method_summary: 时间对比、视频语言对齐和稀疏惩罚，冻结后训行为克隆
practice: 与同视频源 MoCo 比，对每个策略周期评估取优
counterevidence: P51 跨任务均值超越，P60 基于模型的强化学习有从头训反例
key_findings: 表 2 Franka 成功率 R3M 53.1 (2.7)、MoCo-Ego4D 42.0 (2.8)%，三策略种子，括号按原表
read_depth: full-text
evidence_loc: 选读行为克隆协议、图 4–5、表 1–2，CoRL 2022 届按 PMLR 205 正式出版 2023 记年
limitations: 任务、预算、视角混合汇总，反复在线取优难搬到实机
exception_note: P50 | AUTO | 机器人学习主会的前代底座，保留匹配视频源对照
```

<a id="p51"></a>

```paper
title: Where are we in the search for an Artificial Visual Cortex for Embodied Intelligence?
year: 2023
venue: NeurIPS
venue_type: conference-main
url: https://proceedings.neurips.cc/paper_files/paper/2023/hash/022ca1bed6b574b962c48a2856eb207b-Abstract.html
doi: 10.52202/075280-0031
arxiv: 2303.18240
code: https://eai-vc.github.io
track: field
relevance: P51 D 直接比 P50，P52 作者有重合，P60 外部检验
paper_category: general-algo
problem_and_setting: 依据模拟控制任务选择冻结表征
data_and_splits: Ego4D 加其他视频与 ImageNet，最大 560 万帧，CortexBench，部分同 P50 来源
method_summary: 沿用 MAE 配方训练 VC-1，冻结后学策略并比较适配
practice: 在同一基准比现成编码器、从头训练、不同数据组合
counterevidence: 图 4 R3M 在三个任务组胜，P52 实机排序再变
key_findings: 表 2、4 及正文平均成功率 VC-1 68.7、R3M 58.0、从头训 49.1%，跨基准均值无统一差值区间
read_depth: full-text
evidence_loc: 选读 §4–6、表 2–4、图 4、附录训练说明
limitations: 架构、数据和目标不同，平均不代替单动作
exception_note: P51 | AUTO | 主会对前代模型及静态图像加入训练作直接评测
```

<a id="p52"></a>

```paper
title: What Do We Learn from a Large-Scale Study of Pre-Trained Visual Representations in Sim and Real Environments?
year: 2024
venue: ICRA
venue_type: conference-main
url: https://ieeexplore.ieee.org/document/10610218
doi: 10.1109/ICRA57147.2024.10610218
arxiv: 2310.02219
code: unknown
track: protocol
relevance: P52 D P51 多名作者共同延伸，直接测 P50 与 P51
paper_category: general-algo
problem_and_setting: 实机不能反复挑选策略，模拟测试能否选对底座
data_and_splits: 三平台五任务，四任务有人类实机演示，导航单列，Franka 每任务三种子各十次
method_summary: 冻结视觉学策略，对齐演示数和末检查点，匹配仿真任务
practice: 直接比较旧基准、对齐仿真和硬件成功率
counterevidence: 图 4 实机训练与直接迁移仿真策略结果不同
key_findings: 表 I 取瓶 VC-1 Base/Large 83/43%，图 3 和 §IV-B 仿真与实机相关系数 −0.475 到 0.895，无区间
read_depth: full-text
evidence_loc: 选读公开稿 §III–IV、表 I、图 3–4，以 2024 IEEE ICRA 论文集目录核题名及作者，IEEE 落地页验证受限
limitations: 引言另报 0.929，口径未定，多个条件一起调整
exception_note: P52 | AUTO | 机器人主会实机结果使代理评测可直接受检
```

<a id="p53"></a>

```paper
title: 3D-MVP: 3D Multiview Pretraining for Manipulation
year: 2025
venue: CVPR
venue_type: conference-main
url: https://openaccess.thecvf.com/content/CVPR2025/papers/Qian_3D-MVP_3D_Multiview_Pretraining_for_Manipulation_CVPR_2025_paper.pdf
doi: 10.1109/CVPR52734.2025.02098
arxiv: unknown
code: https://jasonqsy.github.io/3DMVP
track: neighbor
relevance: P53 D 沿用 RVT 网络，多视角预训练，并行路线
paper_category: general-algo
problem_and_setting: 多视点 RGB-D 输入，预测抓手动作
data_and_splits: Objaverse、3D-FRONT 或 RLBench 预训练，RLBench 18 项、四台无噪相机，非实机
method_summary: 拆分编码与动作解码，遮 RGB 或全部通道预训练，再调策略
practice: 同架构去预训练及只换预训练资料
counterevidence: 表 2 用任务本身资料预训练已有 67.5%，无直接二维强基线
key_findings: 表 2 无预训练 62.9、Objaverse 全量遮 RGB 67.6、遮全通道 64.4%，未列区间
read_depth: full-text
evidence_loc: 选读 §4、表 1–2，CVF 正式论文 PDF
limitations: 仿真成功率不能推到实机和未见物体，差值可靠性未知
exception_note: P53 | AUTO | 主会分离结构拆分和预训练贡献
```

<a id="p54"></a>

```paper
title: SciVid: Cross-Domain Evaluation of Video Models in Scientific Applications
year: 2025
venue: ICCV
venue_type: conference-main
url: https://openaccess.thecvf.com/content/ICCV2025/papers/Hasson_SciVid_Cross-Domain_Evaluation_of_Video_Models_in_Scientific_Applications_ICCV_2025_paper.pdf
doi: 10.1109/ICCV51701.2025.02024
arxiv: 2507.03578
code: https://github.com/google-deepmind/scivid
track: neighbor
relevance: P54 D 外部测 VideoMAE、V-JEPA、图像编码器和简单缩图
paper_category: general-algo
problem_and_setting: 同样视频数据，行为识别与跟踪分别需要多少时序信息
data_and_splits: CalMS21 小鼠行为、FlyVsFly、STIR 等，STIR 无训练集，帧相邻泄漏未全面审计
method_summary: 按任务固定读出比较冻结底座，4DS-e 另试乱序训练读出
practice: 保留同一任务监督与缩图对照
counterevidence: 图 3 Digital Typhoon 乱序变化在噪声内，表 5 缩图在 STIR 强于 DINOv2-L
key_findings: 表 5 DINOv2-L/VideoMAE-L/V-JEPA-L 在 CalMS21 mAP 0.867/0.779/0.829，STIR 0.191/0.456/0.408，无区间
read_depth: full-text
evidence_loc: 选读 §3–5、图 3、表 1、2、5，CVF 正式论文 PDF
limitations: 不同模型不等算力，乱序实验不可代替每个模型的因果检验
exception_note: P54 | AUTO | 主会跨任务直接反查时序需求
```

<a id="p56"></a>

```paper
title: SubspaceAD: Training-Free Few-Shot Anomaly Detection via Subspace Modeling
year: 2026
venue: CVPR
venue_type: conference-main
url: https://openaccess.thecvf.com/content/CVPR2026/papers/Lendering_SubspaceAD_Training-Free_Few-Shot_Anomaly_Detection_via_Subspace_Modeling_CVPR_2026_paper.pdf
doi: unknown
arxiv: 2602.23013
code: https://github.com/CLendering/SubspaceAD
track: general
relevance: P56 D P55 的外部参照与同向异常复核
paper_category: general-algo
problem_and_setting: 质检部署需控制参照库且不能把错位视作正常
data_and_splits: MVTec-AD 与 VisA，一、二、四张正常参考，五次独立抽样，批量零样本另用全类测试集
method_summary: 冻结 DINOv2-G，聚合第 22–28 层，在正常特征拟合主成分并以残差判异
practice: 表 1 对 P55，补表单独强制旋转原本豁免的晶体管
counterevidence: 补表 7 换 DINOv3-7B 在 672 单参照 VisA 未见优势
key_findings: 补表 5 和 11 晶体管单参照原始/旋转图 AUROC 96.6±0.8/89.2±7.6，PRO 64.9±1.1/61.1±1.0%，五次标准差
read_depth: full-text
evidence_loc: 选读 §3–4、表 1–3、附录 A、B、D、G 表 5、7、10、11，CVF 正式论文及补充 PDF
limitations: 旧系统换了模型大小与先验，速度跨卡，未测生产阈值
exception_note: P56 | AUTO | 主会把一张示例推进到可复核类别损失
```

<a id="p59"></a>

```paper
title: Specialized Foundation Models Struggle to Beat Supervised Baselines
year: 2025
venue: ICLR
venue_type: conference-main
url: https://proceedings.iclr.cc/paper_files/paper/2025/hash/ffa1301939cc707d6e986e6c4124340b-Abstract-Conference.html
doi: unknown
arxiv: 2411.02796
code: https://github.com/ritvikgupta199/DASHA
track: general
relevance: P59 D 直接重测 P47、SatMAE、DOFA 等并提高监督基线调参力度
paper_category: general-algo
problem_and_setting: 要决定标注充足或较少时是否采用大底座
data_and_splits: GeoBench 五项加四项卫星分类，20% 子集与全量，部分上游重叠未排除
method_summary: 对监督网络搜索卷积核与膨胀率，并对基础模型微调选参
practice: 传统 CNN 直接用与优化后结论不同
counterevidence: 表 19 20% 时 DOFA-L 比监督流程高 74.26 对 71.49
key_findings: 表 2 监督 77.85、CROMA-L 78.03、DOFA-L 78.80，准确率与 mAP 聚合，未给统一差值区间
read_depth: full-text
evidence_loc: 选读 §4.2、§5、表 2、18、19
limitations: 调参时数有估算，不含上游训练，非分割验证
exception_note: P59 | AUTO | 主会用强常规对照修正弱基线造成的专用化论证
```

<a id="p60"></a>

```paper
title: The Surprising Ineffectiveness of Pre-Trained Visual Representations for Model-Based Reinforcement Learning
year: 2024
venue: NeurIPS
venue_type: conference-main
url: https://proceedings.neurips.cc/paper_files/paper/2024/hash/39b1126cdba0a37986fa14f568471ae8-Abstract-Conference.html
doi: 10.52202/079017-1036
arxiv: 2411.10175
code: unknown
track: general
relevance: P60 D 独立测 P50、P51 与通用权重，改变为基于模型的强化学习
paper_category: general-algo
problem_and_setting: 可在模拟器交互时冻结视觉底座能否节省样本
data_and_splits: DMC、ManiSkill2 与 Miniworld，ManiSkill2 对象与位置配置 80/20，DMC 三百万步
method_summary: DreamerV3、TD-MPC2 接冻结编码器，对照从头学卷积表征
practice: 直接比冻结策略，DMC 上限于特定算法和采样量
counterevidence: 图 4 VC-1 是跨环境仍较强的例外，P52 的少演示实机协议不同
key_findings: 图 3 DMC 从头训练的样本效率高于被测冻结特征，DreamerV3 每组合六种子附标准差带，未从图估读值
read_depth: full-text
evidence_loc: 选读图 1–4、实验协议与附录 A.1，NeurIPS 正式 PDF
limitations: 无实机闭环，同步训练与冻结的容量和信息不同
exception_note: P60 | AUTO | 主会独立检验强从头训练基线
```

<a id="p71"></a>

```paper
title: MuViT: Multi-Resolution Vision Transformers for Learning Across Scales in Microscopy
year: 2026
venue: CVPR
venue_type: conference-main
url: https://openaccess.thecvf.com/content/CVPR2026/papers/Mantes_MuViT_Multi-Resolution_Vision_Transformers_for_Learning_Across_Scales_in_Microscopy_CVPR_2026_paper.pdf
doi: unknown
arxiv: 2602.24222
code: https://github.com/weigertlab/muvit
track: neighbor
relevance: P71 E 与 P69 平行，沿用 MAE 训练思想，直接干预跨尺度坐标
paper_category: med-algo
problem_and_setting: 小视野可识别对象但无法确定它在全局结构中的类别
data_and_splits: 合成训练 1,638、验证 220、测试 190 图。鼠肾 KPIS 30/8/12 整片。另测鼠脑，未逐例审计预训练暴露
method_summary: 多尺度嵌套取景，按物理坐标编码，MAE 总掩码率 75%，接分割头或冻结线性探针
practice: 保持双输入故意改错坐标，另比较同头单尺度
counterevidence: 表 1 细尺度重建对错误坐标的敏感性较低，表 5 HIPT 无本集预训练
key_findings: 表 2 合成双尺度正确与错误坐标 mDSC .9538/.3864，单尺度 .5003。表 4 鼠肾双尺度 .8958 单尺度 .8492
read_depth: full-text+code
evidence_loc: CVF 主会正文选读 §4、表 1–5，代码库 README 的 bbox 和 compute_features()
limitations: 合成标签依赖全局结构，真实分割未把域、算力和对齐贡献全拆开
exception_note: P71 | AUTO | CVPR 主会，错位对照直接挑战多看一张就有效的解释
```

<a id="p72"></a>

```paper
title: Intervention-Aware Multiscale Representation Learning from Imaging Phenomics and Perturbation Transcriptomics
year: 2026
venue: CVPR
venue_type: conference-main
url: https://openaccess.thecvf.com/content/CVPR2026/papers/Chen_Intervention-Aware_Multiscale_Representation_Learning_from_Imaging_Phenomics_and_Perturbation_Transcriptomics_CVPR_2026_paper.pdf
doi: unknown
arxiv: 2604.22832
code: unknown
track: field
relevance: P72 E 与 P64 平行，比较 DINO、MAE 及引入额外监督的路线
paper_category: med-algo
problem_and_setting: 图像推理条件下，识别新处理和恢复已知关联的排序可不同
data_and_splits: CPG-Pilot、RxRx3、CPG-12。任务 1 按干预拆，任务 2 用全部特征与已知关联评估，转录组按细胞系和化合物弱配对
method_summary: 训练阶段额外引入分子表征、转录组与处理元数据的教师，视觉学生推理只用图像
practice: 400 轮，验证 kNN 选模，比较直接对齐和教师是否经适配
counterevidence: 表 3 RxRx3 ViT 直接药物对齐 AP .252 低于 DINO .300，而表 2 单样本迁移方向相反
key_findings: 表 2 50 次运行，ViT RxRx3 Top-1 为 DINO 4.82%、CL(D) 5.16%、TIDE 5.62%。表 3 报告 100 随机种子，TIDE AP .317
read_depth: full-text
evidence_loc: CVF 正文选读 §4.1–4.5、图 3、表 2–4。首页脚注链接的 README 指向 ICCV 2025 另文
limitations: 配对量和图像量联动，目标关联检索不等于证明机制。未核实与该文匹配的源码
exception_note: P72 | AUTO | CVPR 主会，能区分单样本分类和跨扰动关系检索
```

<a id="p77"></a>

```paper
title: Making the Most of Text Semantics to Improve Biomedical Vision–Language Processing
year: 2022
venue: ECCV
venue_type: conference-main
url: https://www.ecva.net/papers/eccv_2022/papers_ECCV/html/1557_ECCV_2022_paper.php
doi: 10.1007/978-3-031-20059-5_1
arxiv: 2204.09817
code: https://github.com/microsoft/hi-ml/tree/main/hi-ml-multimodal
track: field
relevance: P77 F BioViL 发布并创建 MS-CXR，P78 比较其全局版
paper_category: med-algo
problem_and_setting: 胸片加真实报告短语，用区域框评价图文对应
data_and_splits: MIMIC-CXR v2 正位且有印象段，14.67 万训练、2.22 万验证，作者声明下游留出。MS-CXR 1,153 对
method_summary: CXR-BERT 与视觉编码器对比学习，比较全局及加入局部对齐版本
practice: 即使全局训练也能由短语与局部特征相似度定位
counterevidence: P78 表 6 对比度升而重合下降，未列局部加强版
key_findings: 表 5 四种子 CNR 全局 1.027±.02，BioViL-L 1.142±.04，GLoRIA .930±.03
read_depth: full-text
evidence_loc: ECVA 正式正文选读 §2.2、§3、§4 数据与表 4–5。仓库首页仅核入口
limitations: 测试短语已提供目标，框内外对比不能代替诊断
exception_note: P77 | AUTO | ECCV 主会，原始对照可核实省略的强版本
```

<a id="p82"></a>

```paper
title: MemSAM: Taming Segment Anything Model for Echocardiography Video Segmentation
year: 2024
venue: CVPR
venue_type: conference-main
url: https://ieeexplore.ieee.org/abstract/document/10656025
doi: 10.1109/CVPR52733.2024.00919
arxiv: unknown
code: https://github.com/dengxl0520/MemSAM
track: neighbor
relevance: P82 F 采用 SAMUS 组件并测 P79，P83 有共同作者
paper_category: med-algo
problem_and_setting: 心超视频只提供两端标签时减少逐帧交互
data_and_splits: CAMUS 500 例 7/1/2，Semi 训练用两端，完整标注测试，EchoNet 原切分，10 帧端点已知
method_summary: 首帧前景随机点，后续记忆提示，SAM 部分更新图像编码器，其他部分继承冻结
practice: 去点、去记忆、去记忆增强分别测试
counterevidence: P83 同名 CAMUS-Semi 改成只测两端，不直接作后续复现
key_findings: 表 3 mDice 全部 93.31，去点 93.17，去记忆提示 91.11，未报此表种子区间
read_depth: full-text+code
evidence_loc: CVF 正文选读 §3、§4.1–4.4、表 3。test_video.py 的 point_numbers、EchoVideoDataset、get_eval
limitations: 已知端点，未实测人给点。不能把视频收益解释成节省实际总工时
exception_note: P82 | AUTO | CVPR 主会，提示和时序记忆分开消融
```

<a id="p83"></a>

```paper
title: Semi-supervised Echocardiography Video Segmentation via Anchor Semantic Awareness and Continuous Pseudo-label Reforging
year: 2026
venue: CVPR
venue_type: conference-main
url: https://openaccess.thecvf.com/content/CVPR2026/papers/Fang_Semi-supervised_Echocardiography_Video_Segmentation_via_Anchor_Semantic_Awareness_and_Continuous_CVPR_2026_paper.pdf
doi: unknown
arxiv: unknown
code: https://github.com/YunPeng-Fang/EchoForge
track: neighbor
relevance: P83 F 与 P82 共享 Wu、Qin，直接比较且改协议，非权重继承
paper_category: med-algo
problem_and_setting: 只标两端能否改善序列中间帧学习
data_and_splits: CAMUS 和 EchoNet-Dynamic 均 7/1/2，10 帧、端点已知，Semi 仅评两端、Full 测全帧
method_summary: 从预训练 ResNet50 开始，融合锚帧信息并筛选伪标签，监督与未标帧联合优化
practice: 与 MemSAM 等直接比，消融伪标签步骤
counterevidence: 表 1 Full 为 94.36，未给所有对手同条件 Full 的结果
key_findings: 表 1 CAMUS-Semi 本文 94.89，MemSAM 93.26。表 3 第 III 至 IV 行 93.43→94.89，无跨种子区间
read_depth: full-text
evidence_loc: CVF 论文选读 §4.1–4.4、表 1、3、6
limitations: 作者仓库仅见待发布说明。原 P82 测试范围不同，未见相同分组和提示再复跑的外部核查
exception_note: P83 | AUTO | CVPR 主会，显示同名评测协议的实际变化
```

<a id="p85"></a>

```paper
title: DinoBloom: A Foundation Model for Generalizable Cell Embeddings in Hematology
year: 2024
venue: MICCAI
venue_type: conference-main
url: https://papers.miccai.org/miccai-2024/230-Paper3584.html
doi: 10.1007/978-3-031-72390-2_49
arxiv: 2404.05022
code: https://github.com/marrlab/DinoBloom
track: field
relevance: P85 E 只作末尾关系核验，沿用 P08 权重
paper_category: med-algo
problem_and_setting: 细胞表征既供细胞分类也供患者多实例分型
data_and_splits: 多队列汇集，Acevedo 留出于表征预训练，BMC 与 AML 划分，后者按患者
method_summary: 预训练 DINOv2 多尺寸检查点继续自监督训练，去全局局部裁剪损失
practice: 表2–3直接测 DINOv2、ResNet、Phikon、CTransPath
counterevidence: P86 引用但未同协议检验。外部集同名不可比
key_findings: 表2 Acevedo 线性 wF1 原B 87.8→90.7%，未见该格 CI，AML 另有五折
read_depth: full-text
evidence_loc: 选读 §2–3，图1、表1–3，另查官方仓库说明
limitations: AML 建模患者数与训练部分有别，局部损失未独立消融
exception_note: P85 | AUTO | MICCAI 主会，明确领域继续预训练和两级任务
```

<a id="p86"></a>

```paper
title: SF-DINO: Spatial-Frequency Adapted Foundation Model for Multiple Myeloma Diagnosis
year: 2026
venue: MICCAI
venue_type: conference-main
url: https://papers.miccai.org/miccai-2026/0950-Paper0787.html
doi: 10.1007/978-3-032-38098-2_59
arxiv: unknown
code: https://github.com/yzygit1230/SF-DINO
track: neighbor
relevance: P86 E P85 为背景引文7，直接采用 P09
paper_category: med-algo
problem_and_setting: 六类骨髓单细胞形态识别，未测患者诊断
data_and_splits: 6961 张裁图，分层五折，患者不可追踪。Acevedo 3∶1∶1 再训练八分类
method_summary: 冻结 DINOv3 ViT-B，适配空间、频率和分类端
practice: 表1 比六种含 DINOv3，表2组件消融，表3 无 P85
counterevidence: 表3 RMT F1 为94.71%，缺 P85 直接测试，§3.5 报差与表不合
key_findings: 五折表1 原DINOv3/完整 F1 82.13±8.73/87.13±4.93%，表3 重训93.51/94.91%，差1.40点
read_depth: full-text+code
evidence_loc: 选读会议PDF第2、4、6–9页及公开答辩。train_5fold.py 255–292，model/SFDINO.py 86–93，model/dinov3/models/vision_transformer.py 346–367
limitations: 没有患者隔离证据，代码 AdamW 与论文 Adam 不一致，本地检查点未核
exception_note: P86 | AUTO | MICCAI 主会，分清背景引用与真正加载的权重
```

### FULL　25 篇

<a id="p08"></a>

```candidate
title: DINOv2: Learning Robust Visual Features without Supervision
year: 2024
venue: TMLR
venue_type: journal
url: https://openreview.net/forum?id=a68SUt6zFt
doi: unknown
arxiv: 2304.07193
code: https://github.com/facebookresearch/dinov2
track: protocol
relevance: P08 A/B/C/D 整合 P05、P07，P09 同系列，P19 外部复训
paper_category: general-algo
problem_and_setting: 同一预训练要服务分类、检索与分割，怎样决定策划是否划算
data_and_splits: IN22k 与同源随机142M、LVD-142M。对验证测试做近重清理，原始池未完整开放
method_summary: 新训大教师，分开全图和掩码头，对小模型另做蒸馏
practice: 分表复现 iBOT、切换数据源、消融 KoLeo 和掩码项
counterevidence: 同量未策划数据在 ADE 更高，P17 示规模还受任务影响
key_findings: 表2 同步数随机与策划，iNat18 68.0/82.3%，ADE mIoU 48.5/47.7，未报区间
read_depth: full-text
evidence_loc: 选读期刊版§3、§6表1–3、图4–5，2023首发，期刊PDF页眉2024
limitations: 配方表和数据表容量不同，不能拼四格
exception_note: P08 | FULL | 保留同源等量反向结果和跨任务消融
```

<a id="p09"></a>

```candidate
title: DINOv3
year: 2026
venue: TMLR
venue_type: journal
url: https://openreview.net/forum?id=2NlGyqNjns
doi: unknown
arxiv: 2508.10104
code: https://github.com/facebookresearch/dinov3
track: field
relevance: P09 A/B/C 继承 P08 的目标，重训再用本轮早期检查点作教师
paper_category: general-algo
problem_and_setting: 长训后分类改善但冻结分割退化，影响交付时点
data_and_splits: LVD-1689M 训练，IN1K、VOC、ADE20K、NYU，不主张全池逐图可复核
method_summary: 7B 主训后按早期教师图块 Gram 关系继续优化，另做分辨率适配与蒸馏
practice: 直接追轨迹、切换教师时点及分辨率、短跑比较寄存器
counterevidence: 图9b 晚教师双尺度仍达54.9，正式补图20b 寄存器未提高该次 ADE
key_findings: v1图9b ADE 50.3→53.6→55.7，IN1K 88.2→88.0→88.0%，无区间
read_depth: full-text
evidence_loc: 选读2025-08-13 v1 §3–5图5–11及2026期刊补件§B图20、§C.5图21及训练配置，送审稿图10b与表3
limitations: 同期改损失权重，额外教师成本，未见同规格独立复跑
exception_note: P09 | FULL | 期刊补件将图块极值、通道极值与长训退化分开
```

<a id="p15"></a>

```candidate
title: DataComp: In search of the next generation of multimodal datasets
year: 2023
venue: NeurIPS (Datasets and Benchmarks Track)
venue_type: unknown
url: https://proceedings.neurips.cc/paper_files/paper/2023/hash/56332d41d55ad7ad8024aac625881be7-Abstract-Datasets_and_Benchmarks.html
doi: 10.52202/075280-1179
arxiv: 2304.14108
code: https://github.com/mlfoundations/datacomp
track: protocol
relevance: P15 A/C 评测设计，P16 复用数据池
paper_category: general-algo
problem_and_setting: 预算给定时比较图文数据筛选，避免把抽样次数当独立图像量
data_and_splits: Common Crawl 至12.8B候选，评测近重过滤，38测试集，筛选利用 ImageNet 训练图
method_summary: 固定每档 CLIP 配方，改变选入子集，反复采满预算
practice: 直接比较不筛、CLIP 分数及交集，另设外部数据路
counterevidence: P16 同中档池加大总采样后宽筛胜
key_findings: 表3 medium累计128M，38集均值0.258/0.328/0.328，ImageNet后两者0.273/0.297，主表无区间
read_depth: full-text
evidence_loc: 选读正式特殊轨道详情页、§3–5、表2–3、图2
limitations: 跨档网络或总采样变，数据教师成本另计
exception_note: P15 | FULL | 特殊轨道不可替代的同池协议及分任务直接结果
```

<a id="p30"></a>

```candidate
title: BiVLC: Extending Vision-Language Compositionality Evaluation with Text-to-Image Retrieval
year: 2024
venue: NeurIPS Datasets and Benchmarks Track
venue_type: unknown
url: https://proceedings.neurips.cc/paper_files/paper/2024/hash/b8b93c48f5bfa385d071342089d70422-Abstract-Datasets_and_Benchmarks_Track.html
doi: 10.52202/079017-3232
arxiv: 2406.09952
code: https://github.com/IMirandaM/BiVLC
track: neighbor
relevance: P30 B C 外部复评 P26、P27，另考文字找图
paper_category: general-algo
problem_and_setting: 单向图找文通过不能保证双向关系一致
data_and_splits: 由 SugarCrepe 扩充图文，11,732 个方向性检索例，含合成图，非独立组数
method_summary: 两图两句双向联合判对，增加额外图训练，测合成识别捷径
practice: 复测已发布模型并加入普通 COCO 微调对照
counterevidence: 表5 能识别合成图仍难通过整组，不能排除其他捷径
key_findings: 表2 同为151M，CLIPCOCO/NegCLIP 的 SugarCrepe 84.66/85.64，Group 60.96/58.75%，未见区间
read_depth: full-text
evidence_loc: 选读 §4–6 表1–5、附录数据与代码说明
limitations: 合成图、任务与口径改变，未检验 P29 全部变体
exception_note: P30 | FULL | 专轨中不可替代的方向反转、合成检验与额外训练信号的完整研究
```

<a id="p48"></a>

```candidate
title: PANGAEA: Assessing Geospatial Foundation Models Capabilities through a Global and Inclusive Benchmark
year: 2026
venue: IEEE Geoscience and Remote Sensing Magazine
venue_type: journal
url: https://ieeexplore.ieee.org/document/11272118
doi: 10.1109/MGRS.2025.3628194
arxiv: 2412.04204
code: https://github.com/VMarsocci/pangaea-bench
track: protocol
relevance: P48 D 外部团队直接测 P47 及 DOFA、Prithvi 等，沿用公开稿附录定位
paper_category: general-algo
problem_and_setting: 作物分割有光学与雷达，需选用传感器和时间融合
data_and_splits: PASTIS-R 法国 2433 影像块，每序列留六时相，具体地点泄漏未排除
method_summary: 冻结编码器，切换模态与时间融合，接 UPerNet
practice: 同一底座测只用一种输入和多输入
counterevidence: 表 A3 简单监督 ViT 光学 38.53 接近 CROMA 光学 38.51，未检验等效
key_findings: 公开稿表 A3 L-TAE 光学 38.51、联合 32.32、雷达 21.61 mIoU，表 A5 10% 光学 37.24、联合 32.80，无区间
read_depth: full-text
evidence_loc: 选读 2024 公开稿 §4、附表 A3–A5，核官方仓库 README 题录与 2.0 修复项
limitations: IEEE 落地页验证受限，卷期与 DOI 交叉核作者仓库及期刊索引，2025 上线、2026 卷期，未逐格比对终版
exception_note: P48 | FULL | 缺它会丢失同一地块、模型和时间头下联合传感器反向证据
```

<a id="p55"></a>

```candidate
title: AnomalyDINO: Boosting Patch-Based Few-Shot Anomaly Detection with DINOv2
year: 2025
venue: WACV
venue_type: conference-main
url: https://openaccess.thecvf.com/content/WACV2025/papers/Damm_AnomalyDINO_Boosting_Patch-Based_Few-Shot_Anomaly_Detection_with_DINOv2_WACV_2025_paper.pdf
doi: 10.1109/WACV61041.2025.00136
arxiv: 2405.14529
code: https://github.com/dammsi/AnomalyDINO
track: protocol
relevance: P55 D P56 直接参照，检查正常库改变如何改变异常定义
paper_category: general-algo
problem_and_setting: 少量合格图，方向可能本身就是缺陷标签
data_and_splits: MVTec-AD、VisA 按产品类别取正常参照，测试图共用，预训练接触未知
method_summary: 冻结 DINOv2-S，旋转正常参照并按局部最近邻距离聚合
practice: 直接比较统一预处理与按类选旋转，含同图示例
counterevidence: P56 附表 5、11 在另一判异规则复现方向敏感损害
key_findings: 附录 C 图 11 螺丝单参照 448 像素旋转 AUROC 65.6→89.2%，三次，图 13 错位晶体管方向相反
read_depth: full-text
evidence_loc: 选读 §3–4、表 2–3、补表 6 及补图 11、13
limitations: 单张漏检不能估计频率，缺生产阈值
exception_note: P55 | FULL | 保留螺丝收益和同一晶体管漏检的成对图证，供后续独立量化
```

<a id="p57"></a>

```candidate
title: Lost in the Middle: How Language Models Use Long Contexts
year: 2024
venue: Transactions of the Association for Computational Linguistics
venue_type: journal
url: https://aclanthology.org/2024.tacl-1.9/
doi: 10.1162/tacl_a_00638
arxiv: 2307.03172
code: unknown
track: neighbor
relevance: P57 D 与 P40 类比，改变输入组织检验已有证据的可用性
paper_category: general-algo
problem_and_setting: 长文本内定位证据和回答问题
data_and_splits: 自然问答 2655 个筛选问题，合成 75、140、300 对键值各 500 例，预训练暴露未知
method_summary: 不更新模型，调整证据位置，在数据前后都放查询
practice: 长输入可接收不保证中间证据可用，直接比较无文档
counterevidence: 图 9 多文档问答未得到合成检索同幅增益
key_findings: §4.2 GPT-3.5-Turbo 16K 三百对键值最差位置 45.6%，重复查询后 100%，无区间
read_depth: full-text
evidence_loc: 选读 §2–4，表 1、图 7、9，ACL 正式 PDF
limitations: 模型版本固定，不能跨模态直接移植结论
exception_note: P57 | FULL | 少了它会丢失同一提示干预在精确查找成功、在复杂问答受限的对照
```

<a id="p58"></a>

```candidate
title: When GeoFMs Meet VHR: Benchmarking Foundation Models on Very High Resolution Earth Observation Imagery
year: 2026
venue: arXiv
venue_type: preprint
url: https://arxiv.org/abs/2611.08003
doi: unknown
arxiv: 2611.08003
code: unknown
track: protocol
relevance: P58 D 独立测新通用和专用权重，直接续训 DINOv3-L
paper_category: general-algo
problem_and_setting: 高分辨率识别、检测及稠密预测，比较标注预算
data_and_splits: 十库，10% 和全量标注，七源 1018163 个非重叠 RGB 块，按来源地域排查但残留风险
method_summary: 先冻结 Transformer 1000 步再解冻，DINO 与掩码目标，四项开发集选约 2000 步
practice: 同初始化续训前后、三个解码种子另加三个续训种子
counterevidence: 表 IX 10% NZ Cattle，专用 SkySense 仍有 75.6±0.7
key_findings: 表 IX 续训前后 NZ Cattle mAP@50 59.1±2.0 到 67.0±2.8，表 X 固定解码三次续训综合 64.8±0.2
read_depth: full-text
evidence_loc: 选读 §VI–VIII，表 VII–X
limitations: 无等步自然图续训，ImageNet 指标参与选参，新稿缺独立复跑
exception_note: P58 | FULL | 分开头与续训波动，直接比较强更新权重和高分辨率续训
```

<a id="p61"></a>

```candidate
title: Learning representations for image-based profiling of perturbations
year: 2024
venue: Nature Communications
venue_type: journal
url: https://doi.org/10.1038/s41467-024-45999-1
doi: 10.1038/s41467-024-45999-1
arxiv: unknown
code: https://github.com/cytomining/DeepProfiler
track: general
relevance: P61 E 先导诊断，P63 直接测试其 CP-CNN
paper_category: med-algo
problem_and_setting: 以单细胞预测处理身份选模型，验证可能高估跨孔价值
data_and_splits: BBBC037、022、036。留细胞或留板，每种处理留两个重复孔，处理类别不隔离
method_summary: 训练弱监督 CNN，孔级特征据阴性对照作正则白化，再匹配处理
practice: 直接对比两种切分及前后处理
counterevidence: P62 图 5 在 JUMP 传统特征上白化落后于基线
key_findings: 图 2B–D 预任务 F1 明显分离，校正后匹配近似。图 6B 平均 mAP 相对约增 50%，原文概数
read_depth: full-text
evidence_loc: 正文选读图 2、6、表 1、批次校正及代码可用性段，补图 5 依正文
limitations: 预任务和下游指标不同，未证实每种生物信息均保留
exception_note: P61 | FULL | 切换验证单位后同时复查下游，给出代理任务误导的实验
```

<a id="p62"></a>

```candidate
title: Evaluating batch correction methods for image-based cell profiling
year: 2024
venue: Nature Communications
venue_type: journal
url: https://doi.org/10.1038/s41467-024-50613-5
doi: 10.1038/s41467-024-50613-5
arxiv: unknown
code: https://github.com/carpenter-singh-lab/2023_Arevalo_BatchCorrection
track: protocol
relevance: P62 E 与 P61 有共同作者，P64 使用相关资源
paper_category: med-domain
problem_and_setting: 跨实验室组库既需去批次也需保留重复关系
data_and_splits: JUMP，按孔汇总 4,762 个 CellProfiler 特征。场景 5 含 82,412 种化合物、5 室、60 批
method_summary: 比较十种校正，分别统计四类去批次和六类生物保留指标
practice: 检验同型显微镜、多设备及稀少重复场景
counterevidence: P61 图 6 的白化优势限另一特征与任务
key_findings: 图 5 对照场景 2 后去批次指标更易受损。图 6 Seurat CCA 去批次居前，Harmony 也有较高生物保留指标
read_depth: full-text
evidence_loc: 正文选读场景 2–5，图 3–6、特征预处理
limitations: 场景改变多个因素，重复不代表机制或疗效
exception_note: P62 | FULL | 展示同一批次效应在两种评价标准上的分离
```

<a id="p63"></a>

```candidate
title: Cell-DINO: Self-supervised image-based embeddings for cell fluorescent microscopy
year: 2025
venue: PLOS Computational Biology
venue_type: journal
url: https://doi.org/10.1371/journal.pcbi.1013828
doi: 10.1371/journal.pcbi.1013828
arxiv: unknown
code: https://github.com/facebookresearch/dinov2/blob/main/docs/README_CELL_DINO.md
track: field
relevance: P63 E 复用自蒸馏配方，直接比较 P61 与 OpenPhenom、SubCell
paper_category: med-algo
problem_and_setting: 从单细胞荧光表征预测化合物作用机制
data_and_splits: HPA 与 Cell Painting 分开训练，后者用五项研究子集，LINCS 1,571 种药物的最高浓度及阴性对照，身份重叠未逐项核实
method_summary: Cell Painting 使用 ViT-S/8 丢弃局部裁剪，保留教师，按视野孔处理汇总，比较有无孔级白化
practice: 同一表征保留或去掉校正，测 MoA 分类
counterevidence: 表 4 未校正时 SubCell 6.18 高于 Cell-DINO 5.48。P64 限制跨任务推断
key_findings: 表 4 十次实验，PR-AUC 原表尺度有无校正 7.67±0.29 对 5.48±0.33，CP-CNN 7.32±0.21 对 5.54±0.17
read_depth: full-text+code
evidence_loc: 选读图 7、表 3–4、Cell Painting evaluation protocol。作者 README_CELL_DINO.md 的 HPAone 训练与线性评测命令
limitations: 十次实验非十项独立研究。未核 LINCS 逐折去重。2025-12-29 正式上线
exception_note: P63 | FULL | 同条件四种表征的校正开关和绝对读数
```

<a id="p64"></a>

```candidate
title: Advancing morphological profiling with self-supervised learning through comparative insights into representation learning of cellular perturbations
year: 2026
venue: Nature Methods
venue_type: journal
url: https://doi.org/10.1038/s41592-026-03270-z
doi: 10.1038/s41592-026-03270-z
arxiv: unknown
code: https://github.com/johnsonandjohnson/DeepCellMorpho
track: protocol
relevance: P64 E 不同团队在 JUMP 上直接测自监督和经典特征，平行于 P63
paper_category: med-algo
problem_and_setting: 跨批找同药和找同靶异药，对选模要求不同
data_and_splits: 7 个来源 353,607 孔、119,876 种化合物预训练，来源 6 整体留出（246 块板、13 批）。JUMP–Target2 另测同靶。HepG2 跨站点
method_summary: 基准 ViT-B/16 400 轮，另测跨批正对和增强，冻结后对照白化、按板 MAD、Harmony
practice: 比较经典特征、掩码、自蒸馏和混合目标，额外使用负对照、板及批次统计
counterevidence: 图 2 生物相关性未普遍显著提升。表 1 经典特征超过 MAE-B/16 的两重复场景
key_findings: 表 1 留来源 6 两重复 669 种，DINOv2-B/16 mAP 3.03%→13.72%，跨批训练校正后 15.39%，未给种子区间
read_depth: full-text
evidence_loc: 选读图 1–4、表 1、Methods 的 Experimental settings 与 PNSB、NSCB 段。补充消融只据正文
limitations: 未控制全部孔位。单源九视野、多源一视野，同轮数不同总采样。2026-10-29 上线
exception_note: P64 | FULL | 同一基准分离训练采样、后处理与生物学终点的贡献
```

<a id="p65"></a>

```candidate
title: Segment Anything for Microscopy
year: 2025
venue: Nature Methods
venue_type: journal
url: https://doi.org/10.1038/s41592-024-02580-4
doi: 10.1038/s41592-024-02580-4
arxiv: unknown
code: https://github.com/computational-cell-analytics/micro-sam
track: neighbor
relevance: P65 E 显微任务微调 SAM，直接评测 CellPose 和 TrackMate
paper_category: med-algo
problem_and_setting: 分割与跟踪标注能否同时提速并保持质量
data_and_splits: LIVECell 官方测试，亮场类器官独立测试，荧光序列每三帧取一，任务间非同一对象
method_summary: 训练交互分割与自动实例分割，另有用户数据微调及人工修订
practice: 同时比默认、通用、专用和人工工作流
counterevidence: 图 6a 默认 SAM 交互质量优于光镜通用版，6c 行为反转
key_findings: 图 6a 五人，微调后两工具时间和质量近似。6c 单人追踪相对 TrackMate 更慢、质量较高
read_depth: full-text
evidence_loc: 选读图 2、3、6，User studies。勘误 10.1038/s41592-025-02745-9 涉及作者与单位
limitations: 小样本，自动初始化与手工纠错量有别
exception_note: P65 | FULL | 按对象记录交互代价并揭示默认权重可胜出
```

<a id="p66"></a>

```candidate
title: Towards a general-purpose foundation model for computational pathology
year: 2024
venue: Nature Medicine
venue_type: journal
url: https://doi.org/10.1038/s41591-024-02857-3
doi: 10.1038/s41591-024-02857-3
arxiv: 2308.15474
code: https://github.com/mahmoodlab/UNI
track: field
relevance: P66 E UNI 发布，P67、P68、P69 直接评估
paper_category: med-algo
problem_and_setting: 切块权重跨组织迁移，内部留出是否掩盖外部失败
data_and_splits: Mass-100K 约 10 万 H&E 切片，TCGA 开发聚合器。自有训练数据未完全公开
method_summary: 按 DINOv2 路线预训练后提块特征，比较多实例聚合与其他读出
practice: 明确检查其他底座上游使用 TCGA 的情形
counterevidence: P68 图 3 病理与通用组没有普遍显著差异
key_findings: 非小细胞肺癌分型 TCGA→CPTAC，REMEDIS 平衡准确率 97.3%→79.0%，UNI 94.7%→96.3%，非配对人群，未提取差值区间
read_depth: full-text+code
evidence_loc: 选读 PMC11403354 图2图注、数据污染段对补表23、31–32的说明及 Methods 的 NSCLC 划分，另查早期稿。uni/get_encoder/get_encoder.py 的 UNI、UNI2-h 权重分支
limitations: 早期题名 A General-Purpose Self-Supervised Model for Computational Pathology。数字按发表版本对应的公开正文，未逐格重读期刊补表，队列与上游接触混杂
exception_note: P66 | FULL | 主动测量预训练可能接触的内部评测和外部评测反转
```

<a id="p67"></a>

```candidate
title: Benchmarking foundation models as feature extractors for weakly supervised computational pathology
year: 2026
venue: Nature Biomedical Engineering
venue_type: journal
url: https://doi.org/10.1038/s41551-025-01516-3
doi: 10.1038/s41551-025-01516-3
arxiv: unknown
code: https://doi.org/10.5281/zenodo.15749283
track: protocol
relevance: P67 E 独立评测 P66 及多种专用编码器和整片编码器
paper_category: med-algo
problem_and_setting: 切块、整片表征是否改善形态、标志物和预后读出
data_and_splits: TCGA 上开发，CPTAC 等外部测试，19 模型、31 任务，五折开发，非五批外部患者
method_summary: STAMP v1.1.1，224 像素约 256 微米。同一聚合器读块，再换 ABMIL
practice: 统一流程，另取整片编码器处理后的块，检验接口
counterevidence: 图 2g 在统一 MIL 下原始块更强，未测全部原生头
key_findings: 图 2c–d CONCH 五项形态均值 AUROC .77，19 项标志物与 Virchow2 同为 .73。换 ABMIL 平均低 .01
read_depth: full-text
evidence_loc: 选读图 2、Results 对扩展图 3 的报告、Datasets、Image processing、Statistical analysis
limitations: 2025-10-01 在线，2026-06 成卷。外测泄漏按作者披露，外部私有队列难复核
exception_note: P67 | FULL | 相同评估器下区分切块更换和整片编码的增量价值
```

<a id="p68"></a>

```candidate
title: A benchmark study of vision and pathology foundation models for computational pathology
year: 2026
venue: Nature Communications
venue_type: journal
url: https://doi.org/10.1038/s41467-026-76004-6
doi: 10.1038/s41467-026-76004-6
arxiv: unknown
code: https://github.com/gevaertlab/benchmarking-path-models
track: general
relevance: P68 E 复测 P66 等与自然图模型，为 P67 的异协议边界
paper_category: med-algo
problem_and_setting: 领域预训练在冻结线性迁移时是否普遍更可靠
data_and_splits: TCGA、CPTAC 和域外切片按人 70/30，外部八项切块依既有划分。部分权重曾用 TCGA 或 CPTAC
method_summary: 32 模型，20× 256 像素再适配原输入，冻结加线性头 30 轮
practice: 明确区分模型组统计和单任务排名
counterevidence: P67 单模型强不构成组间普遍优势
key_findings: 图 3a–c 病理和通用视觉组无显著 AUROC 差，通用 DINO 在域外 MGMT 居首。1,000 次 bootstrap
read_depth: full-text
evidence_loc: 选读表 1–4、图 3、Methods 评估、代码声明
limitations: 未显著不证明等效。各队列有目标标签，不是跨院直接测试
exception_note: P68 | FULL | 同类与异类权重的成组比较能限制排行榜解释
```

<a id="p69"></a>

```candidate
title: PathScaleBench: A Multidimensional Benchmark of Cross-Scale Representation Behavior and Magnification-Shift Robustness in Pathology Foundation Models
year: 2026
venue: Journal of Imaging Informatics in Medicine
venue_type: journal
url: https://doi.org/10.1007/s10278-026-02354-8
doi: 10.1007/s10278-026-02354-8
arxiv: unknown
code: https://github.com/Great-sophie/PathScaleBench
track: neighbor
relevance: P69 E 第三方冻结包括 UNI、Phikon、Virchow 和 Virchow2 的八个编码器
paper_category: med-domain
problem_and_setting: 全局特征相似是否足以选择换倍率仍可用的分类器
data_and_splits: 71 张 TCGA 原生 40× 切片，8 癌种，三倍率同中心，按患者五折重复十次
method_summary: 冻结后均值池化，训练折标准化线性探针，再换测试倍率和配对检索
practice: 同一留出片构成正常和压力测试，另排除两种明确接触 TCGA 的权重
counterevidence: Virchow2 全局 CKA 降低而换倍率分类改善
key_findings: 图 8 及相邻小节，错倍率平衡准确率差距 Virchow .4321、Virchow2 .1812。配对检索与概率稳健性相关 .159，95% CI .059–.264
read_depth: full-text+code
evidence_loc: 选读图 8、Mixed-Magnification、Limitations。README 的 Important terminology 和 manifests/sampling 路径
limitations: 倍率改变视野，器官与癌种共变，模型训练并未对齐。2026-10-07 上线
exception_note: P69 | FULL | 保留同一组织中心直接比较代理相似度和分类损失
```

<a id="p73"></a>

```candidate
title: A foundation model for generalizable disease detection from retinal images
year: 2023
venue: Nature
venue_type: journal
url: https://doi.org/10.1038/s41586-023-06555-x
doi: 10.1038/s41586-023-06555-x
arxiv: unknown
code: https://github.com/rmaphoh/RETFound_MAE
track: field
relevance: P73 F RETFound 两套权重，P74–P76 的直接基线
paper_category: med-algo
problem_and_setting: 眼病判别和随访预测需要带标签适配
data_and_splits: 904,170 眼底彩照和 736,442 OCT。眼病多集，AlzEye 与 UK Biobank 分作开发和外测。未逐例审计上游
method_summary: ImageNet 自监督初始化后按模态继续 MAE，再有监督微调
practice: 同测纯自然图、纯眼科自监督和监督 ImageNet
counterevidence: P74 图 2 通用权重在若干眼病任务更强
key_findings: 图 2a APTOS-2019 AUROC .943，95% CI .941–.944，五个训练种子
read_depth: full-text
evidence_loc: 选读图 1–3、比较组定义、Methods 预训练与切分
limitations: 需要私有图像，旧参照和新增训练预算未完全匹配
exception_note: P73 | FULL | 提供分模态先后预训练及两类单源权重的直接比较
```

<a id="p74"></a>

```candidate
title: Can a Natural Image-Based Foundation Model Outperform a Retina-Specific Model in Detecting Ocular and Systemic Diseases?
year: 2026
venue: Ophthalmology Science
venue_type: journal
url: https://doi.org/10.1016/j.xops.2025.100923
doi: 10.1016/j.xops.2025.100923
arxiv: 2502.06289
code: https://github.com/HouQingshan/DINOv2
track: protocol
relevance: P74 F 与 P73 有共同作者、任务和数据，对照更新的自然图权重
paper_category: med-domain
problem_and_setting: 眼病与三年系统疾病风险预测对模型的选择可分离
data_and_splits: 八个公开眼病集及 AlzEye，跨眼病集及 UK Biobank 验证，按项目切分
method_summary: 微调 DINOv2-S/B/L 加分类头，验证 AUROC 选模，使用现成 RETFound 任务权重，标签量 10%–100%
practice: 仿前作适配流程，未证明两边逐任务等调参
counterevidence: 图 11 卒中 DINOv2-B 的 ECE .024。正文引图 S6A，PAPILA 领先的是 L .625，RETFound .558。青光眼定义也不同
key_findings: 图 2、7 Glaucoma Fundus 的 B 对 RETFound .958/.940，内部心衰 .771/.796。100 次 bootstrap 不是训练种子
read_depth: full-text
evidence_loc: 选读图 2、7、10、11，Fine-Tuning、统计与讨论。2025-08-27 上线，2026-01 卷期
limitations: bootstrap 标准误口径可疑，不能归因于某类纹理。预印本旧题已合并
exception_note: P74 | FULL | 同图像模态两种终点下领域优势转向，另有校准比较
```

<a id="p75"></a>

```candidate
title: Comparison of RETFound and a Supervised Convolutional Neural Network for Detection of Referable Glaucoma from Fundus Photographs
year: 2026
venue: Ophthalmology Science
venue_type: journal
url: https://doi.org/10.1016/j.xops.2025.101008
doi: 10.1016/j.xops.2025.101008
arxiv: unknown
code: unknown
track: general
relevance: P75 F 独立微调 P73 彩照版及 VGG-19，检验预处理
paper_category: med-domain
problem_and_setting: 可转诊青光眼标签的高特异度筛查
data_and_splits: LAC DHS 8,996 训练、3,002 验证。内测 500 人千图，USC 203 人 300 图，开发与内测按人分开
method_summary: 各架构分别全图与裁剪训练测试，RETFound_mae_meh 默认超参，裁剪后人工复核
practice: 训练患者标签赋给双眼，测试眼级分级。比较 ROC 固定工作点
counterevidence: 表 3 裁剪 VGG-19 敏感度 .453，接近全图 RETFound .460
key_findings: 表 2–3 固定特异度 .95，裁剪与全图 RETFound 敏感度内测 .614/.412，外测 .193/.460
read_depth: full-text
evidence_loc: 选读方法、图 2、表 2–3、局限。2025-11-12 在线，2026-02 卷期，合并题名不同的 medRxiv 版本
limitations: 并非锁定单一阈值。外部病例构成和设备亦变。摘要最佳工作点两指标与表 2 顺序不一致
exception_note: P75 | FULL | 同一输入选择在外部工作点出现方向反转
```

<a id="p76"></a>

```candidate
title: Shifting the retinal foundation models paradigm from slices to volumes for optical coherence tomography
year: 2026
venue: npj Digital Medicine
venue_type: journal
url: https://doi.org/10.1038/s41746-026-02496-7
doi: 10.1038/s41746-026-02496-7
arxiv: unknown
code: https://github.com/aim-lab/oct-fm-slices-to-volumes
track: neighbor
relevance: P76 F 独立对比 P73 OCT、VisionFM、DINOv2 和 V-JEPA
paper_category: med-algo
problem_and_setting: 黄斑变性及青光眼性视神经病变，中央片可能看不到病灶
data_and_splits: 五个扫描集分别本地开发，按可得患者 ID 嵌套五折，GAMMA 用原划分
method_summary: 中片模型与 16 片视频模型分别适配，还有二维特征拼接注意力探针和从头 3D CNN
practice: 用错误组核对病灶与中片距离，变输入片数
counterevidence: 表 3 HYMC 的 DINOv2 多片 .82 高于视频 .80。图 4 救回组 57% 中片可见
key_findings: 表 2–3 CirrusOCT 五折 AUROC 及范围，单片 DINOv2 .87 [.82,.91]、多片 .93 [.92,.95]、视频 .94 [.92,.96]
read_depth: full-text+code
evidence_loc: 选读图 4、表 2–4、统计段、实施段。README 的 --aggregate 和 --num_frames
limitations: 表注中位与方法均值冲突，沿用表注，未锁权重跨中心，非同一预训练成本
exception_note: P76 | FULL | 错误对象层面的病灶核对和二维聚合强反例
```

<a id="p78"></a>

```candidate
title: Enhancing representation in radiography-reports foundation model: a granular alignment algorithm using masked contrastive learning
year: 2024
venue: Nature Communications
venue_type: journal
url: https://doi.org/10.1038/s41467-024-51749-0
doi: 10.1038/s41467-024-51749-0
arxiv: 2309.05904
code: https://github.com/SZUHvern/MaCo
track: general
relevance: P78 F 与 P77 同测 MS-CXR，未见权重继承
paper_category: med-algo
problem_and_setting: 放射短语与图像块对齐，区域对比和重合度排序分离
data_and_splits: 全部成对 MIMIC-CXR v2，包括侧位。MS-CXR 源自其中，无法认定预训练未见
method_summary: ViT-B/16 与 BERT，重建加图文对比，按相关性加权可见区域
practice: 先比外部模型，再看同系统消融
counterevidence: P77 表 5 局部版 1.142±.04 未列入该文表 6
key_findings: 表 6 对全局 BioViL，CNR 1.144/1.027、mIoU 25.5%/26.6%。表 7 自身加权 mIoU 21.2%→25.5%，无种子区间
read_depth: full-text+code
evidence_loc: 选读表 6–7、Datasets、Implementation details。Phrase Grounding.py 的相似度映射和 iou、cnr 输出
limitations: 不清楚逐项是否复跑对手。预训练图像接触不等同使用标注框
exception_note: P78 | FULL | 同表两个局部指标结论相反，另有操作消融
```

<a id="p79"></a>

```candidate
title: Segment anything in medical images
year: 2024
venue: Nature Communications
venue_type: journal
url: https://doi.org/10.1038/s41467-024-44824-z
doi: 10.1038/s41467-024-44824-z
arxiv: 2304.12306
code: https://github.com/bowang-lab/MedSAM
track: field
relevance: P79 F 基于 SAM 的医学适配，P81 与 P82 直接比较
paper_category: med-algo
problem_and_setting: 给框的多模态分割，交互条件决定能否复用
data_and_splits: 1,570,263 图像掩码对含开发验证，内部 8/1/1，按扫描、视频或切片分割，另 60 项外部任务
method_summary: SAM-B 起步，冻结提示编码器，训练图像与掩码模块 150 轮，训练框由专家标注随机扰动 0–20 像素
practice: 与 SAM、按模态训练的 U-Net 和 DeepLabV3+ 比
counterevidence: P81 表 4 同尺寸同微调后的心超优势很小
key_findings: 图 3 原 SAM 息肉中位 Dice 91.3% [IQR 81.2–95.1]，图 4 外测 T1 右肾 SAM 90.1% 超两专用对手
read_depth: full-text
evidence_loc: 选读图 3–4 和 Methods 训练、分组及专用模型比较
limitations: 体素相邻性按扫描隔离，不保证所有任务患者跨源无重合。模拟框非实际交互
exception_note: P79 | FULL | 给出专用权重起点及通用权重已经够强的同文负例
```

<a id="p80"></a>

```candidate
title: Prompting with the human-touch: evaluating model-sensitivity of foundation models for musculoskeletal CT segmentation
year: 2026
venue: arXiv
venue_type: preprint
url: https://arxiv.org/abs/2603.10541
doi: unknown
arxiv: 2603.10541
code: https://github.com/CarolineMagg/segmentation-FM-benchmark/
track: protocol
relevance: P80 F 以真实提示复查医学分割评估习惯，非 P79 同一权重的人工对照
paper_category: med-domain
problem_and_setting: 骨科 CT 的理想点框能否预测人的单轮交互
data_and_splits: Amsterdam UMC 与 TotalSegmentator，49 扫描、404 轴位片、20 位医学生。公开数据预训练暴露不明
method_summary: 按参考提示筛 Pareto 模型，再换人点框并测耗时和一致性，无目标训练
practice: 固定预选起始片，测非迭代提示
counterevidence: 表 4–5 三维 nnInteractive 组合提示 Dice 75.92%→75.59%，下降很小
key_findings: 二维 MedicoSAM2D 框 90.74±7.7%→86.12±13.6%，SAM2.1 B+ 90.60±8.1%→87.86±12.8%，点框平均 4.22/11.37 秒
read_depth: full-text
evidence_loc: 2026-03-11 预印本正文选读 §3.1–4.4、表 4–5，附表 18 只核正文转述
limitations: 先按理想提示筛选，观察人群与部位有限，未核正式发表
exception_note: P80 | FULL | 同一批起始片换真人提示并实测耗时，难由模拟误差代替
```

<a id="p81"></a>

```candidate
title: Foundation versus domain-specific models for left ventricular segmentation on cardiac ultrasound
year: 2025
venue: npj Digital Medicine
venue_type: journal
url: https://doi.org/10.1038/s41746-025-01730-y
doi: 10.1038/s41746-025-01730-y
arxiv: unknown
code: https://github.com/chiehjuchao/SAM-Echo
track: protocol
relevance: P81 F 独立微调 SAM、MedSAM，并测交互工作量
paper_category: med-domain
problem_and_setting: 心超左室两期分割，专家与学生能否省时
data_and_splits: EchoNet-Dynamic 7,460 例适配，Mayo 99 人，CAMUS 被 MedSAM 用过。另取内测 100 图三人复标
method_summary: 框从掩码生成，统一 1024² 和 70 轮比初始化。真人工作流用 SAM 112 版自行给框修订
practice: 区分真值框、人工框及无需框的其他模型
counterevidence: 表 1 专用 EchoNet 内测 Dice .915 高于 SAM112 .911，输入视频不同
key_findings: 表 4 对齐后 SAM/MedSAM 内测 .935±.031/.936±.030，图 3 辅助平均省时 50%，质量未检出差异
read_depth: full-text+code
evidence_loc: 选读表 1、4，图 3，人机实验与微调段。仓库 README 对 get_bboxes_from_mask 的说明
limitations: 没有盲法等效性证据，无患者终点，真人实验未比较两种初始化
exception_note: P81 | FULL | 把对齐分辨率的反例与真实标注时间分开测量
```

### ALGO　5 篇

<a id="p20"></a>

```candidate
title: Localizing Objects with Self-Supervised Transformers and no Labels
year: 2021
venue: BMVC
venue_type: conference-main
url: https://www.bmva-archive.org.uk/bmvc/2021/assets/papers/1339.pdf
doi: unknown
arxiv: 2109.14279
code: https://github.com/valeoai/LOST
track: neighbor
relevance: P20 B 冻结 P05，提供 P21、P22 复查的定位流程
paper_category: general-algo
problem_and_setting: 无标签图像找一个物体框，种子位置决定扩展区域
data_and_splits: VOC07/12 trainval，COCO 19,817 图。主实验不拟合检测头，上游重叠未排
method_summary: 从 ViT 的 key 正相似图取低度节点，扩展连通域
practice: 直接比较基于注意力的 DINO-seg
counterevidence: P21 表3 更换特征来源后不稳定
key_findings: 表1 三组 CorLoc 61.9、64.0、50.7%，未给重复区间
read_depth: full-text
evidence_loc: 正文选读 §3–4 表1–2，另读作者长版表6
limitations: 评估每图单物体，不等于多目标检测泛化
exception_note: P20 | ALGO | 保留把注意图转化为可失败的单框判定及读出对照
```

<a id="p25"></a>

```candidate
title: Zero-Ablation Overstates Register Content Dependence in DINO Vision Transformers
year: 2026
venue: CVPR Workshops (HOW)
venue_type: workshop
url: https://openaccess.thecvf.com/content/CVPR2026W/HOW/supplemental/Parodi_Zero-Ablation_Overstates_Register_CVPRW_2026_supplemental.pdf
doi: unknown
arxiv: 2604.14433
code: https://huggingface.co/fparodi/zero-ablation-registers
track: general
relevance: P25 B 独立追问 P21/P22，对已带寄存器的 P09 测内容依赖
paper_category: general-algo
problem_and_setting: 置零失分可能夸大输入特有内容的重要性
data_and_splits: S/B，224，ImageNet 40k/10k，VOC12 1464/1449，SPair 12,234 对。同上游分布
method_summary: 逐层置零，换均值、匹配高斯或跨图交换。冻结模型测探针
practice: 随机四个普通块置零作负对照
counterevidence: P22 在另一模型上移动神经元，非同一消融
key_findings: v1表1 DINOv3-S 分类原62.0、置零25.4、重排62.0%。补表2 分割原78.5±0.00、置零47.6±0.08（三种子 SD）
read_depth: full-text
evidence_loc: 选读 https://arxiv.org/html/2604.14433v1 §3 表1–4、6、9，对应正式 HOW 补表2、5。url 直指官方补充
limitations: 近似保持统计量不等于删掉位置。未读到 CVF 正文落地页
exception_note: P25 | ALGO | 工作坊有独特的三种匹配替换与随机位置负对照，只收干预证据
```

<a id="p31"></a>

```candidate
title: It Takes Two to Probe, Thousands to Retrieve: Putting Vision–Language Probes to the Retrieval Test
year: 2026
venue: arXiv
venue_type: preprint
url: https://arxiv.org/abs/2610.40124
doi: unknown
arxiv: 2610.40124
code: unknown
track: general
relevance: P31 B C 独立把 P27 及 SVO 查询置于真实竞争者中，含 SigLIP2
paper_category: general-algo
problem_and_setting: 二选一结论不一定适用检索候选库
data_and_splits: 每库每方向抽100查询，SVO 人标，COCO 用 o3 复核，非同类裁判
method_summary: 固定查询换负例来源，拆自身与其他系统召回，bootstrap 及 Holm 校正
practice: 直接比较标准错例和经判断的高排名错例
counterevidence: 两库方向不同，Self 自选偏差比 Other 大
key_findings: 表3 SigLIP2 SVO 图找文 Bench 94.6±3.0、Other 87.8±4.9，COCO 94.6±3.5、99.2±0.8（%及95%半宽）
read_depth: full-text
evidence_loc: 选读 2026-10-29 版 表1–5，重点表3、裁判分析
limitations: 新预印本，依赖池深、评审者和查询覆盖。未见独立复跑
exception_note: P31 | ALGO | 保留固定查询改变负例来源、且效应方向并不恒定的负对照
```

<a id="p49"></a>

```candidate
title: Satellite Pretraining Is Not One Thing: A Matched-Pair Study of Generic and Earth-Observation Foundation Models for Scene Classification
year: 2026
venue: arXiv
venue_type: preprint
url: https://arxiv.org/abs/2611.13849
doi: unknown
arxiv: 2611.13849
code: unknown
track: general
relevance: P49 D 独立比较匹配架构的卫星专用与通用权重
paper_category: general-algo
problem_and_setting: 少标签场景分类，读出方式能改变选型
data_and_splits: 五库 RGB，六次分层随机 10% 训练、90% 测试，RemoteCLIP 两库预暴露剔除
method_summary: 冻结编码器改池化、近邻与有监督探针
practice: 直接测 SatMAE、Scale-MAE、DINOv3-SAT 等
counterevidence: 表 5 训练探针未对应复现 SatMAE 的近邻反转
key_findings: 表 5 SatMAE 减 MAE-L 原生与池化近邻 −0.2、+12.0 点，线性头 −4.2、−2.6 点，六划分均差
read_depth: full-text
evidence_loc: 选读 §3、表 2–6、§5.1
limitations: 非地理隔离，版本新，架构接近不等于训练预算匹配
exception_note: P49 | ALGO | 保留以对手读出退化识别伪增益的直接反证
```

<a id="p84"></a>

```candidate
title: ImageNet, RadiologyNET, or RadImageNet? Evaluating Pretraining Across CT, MRI, and X-Ray Classification
year: 2026
venue: Journal of Imaging
venue_type: journal
url: https://doi.org/10.3390/jimaging12100501
doi: 10.3390/jimaging12100501
arxiv: unknown
code: unknown
track: general
relevance: P84 F 独立测试 RadImageNet 训练资源衍生的分类权重
paper_category: med-algo
problem_and_setting: 自然图和影像专用初始化在二维切片迁移时哪种更稳
data_and_splits: 胸 CT、BRISC MRI、FracAtlas。BRISC 去缩放后重复调整为 4,509/500/991 图，非已证实按人隔离
method_summary: 固定架构全量微调，验证损失选模，比较随机、ImageNet、RadiologyNET、RadImageNet
practice: 十次配对种子，统一优化器和 ImageNet 标准化
counterevidence: §4 头更换及未单独调学习率仍可解释 RadImageNet 失效
key_findings: §3.2 表 3 对应文字，BRISC ResNet50 宏 F1 .9888 对 .9738，RadImageNet DenseNet121 十次中九次失效，.2597±.2264
read_depth: full-text
evidence_loc: 选读 §2.1–3.2、讨论与局限，表格值按结果段
limitations: 图像级切分，优化适配、数据与来源相关性未充分排除
exception_note: P84 | ALGO | 保留配对种子的强简单反例及缩放后查重步骤
```

### DATA　2 篇

<a id="p27"></a>

```candidate
title: SugarCrepe: Fixing Hackable Benchmarks for Vision-Language Compositionality
year: 2023
venue: NeurIPS Datasets and Benchmarks Track
venue_type: unknown
url: https://proceedings.neurips.cc/paper_files/paper/2023/hash/63461de0b4cb760fc498e85b18a7fe81-Abstract-Datasets_and_Benchmarks.html
doi: 10.52202/075280-1355
arxiv: 2306.14610
code: https://github.com/RAIVNLab/sugar-crepe
track: protocol
relevance: P27 B 直接复测 P26 已释出权重及自训变体，P29 有共同作者
paper_category: general-algo
problem_and_setting: 只看文本可能猜对错句，夸大组合训练收益
data_and_splits: COCO 上训练或微调。比较 ARO+CREPE 与重新生成筛选的题集
method_summary: 语言生成、人工核查与削弱文本捷径，评估盲基线
practice: 原规则下加强同类难例有极高测试表现
counterevidence: P30 表2 改成双向后普通微调逆转，P31 负例难度依候选
key_findings: 表5 B/32 微调无/有替换难例，旧题77.06/94.51，新题84.76/88.27%，未见配对 CI
read_depth: full-text
evidence_loc: 选读 §5.2 表5–6、附表8及10
limitations: 改变题目非同一对象干预。专轨
exception_note: P27 | DATA | 若删除会丢掉同一批模型在有无文本捷径协议间的对照
```

<a id="p70"></a>

```candidate
title: Domain Generalization of Histopathology Foundation Models in Multicenter, Multi-Scanner Cohorts: A Comparative Benchmark
year: 2026
venue: Journal of Imaging
venue_type: journal
url: https://doi.org/10.3390/jimaging12080381
doi: 10.3390/jimaging12080381
arxiv: unknown
code: unknown
track: protocol
relevance: P70 E 独立留中心、留扫描仪复测专用权重
paper_category: med-domain
problem_and_setting: 同倍率下换设备后不同任务的损失
data_and_splits: SemiCOL 切片与 BEETLE 块，按切片五折及留来源，复扫标本分组排除
method_summary: 冻结后对整片用均值，对块直接读，固定随机种子 42
practice: 比较来源混合、留中心、留扫描仪，未作染色标准化
counterevidence: 表 5 在整片任务近饱和，不能称域偏移必然大幅损害
key_findings: 表 6 BEETLE 的 UNI2-h 混合与留扫描仪宏 F1 为 .859±.039 和 .714±.119，均值及折间标准差
read_depth: full-text
evidence_loc: 选读 §2.2.3–5、§3.1、表 5–6、局限
limitations: 来源和病例组成耦合，混合五折与留设备折数不同
exception_note: P70 | DATA | 保留复扫标本的显式隔离规则及固定倍率检查
```

### 简表

<a id="p35"></a>

```tsv
id	action	title	year	venue	url	reason
P35	SHALLOW	SUGARCREPE++ Dataset: Vision-Language Model Sensitivity to Semantic and Lexical Alterations	2024	NeurIPS Datasets and Benchmarks Track	https://proceedings.neurips.cc/paper_files/paper/2024/hash/200661bf8f4993b7828a45a2a90f2ecf-Abstract-Datasets_and_Benchmarks_Track.html	正式专轨摘要已核，关注语义与词面变化。未核到与 P29 同题同模型的直接重复，不作结论。
```

## 交付核对与未完成部分

- **实际记录**　共 86 个唯一编号，53 个 paper、32 个 candidate、1 行简表数据。按主专题排序，A 至 F 各 19、17、10、14、12、12 篇，另有末尾核对框 2 篇。每个编号仅有一个入库建议。表内角色可交叉，论文不重复计数。
- **仍缺的直接比较**　P09 退化时点按层调优与同预算续训，P12 同图像池只改频率，P22 与 P23 同一输出和选层预算，P37、P38、P45 在新版权重上逐头等额重调，P48 勘误后全表，P64 同靶异物与孔位共同控制，P75 锁阈值前瞻外测，P80 从找起始片到验收的全过程。各处未检到可比实验证据，不代表无人做过。
- **没有完成**　未逐会逐年穷举录用全集，未建立所有初筛噪声、拒稿或后引的去重分母。无关的同名检测器、综述、二次新闻及没有同条件证据的检索噪声未逐条计数。部分正式页面受限，P66 按期刊对应的公开正文核数，未逐格核补表，P09、P36、P45、P48 等按文内指定版本定位。未逐图审计上游去重，未下载私有训练集、重训或重跑代码。无患者获益、真实产线损失或普遍最优方法的结论。

[回到研究地图](#map) · [回到跨领域比较](#cross) · [回到阅读顺序](#read)
