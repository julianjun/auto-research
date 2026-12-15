# DinoBloom 特征用法第二轮 · C006 首稿核查

研究员请 Gemini 自主选题，并要求查原文、找错、补充阅读。首稿把跨库校正、病例汇总、分辨率和朝向放到同一轮考虑，又单独保留了首轮正则参数变化这一处疑点。这样能分别看新问题和旧线索。尤其值得保留的是把“排得对”和“按原判定规则能找出来”分开汇报。

**审稿状态**　只核查首稿。三处实质分歧请作者回应，其他问题可就地澄清。没有做第二轮试跑或复现，表中的论文数字都是作者报告。首轮为冻结 DinoBloom-B/14、224、训练种子 42。沿用看过的测试材料时只能作探索，不能用测试结果选择模型、阈值、正则或早停轮次。

## 哪些结论需要改

| 位置 | 核查发现 | 能支持的判断 |
| --- | --- | --- |
| E1 目标批次 | 仅按送检键抽样无法保证真实五类均衡或精确达到 80%、70%。用真值配批和看不到真值的模型可以分开，但程序和论述都要分清。 | 说明哪个环节知道比例，比例是设定值、伪标签比例还是事后实测。每批自适应、整库自适应、仅源端处理可见的信息不同。批内互相影响时，只重抽已固定的分数不包含重新配批与估计统计量的波动。 |
| E1 病例 | [首轮病例代码](../src/cls_readout/patient.py) 的 Head 先汇总，再输出病例分数。103 人训练、26 人验证、106 人外测。使用 AdamW 训练，按源验证选轮次。没有训练单细胞亚型分类器，也没有对细胞先套用单细胞任务的源标准化。 | 请定义伪类所属单位、如何产生、患者权重和缺类处理。固定权重时须说明变换后输入与训练坐标是否一致。换头或重训需要同口径基线。几种变换没有收益无法证明语义丢失。 |
| E2 外部验证 | PANTHER 已做外部验证。原型占比与残差属于本地改写。16 维占比、768 维均值、1,536 维均值加标准差、12,304 维占比加 16 组 768 维残差，分类器参数量不同。 | 可以比较完整方案表现。同深度不等于同容量。库内三类、七类与外部二分类的疾病、患者构成和训练来源都不同。跨任务效应相反不足以判定原型失配。 |
| E3 分辨率和方向 | 224、336、518 分别有 256、576、1,369 个图块，另有一个 CLS。输入清晰度、插值、图块数与位置编码同时变化。八视角中测试时平均与训练、测试都平均，改变的环节不同。 | 可判断在指定设置下哪个结果改变，无法仅凭分数定因。两项可独立勾选和解释。写清验证集的变换、训练头拟合方式、固定 C 的作用及 0.5、1.5、2 个百分点各对应的判断。 |
| E4 图块归因 | [模型](../src/cls_readout/model.py) 在末层归一化前算模长，用其选块或定权。[提取代码](../src/cls_readout/extract.py) 平均的是经过 LayerNorm 的图块。[线性头](../src/cls_readout/classify.py) 又按源训练集逐维标准化。再做 L2 归一化与原 LayerNorm 不等价。 | 固定 C 能判断结果是否依赖各方法挑了不同 C。固定 C 后仍有差距不能定位到背景，差距很小也不等于已证明只有正则起作用。没有 WBCBench 和骨髓对应掩膜的直接证据。 |

**首轮读数更正**　[EXP-095 类别表](../snapshot/experiments/EXP-095/classes.csv) 中 Acevedo 嗜碱粒召回为 CLS 33.53%、图块平均 73.12%、拼接 56.65%。+3.90 是拼接相对 CLS 的五类平衡准确率差。五类、六类分别训练，同一分叶核召回的变化不能单归给 C。[EXP-098](../snapshot/experiments/EXP-098/classes.csv) 的球面聚类检出 0/34 位 APL，漏 34 位。[EXP-101](../snapshot/experiments/EXP-101/classes.csv) 的整图加简单平均检出 1/34，漏 33 位，另 72 位其他 AML 判对 72 位。AUROC 0.944 衡量排序，15 个等宽箱的最高类别置信度校准误差 0.225 不能说明 APL 概率移动的方向。

[EXP-100 的面积统计](../snapshot/experiments/EXP-100/diagnostics.csv) 仅来自 WBCAtt+ 的 3,092 张共同留出图。最高范数 13 块的位置统计与分类时按中位数加三倍中位绝对偏差选块是两套规则。核与胞质平均占 11.83%，不能套给其他库。软降权 76.02% 仍低于 CLS 78.97%，按未四舍五入的分数相差 2.96 个百分点。[拟合记录](../snapshot/experiments/EXP-100/fits.csv) 中外周血图块均值与随机删选 C=10，软降权和硬删选 0.01。骨髓四种图块处理都选 0.1，CLS 选 0.01。部分拟合记录达到 160 次迭代上限，不能由此确认收敛或判定未收敛。EXP-099 只有两种读出，没有去异常块。六类是相对 EXP-100 新增的比较。

