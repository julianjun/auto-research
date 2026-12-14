# 证据核查　哪些工作已经问过相同问题

[返回调研简报](brief.md) · [首轮设计](protocol.md)　检索截至 2026-12-14

**读后判断**　“多库有冲突”“未标对象可能被当负样本”“评测不完整”都已有直接先例。可检验的剩余问题是，当同一非目标细胞在另一个合法任务中必须进入计数分母时，常用处理能否同时保住检出、复核成本和细胞组成？本次实查没有看到一项同时满足下述条件的研究，真实骨髓多库、同图改变标签可见范围、固定模型和数据曝光、用与被比较训练独立的对象核对计数构成。此处仅陈述检索覆盖，不主张首创。

## 血液学与实际工作

|证据与实读定位|实际支持的判断|不能外推的部分|
|---|---|---|
|[ICSH 2008 骨髓标本与报告指南](https://www.icsh.org/guidelines-for-the-standardization-of-bone-marrow-specimens-and-reports)，学会网页 Summary|穿刺、活检和辅助检测有互补价值，需综合解读|未从摘要推导固定计数规则。具体哪些细胞入分母须遵从实际任务|
|[ICSH 2019 数字形态学建议](https://www.icsh.org/digital-morphology-analyzers-in-hematology-icsh-review-and-recommendations)，官网摘要 Results、Conclusion|外周血先预分类、专业人员复核。应关注病理类型识别和复分类|不能替代骨髓科室现场需求。两份指南的 Wiley 正文未取得|
|[IMWG 标准，国际骨髓瘤基金会](https://www.myeloma.org/international-myeloma-working-group-imwg-criteria-diagnosis-multiple-myeloma)，Definition of Active Multiple Myeloma、MDE|克隆性、相关证据和定义性事件重要|形态图的浆细胞样比例无法独立诊断|
|[Chandradevan 等，Laboratory Investigation 2020](https://www.nature.com/articles/s41374-019-0325-7)，Fig.1、Table 1、Table S4 对应正文|选可读的骨髓区域，排除不计对象，穷尽点标，unknown 单列，先检测后分类。用混淆矩阵投影浆细胞和原始细胞的比例误差|研究重点在非肿瘤性细胞。投影误差与真实患者误诊是不同证据|
|[Lee 等，Blood Cancer Journal 2017](https://www.nature.com/articles/bcj201714)，Fig.1 与标本质量讨论|抽吸与活检的浆细胞比例有不一致，稀释、局灶浸润等影响结果|富集低值或缺测的特定病例。标签问题不能解释所有偏差|
|[PCMMD，Scientific Data 2025](https://www.nature.com/articles/s41597-025-04459-1)，Cell Labeling、Figs.2–3、Table 3|明确标浆与非浆，截断和伪影可排除。图 3 的一个多报来自三细胞簇报成四个。10 例中 1 例的差异与复数情景直接相关|二类框与裁图分割用途不同。作者的疾病简化规则不作为本项目临床标准|
|[SegPC，MedIA 2023](https://doi.org/10.1016/j.media.2022.102677)，保留库摘要，另核[竞赛主页](https://segpc-2021.grand-challenge.org/)和 [Kaggle v1](https://www.kaggle.com/datasets/sbilab/segpc2021dataset)|限定浆细胞的实例分割。评分结论依据发布代码及独立审计。参赛者[方法文稿](https://arxiv.org/abs/2105.06238) §4 写训练 290，而原包为 298，使用原包|没有读到主办论文全文，不从排行榜推导候选质量。线上评分页未能访问|
|[Foucart 等，CMIG 2023](https://research.adfoucart.be/pub-html/FOUCART23-CMIG.html)，逐赛事匹配及统计汇总表|明确列 SegPC 按实例平均，忽略额外假阳性。是对“多报必被扣分”的直接反证|不证明任何实际研究错误使用了 Dice|
|[TXL-PBC，Scientific Data 2025](https://www.nature.com/articles/s41597-025-05980-z)，Figs.1、8、9 与 Table 1|BCCD 的确有红细胞漏标和错误。清理、自动辅助及人工复查是现成的工程路径|筛图和重标同时发生，不能把其检测分数当作纯补标收益|
|[LeukemiaAttri，MICCAI 2024](https://papers.miccai.org/miccai-2024/paper/4180_paper.pdf)，采集与标注章节|倍率、设备和重叠视野改变可见性，应以母视野分组|设备数不能算独立复现数|
|[Deutges 等，2026 年预印本](https://www.medrxiv.org/content/10.64898/2026.10.23.26366335v1.full.pdf)，Fig.4D–E、检测匹配|10 名 B-ALL 患者的 20 张片，每片两个百细胞区域。同一专家两区原始细胞比例的平均绝对差约 7.2 个百分点。提示同片配对和双读者价值|未同行评议，区域抽样与空间异质性并存，不能转为本题的临床阈值或浆细胞效应|

## 顶会顶刊怎样从实际数据特点形成问题

|出处与实读定位|原作面对的困难和有用的对照|本题必须加以区别之处|
|---|---|---|
|[Uni-Hema，CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/papers/Rehman_Uni-Hema_Unified_Model_for_Digital_Hematopathology_CVPR_2026_paper.pdf)，Table 1，[补充](https://openaccess.thecvf.com/content/CVPR2026/supplemental/Rehman_Uni-Hema_Unified_Model_CVPR_2026_supplemental.pdf) Tables 1–2、§§3、5|血液学已有统一多任务训练。H 100× C2 检测 mAP50 为 49.8，DINO 为 43.7。TXL 为 94.0 对 95.3。六项分割平均 Dice 91.7，TransNetR 为 93.7|单训基线和联合模型同时换了架构、任务和数据。不能把上述差值解释成合训效应。分割清单也不等同本地版本|
|[LVIS，CVPR 2019 及扩展稿](https://arxiv.org/pdf/1908.03195)，§2 Federated Dataset、§3 穷尽性核验|把图像和类别配对，分清确认存在、确认没有、未核和未标全。评测程序可忽略特定未匹配项|发布库往往不提供逐图逐类的穷尽性信息。直接忽略全部未标会让海量额外候选失去代价|
|[Simple Multi-Dataset Detection，CVPR 2022](https://openaccess.thecvf.com/content/CVPR2022/html/Zhou_Simple_Multi-Dataset_Detection_CVPR_2022_paper.html)，§5.1 Table 1、Tables 2/5|COCO、Objects365、OpenImages 简并平均 33.2，调整库间与类间采样至 40.6，结合分库目标至 41.7。很大一部分差异可由采样改变|自然图不同数据集的 mAP 不可换算成涂片收益。应做等步数、等原库曝光的参照|
|[ScaleDet，CVPR 2023](https://openaccess.thecvf.com/content/CVPR2023/papers/Chen_ScaleDet_A_Scalable_Multi-Dataset_Object_Detector_CVPR_2023_paper.pdf)，Table 1|三库加到四库，四库平均指标 39.9 到 46.0，但 Objects365 一列 31.2 到 30.6|新来源可能同时改变任务覆盖和旧域表现。必须逐库保留负例，不能只看均值|
|[SparseDet，ICCV 2023](https://openaccess.thecvf.com/content/ICCV2023/papers/Suri_SparseDet_Improving_Sparsely_Annotated_Object_Detection_with_Pseudo-positive_Mining_ICCV_2023_paper.pdf)，Splits 1–5、Tables 1–2|已区分随机实例缺失与按类别缺失，另列全标参照。仅做随机删标签难以支撑新意|真实择标可能依赖可读性、位置、用途和病种|
|[Shi 等，MedIA 2021](https://doi.org/10.1016/j.media.2021.101979)，[作者稿](https://arxiv.org/pdf/2007.03868) §3、Tables 1–4|部分标注的背景是多类合并。对剩余候选类别边缘化，另用互斥约束|器官互斥有条件。细胞轮廓可叠，核又属于整细胞，不能直接假设全部互斥|
|[MultiTalent，MICCAI 2023](https://arxiv.org/pdf/2303.14444)，§2、Fig.2、附表 4|仅给各库已标类别计损失。按库平均，两种卷积架构比逐库对应基线高 1.26 和 1.05 个 Dice 点|跨库监督可以有效。类可见掩码未必能处理同一类里遗漏难例|
|[Exploiting Latent Classes，MICCAI 2024](https://papers.miccai.org/miccai-2024/paper/1324_paper.pdf)，§§1–3、Table 1|用区域存在性与置信度决定是否利用未标类别。已有工作超出了简单忽略|同类多实例里只选了某些细胞，知道“这一类存在”仍不等于知道全部实例|
|[Ju 等，MICCAI 2024](https://papers.miccai.org/miccai-2024/paper/1747_paper.pdf)，标注策略、Tables 1–2|多病灶切片只标一个区域，直接面对实例层遗漏|为减少标注设计的弱标注协议，不能证明血液公开库以相同机制遗漏|
|[ImPartial，MICCAI 2026](https://papers.miccai.org/miccai-2026/paper/3854_paper.pdf)，Fig.1、Tables 1–3|多通道与免疫组化细胞分割以涂鸦提供稀疏监督，有标注量与选择方式消融|像素画得少、只给一类描全、同类只留一部分，是不同的研究问题|
|[CoNIC，MedIA 2024](https://arxiv.org/pdf/2303.06274)，Challenge evaluation metrics|分割分类和组成计数分别评测。规定中心可计数区域，避免裁边含糊|结肠组织的计数规则不能照搬给骨髓|
|[Metrics Reloaded，Nature Methods 2024](https://www.nature.com/articles/s41592-023-02151-z)，Figs.3–4、Object detection 与 Instance segmentation|应先确定对象、定位、匹配、惩罚与汇总。像素重叠和找齐个体并非同一指标|不能仅凭 Dice 或一张热图判定病人级后果|
|[遥感稀疏检测，ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/papers/Liao_LLM-Assisted_Semantic_Guidance_for_Sparsely_Annotated_Remote_Sensing_Object_Detection_ICCV_2025_paper.pdf)，Datasets|在切图前按类抽取实例，另有每图每类至少留一个的条件。遮标的抽样单位会改变实验|随机子采样可作对照，不能代表真实选择过程|
|[NIST TREC 2004 报告](https://trec.nist.gov/pubs/trec13/papers/OVERVIEW13.pdf)，§3.6，另核 [SIGIR 2004 书目](https://doi.org/10.1145/1008992.1009000)|只评入池结果时，未审对象与负例有别。但该赛道 MAP 和 bpref 相对排序差异很小，是“漏标一定翻转排名”的反例|这里只迁移盲审和排名稳定性检验。检索文档无粘连与重复实例，不能照搬计分|

## 实现核对

- SegPC 的 [readme](segpc-readme.md) 和 [evaluate.py](segpc-eval.py) 来自 SBILab Kaggle v1。代码文件 SHA-256 为 `a2a64e0ad5963a9734c3e9fbcc39e103508b7a4a5b88be21fffeeaf289bafab7`。readme 给出的类别语义、原包实例像素码和打分时的合并应分开理解。原包 submission.py 默认核 40、质 20，评测取二者并集，真值非零。未运行外来脚本。
- [LVIS API](https://github.com/lvis-dataset/lvis-api/blob/master/lvis/eval.py) 文件对象 `2acd6b992da817320e330dbdc21987e7ce0ce970`，本地摘录末尾多一个换行，去除该换行后已核对指纹。[本地实读](lvis-eval.py) 83–102、267–278 行按类别检查否定清单和未穷尽清单，后者只忽略未匹配检测。
- UniDet 提交 `94cd0e8612e558c1dff64d2928bc969856c9a802`。[采样器](https://github.com/xingyizhou/UniDet/blob/94cd0e8612e558c1dff64d2928bc969856c9a802/unidet/data/multi_dataset_dataloader.py#L145)按数据量与比率给权重，再乘类别因子。[分类头](https://github.com/xingyizhou/UniDet/blob/94cd0e8612e558c1dff64d2928bc969856c9a802/unidet/modeling/roi_heads/multi_dataset_fast_rcnn.py#L36)按来源选择分类器，框回归共享。两文件已与仓库文件对象哈希比对。本轮只借鉴对照设计。

## 检索边界

核对项目保留库、领域摘录、惯例、质疑、任务树和现行数据核查。搜 SegPC、PCMMD、漏标、同图复标、骨髓分类计数、partial labels、missing annotations。资产库早期命中主要为候选标签消歧，和本题不等价。另查 Crossref、学会、原始发布、作者源码、CVF 主会目录及 MICCAI 2024–2026 目录。英文词含 differential counts、segmentation challenge、incomplete annotation、sparsely annotated detection、partially labeled datasets、multi-dataset detection、non-exhaustive、incomplete judgments。检索日志见 [四路检索问题](queries.tsv)、[CVF 初筛](hits.tsv) 和 [回传包](../../research/lit/web/WR-039-survey-涂片检测和分割中标注范围-跨库监督与分类计数的证/FULL_PROMPT.md)。

按用途区分证据。临床、数据库及预印本限定场景与已观察事实，研究对照采用主会及顶刊。逐项读相关章节、表和图注，不把摘要当全文。新文献以 rh lit verify 和出版方原文核对，见 [书目一](check.json)、[二](check2.json)、[三](check3.json)、[四](check4.json)、[PCMMD](pcmmd-verified.json)、[LVIS](lvis-arxiv.json)。早期遇到限流及 DOI 年份不匹配，Metrics Reloaded 以第二份、Shi 等以第四份核准版本为准。同一文稿不重复计证据。WR-039 是给网页端的单份独立补查包，尚未收到回复。本文依据本地直接查证，不假称系统综述、网页回传或他人独立复核。