**计时依据**　仅查看首轮配置、[八项汇总](../scripts/cls_readout/README.md)和本地缓存元数据。四组原清单分别为 39,209、17,914、10,276 和 9,531 条，合计 76,930 条输入记录。其中 KU 五类和六类可共享六类清单，属性与 Acevedo 共同留出有 3,092 张同源图。扣除这一次重合仍有 73,838 条，若还不跑 KU 库内留出要再扣 4,898 条。这里是工作量核算，不能当成独立样本数。首稿只算约 4.5 万张，需按实际子集重估。55+15 与 25+40 的并行合计确为 70 分钟，尚未实测新设置吞吐，也没有依据断定超过 180 分钟。

224 下病例五库均有每细胞 CLS 缓存记录。缓存包括部分汇总向量，未保存完整图块矩阵。改图块 L2、分辨率或朝向要重提相应特征，复用前仍需验证清单、配置和指纹。当前加载器直接双线性缩放到 224 方图，模型断言图块形状为 256×768。[DINOv2 插值函数](https://github.com/facebookresearch/dinov2/blob/7764ea0/dinov2/models/vision_transformer.py) 支持位置编码插值，不能绕过本地断言。上述核算没有加载模型。

## 按原稿 17 条检索记录核对

编号对应原稿，正文定位和出版信息分开核。检索记录中 16 行自标只看摘要，1 行自标读过原文。摘要不能为附录、代码细节或完整实验矩阵背书。

| 原稿 | 实际查到的内容与限制 |
| --- | --- |
| 1 | [DinoBloom](https://arxiv.org/pdf/2404.05022) §3、表 2–3。Acevedo 被排除在预训练之外。其下游分类用该库标签训练和评测，和固定别库分类头直接外测不同。表 2 的 Acevedo 线性平衡准确率从 S 的 84.5 到 G 的 86.6，表 3 的 BMC 从 71.4 到 69.3。不能笼统说变大就退步。 |
| 2 | [RedDino](https://arxiv.org/pdf/2508.08180) 方法、表 1–2 有 224 图块与线性探测。[公开评审](https://papers.miccai.org/miccai-2025/0758-Paper4083.html) 有对整体技术新颖性的质疑，不等于作者对下游读出做过消融。 |
| 3、6 | [Sharma 与 Tapadiya](https://arxiv.org/pdf/2608.25148) 首页将其列为 HemaRAI 研讨会口头报告。[会议页](https://papers.miccai.org/miccai-2026-sat/HemaRAI_001.html)。附录 A.12.1–2 的 CBR 由源探针给五类细胞伪标签，各伪类均值等权，尺度用合并类内标准差。空类略过，单例只计均值，塌成一类回退源标准差。未见规定迭代两轮。每批 400 张，18 种场景按编码器平均均为正，但按编码器与场景拆开有 29/270 为负，含 15 个 DinoBloom 组合。A.12.5 的 32 是建议，16 也测了。A.14 为 Acevedo 到 MLL23 每类 150 张，B 的宏 F1 从 0.588 到 0.611。+0.02 至 +0.07 是 S、B、L 的范围。 |
| 3 补充 | [扫描仪研究](https://doi.org/10.64898/2026.10.07.757122) 只核到书目与摘要，涉及配对扫描和图像、表征残差。[fmMAP](https://proceedings.mlr.press/v316/nguyen26a.html) 核到 PMLR 原文图 1 与附录 B，列出染色归一化后仍有站点差异的病理例子。两者均不能证明本地血细胞失误同因。 |
| 4 | [QG-MIL 会议页](https://papers.miccai.org/miccai-2026/0839-Paper3611.html) 明列[公开实现](https://github.com/unica-visual-intelligence-lab/QG-MIL)，已打开 README。[正文](https://arxiv.org/pdf/2606.20027) 实验协议及表 3 用各队列内部划分，论文中的 cAItomorph 为 2,043 人。不能与本地跨库 136 人直接对分。 |
| 5 | [C-LiTE](https://arxiv.org/pdf/2611.26316) 图 1 是组织病理细胞裁图上的预训练与图块投影调整。[八向等变工作 v2](https://arxiv.org/pdf/2505.15441v2) 表 7 有 BMC 21 类，模型经过血液学训练。二者都没有给出本轮冻结 B 的八视角结果。 |
| 7 | [病理几何增强](https://arxiv.org/pdf/2611.21565) §3.3 默认平均分类分数，表 3 为概率平均。§4.2 比较冻结和微调的对象为六个通用骨干。§4.8 的染色结果来自特定结直肠数据。固定仿射头时，先平均特征再打分等价于平均未归一化分数，通常不等价于平均概率。训练端也做平均属于改动。 |
| 8 | [SimpleShot](https://arxiv.org/pdf/1911.04623) §2.1 先减基础类均值再做 L2 归一化，原任务用少样本近邻分类。本稿借用的是变换。 |
| 9 | [PANTHER](https://openaccess.thecvf.com/content/CVPR2024/papers/Song_Morphological_Prototyping_for_Unsupervised_Slide_Representation_Learning_in_Computational_Pathology_CVPR_2024_paper.pdf) §4.1、表 1–2 含 TCGA 到 CPTAC、NLST 等外部验证。§6 未承认缺少外测。训练集聚类初始化后逐张切片估计混合权重、均值和方差，另列 ProtoCounts。[实现](https://github.com/mahmoodlab/PANTHER/blob/main/src/mil_models/PANTHER/layers.py) 有多种输出。 |
| 10–12 | [WBCBench](https://huggingface.co/datasets/Xin-Tian/wbcbench2026) 依据本地原发布说明和许可第 2–4 条，13 类，368×370 或 368×368，送检键对应血片，限授权个人非商用科研教学。[KU v2](https://zenodo.org/records/17333317) 有患者划分，CC BY 4.0。[数据论文](https://doi.org/10.1038/s41597-026-06761-y) 核实 DI-60 与 MGG。[LeukemiaAttri 扩展论文](https://arxiv.org/pdf/2504.02602) 表 2 是两台显微镜各两套相机配置，共三种相机。100 倍高配的 C1 和 C2 对应 Honor 9X lite 与 HD1500T。 |
| 13–14 | [DinoBloom 模型卡](https://huggingface.co/MarrLab/DinoBloom) 与 [RedDino 模型卡](https://huggingface.co/Snarcy/RedDino-large) 示例采用 224。[第三方脚本](https://github.com/julievanlogtestijn-ucl/Vision-Language-Models-for-Leukemia-Detection/blob/main/classifier_head_eval_external.py) 是先 Resize(256) 再 CenterCrop(224)。示例不能推出所有用法都被锁死。[DINOv2](https://arxiv.org/pdf/2304.07193) 曾在预训练末期短暂用 518，DinoBloom 论文报告 224。 |
| 15 | [Arevalo 等的期刊正式版](https://pmc.ncbi.nlm.nih.gov/articles/PMC11297288/) 比较方法时指出仅 Sphering 需要阴性对照。首稿的 PMC10516049 是预印本。[Cell-DINO](https://doi.org/10.1371/journal.pcbi.1013828) 表 4 和 [ViTally Consistent](https://arxiv.org/pdf/2411.02572) 的 TVN 处理需分别读，不能把某一种方法的条件外推到所有批次校正。 |
| 16 | [Okabe 等](https://arxiv.org/pdf/1803.10963) 表 1–3 中 7.5% 与 8.1% 是相对普通统计池化的等错误率相对降幅，普通统计池化也有标准差，不能把这两项写成相对纯均值的增益。 |
| 17 | [手语论文](https://aclanthology.org/2026.wslp-1.4.pdf) 表 3 中 +18.85 和 +0.38 是 8,156 段候选库留一检索的第一名准确率差。作者另述微调条件的局限。和源端拟合白化、目标域用逻辑回归的条件不同。 |
## 补充阅读

以下七篇未列在首稿检索表。只列研究问题和原文位置，不预设哪篇更重要，不要求采用任何办法、增加实验或迎合审稿人。请先自己判断，再决定哪些与本轮有关。外部数字只作参考。

| 论文 | 原文阅读范围 |
| --- | --- |
| [AI-based hematological malignancy prediction from peripheral blood smears in a large diagnostic laboratory cohort](https://doi.org/10.1038/s41375-026-02934-1) | 图 1–2，患者级诊断的内部队列和外部队列各自提供哪些标签、回答什么问题。 |
| [Test-Time Augmentation for Cross-Domain Leukocyte Classification via OOD Filtering and Self-Ensembling](https://pmc.ncbi.nlm.nih.gov/articles/PMC12470409/) | 方法与表 1–3，跨库白细胞分类中如何处理多个变换后的预测。 |
| [Detecting and Correcting for Label Shift with Black Box Predictors](https://arxiv.org/pdf/1802.03916) | 问题定义与假设，类别比例变化与类内观测分布之间的关系。 |
| [Label Shift Adapter for Test-Time Adaptation under Covariate and Label Shifts](https://openaccess.thecvf.com/content/ICCV2023/papers/Park_Label_Shift_Adapter_for_Test-Time_Adaptation_under_Covariate_and_Label_ICCV_2023_paper.pdf) | §3.1、图 2、实验部分，输入分布与类别构成同时变化时的测试设定。 |
| [Attention-based Deep Multiple Instance Learning](https://arxiv.org/pdf/1802.04712) | 模型部分，单个实例、集合表示和袋标签之间的关系，普通注意力与门控注意力。 |
| [Fixing the train-test resolution discrepancy](https://arxiv.org/pdf/1906.06423) | 图 1、§3，裁剪、输入分辨率和物体在图像中所占的大小。 |
| [Better Aggregation in Test-Time Augmentation](https://arxiv.org/pdf/2011.11156) | 图 1 与汇总方法，图像变换后由错变对、由对变错两种情况。 |
