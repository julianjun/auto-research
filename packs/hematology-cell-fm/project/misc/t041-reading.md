# T041｜DinoBloom 预训练的原文、数据与计时核查

研究员希望在约十万样本上做完整的血细胞领域预训练，四条支线独立推进。这里记录本地能核实的条件，供执笔方继续查证。具体样本配比、实验和判据待拟。以下论文均为外部资料，未在本轮复现。

## 十万样本怎样计数

[DinoBloom 原文](https://papers.miccai.org/miccai-2024/paper/3584_paper.pdf) 图 1、第 2、3 节和表 1 是三种口径。图中 13 个来源包含完全留出的 Acevedo。BMC、AML-Hehr 各只有训练部分参与预训练。AML-Hehr 在图 1 写 101,949，第 2 节写 81,214。本机 TCIA 校验为 81,214。作者 [README 第 47 行起](https://github.com/marrlab/DinoBloom/blob/6c5e86de45a1c40649b61ed0b8b6d50afa363bfc/README.md#L47) 是资源汇总，列出的库不能一概认定为训练数据。

| 本地候选 | 可核实的量级 | 影响计数或解释的条件 |
|---|---:|---|
| [AML-Matek](https://www.cancerimagingarchive.net/collection/aml-cytomorphology_lmu/) | 18,365 张，15 类 | 有单细胞类别。公开目录缺逐细胞患者映射 |
| [AML-Hehr](https://www.cancerimagingarchive.net/collection/aml-cytomorphology_mll_helmholtz/) | 81,214 张，189 人 | 有患者分组。病例诊断不能下放为每颗细胞的分类真值。原模型的训练患者名单未复原 |
| [MLL23](https://zenodo.org/records/14277609) | 41,621 张，18 类 | 疑似 INT 的后续发布，不能重复计作独立来源 |
| [BMC](https://www.cancerimagingarchive.net/collection/bone-marrow-cytomorphology_mll/) | 本地镜像 171,374 行 | HF 版仅图像和标签，曾有一张严格解码失败，原件身份须另核 |
| [Acevedo](https://data.mendeley.com/datasets/snkd93bnjr/1) 和 [WBCAtt+](https://github.com/apple2373/wbcattplus) | 原图 17,092 张，其中五类 10,298 张有对应标注层 | 与 WBCAtt 同源。较新的原包文件核查为 17,075 种字节内容。五类按现有分区排除冲突和跨区重复后为 6,156 / 1,028 / 3,092，不能直接拿三个库分拆训练和外测 |
| [CytologIA](https://www.data.gouv.fr/datasets/cytologia) | 69,168 张图，75,437 个框 | 23 类，按母图分。关联名单训练区 48,417 张、52,748 框，和论文按图统计的写法有差别 |
| [BM-Cells49 v2](https://figshare.com/articles/dataset/BM-Cells49_A_Fine-Grained_Dataset_for_49-ClassInstance_Segmentation_of_Bone_Marrow_Blood_Cells/33238200/2) | 487 人，2,466 个视野，27,587 个实例 | 患者、视野和实例是三种分母。每折患者隔离，提供类别、框与轮廓 |
| [Raabin-WBC](https://raabindata.com/free-data/) | 本地 16,633 张分类图，927 对核质裁图，218 对整细胞裁图 | 原论文列 10,175 张。裁图、母图和不同镜头不能重复计数，核质裁图的原训练与测试分区有 6 个推定母图键重合 |
| [LeukemiaAttri](https://papers.miccai.org/miccai-2024/020-Paper4180.html) | 本地 11 种组合，104,941 个框记录 | 含 49 条非正宽高。百倍两机位测试中 1,841 对同名同号、类别一致、非 none 的候选，存在转标。同一对象多视图不能当作独立细胞 |

其他来源见 [分割标注与适用范围](t038-data.md) 及 [本地核查](../snapshot/context/data-checks.json)。上一轮限制仅供参照。以上均非本轮已去重的可训练数。来源是否进入本轮预训练、原模型是否可能接触过、下游头是否用过目标域标注要分别交代。相同原件及其衍生视图不得跨训练与测试。只在本地处理公开且许可明确的数据。

## 四条支线可以查到哪些直接证据

| 支线与出处 | 本次核对的内容 | 解读边界 |
|---|---|---|
| 混合监督 · [Fini 等，CVPR 2023](https://arxiv.org/pdf/2306.07483) 图 2、§3.2–3.3、式 3 | 有标签时用真值替代分配目标。论文设原型数等于类别数，在共同空间合并目标。DINO 对应 Daino | 不能自动解决跨库类别粒度不一、框和像素缺标问题 |
| 混合监督 · [BioCLIP，CVPR 2024](https://openaccess.thecvf.com/content/CVPR2024/html/Stevens_BioCLIP_A_Vision_Foundation_Model_for_the_Tree_of_Life_CVPR_2024_paper.html) §3–4、表 3–6 | 将根到叶的层级串成文本，混合训练时从可用的命名形式抽取。表 5 交叉比较训练和测试文字，表 6 比较预训练目标 | 物种的七级树与细胞标签体系不同。文中的零样本是文本分类，少样本用图像类中心 |
| 颜色 · [Stain Mix-Up，MICCAI 2021](https://link.springer.com/chapter/10.1007/978-3-030-87199-4_11) §2.2、图 2、表 2 | 复用已核验库内原文记录。来源与目标的染色矩阵参与插值，来源提供监督 | 无目标标签仍可能使用目标图像。该设置不能支持对全新来源的判断 |
| 颜色 · [SADA 预印本](https://arxiv.org/pdf/2412.02976) §III、IV-B 和[期刊书目](https://doi.org/10.1016/j.inffus.2026.104166) | 预印本在来源域取染色信息，合用局部对齐与有监督对比，再单训分类器，评估时轮流留出整库 | 此处按预印本核对流程，未逐表核对期刊终稿。多项同时改变，不能全部归因于增强 |
| 颜色 · [WBCBench 分类工作](https://arxiv.org/pdf/2603.01976) 方法和表 1 | 同时涉及 Macenko 归一化、分类器再训练、测试时多视图与集成 | 整体分类结果无法单独判定预训练颜色策略的作用 |
| 分割 · [医学分割领域泛化比较](https://arxiv.org/pdf/2409.07960) §4.1、表 2 | 冻结编码器，在源数据训练解码器，按相同解剖部位换库 | 表中跨模型、跨数据的均值不能回答单个模型随目标标注量的变化 |
| 分割 · [SegDINO](https://arxiv.org/pdf/2606.17972) §3.4、表 2 | 分开对照多尺度重排与尺度相关的解码处理 | 操作在下游，不能据此认定预训练一定损害空间表征 |
| 分割 · [自监督评估协议比较](https://arxiv.org/pdf/2407.12210) §4、图 2–4 | 比较分类的线性评估、近邻与微调排序，并区分风格和类别迁移 | 分类排序没有直接给出分割任务的排序 |
| 训练机制 · [iBOT](https://arxiv.org/pdf/2111.07832) §3、头部共享消融 | 在线教师给遮挡位置提供目标。共享投影头本身也有对照 | 要核对具体实现的投影头与遮挡目标，不能仅凭名称推断训练细节 |
| 训练机制 · [DenseCL](https://arxiv.org/pdf/2011.09157) §2–3 | 在同一图的两幅视图上，以骨干特征的余弦相似度寻找局部对应，再对密集特征施加约束 | 特征匹配不保证同一生物结构，更不等同人工像素对应 |
| 训练机制 · [FastDINOv2，NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/file/30ef7106aa507365d26fa42c5b7143c3-Paper-Conference.pdf) 表 3–4 | 表 3 的分辨率课程对照含 250 与 200 轮的差别，加噪对照同为 200 轮。表 4 合用两项 | 自然图像人工损坏与真实换库的差异不能直接等同 |

## 实现与耗时

- [BioCLIP 正式版](https://doi.org/10.1109/CVPR52733.2024.01836) §3.2 逐图描述图文配对。[数据加载](https://github.com/Imageomics/bioclip/blob/main/src/training/data.py#L390-L392) 同时返回五类文本，[训练循环](https://github.com/Imageomics/bioclip/blob/main/src/training/train.py#L92-L98) 在 `text_type=random` 时按步设种子，为整批选择一种文本类型。论文表述不足以证明每张图独立随机选类型。发布权重实际所用参数尚未核实。
- 逐文件核对 [DINOv2](https://github.com/facebookresearch/dinov2/blob/main/dinov2/data/augmentations.py#L61-L76)、[DinoBloom](https://github.com/marrlab/DinoBloom/blob/6c5e86de45a1c40649b61ed0b8b6d50afa363bfc/dinov2/data/augmentations.py#L68-L105) 和 [DINOv3](https://github.com/facebookresearch/dinov3/blob/main/dinov3/data/augmentations.py#L121-L185) 均可见颜色抖动。DINOv3 另有教师跳过抖动和共享抖动的开关。需查所用配置和调用路径。
- [DinoBloom 的训练代码](https://github.com/marrlab/DinoBloom/blob/6c5e86de45a1c40649b61ed0b8b6d50afa363bfc/dinov2/train/ssl_meta_arch.py#L348-L415) 在局部视图数大于 1 时才计局部损失。全局项仍涉及裁图计数。原论文第 3 节使用 8 张 A100，表 1 小模型批量 1,216。固定更新步数不等于固定样本曝光数。
- [DINOv3 线性分类](https://github.com/facebookresearch/dinov3/blob/main/dinov3/eval/linear.py#L148-L223) 拼接选定层的分类符号与最后一层图块均值，另有验证集选择分类器的流程。[线性分割配置](https://github.com/facebookresearch/dinov3/blob/main/dinov3/eval/segmentation/configs/config-ade20k-linear-training.yaml) 用最后层，不用分类符号，启用批归一化，ADE20K 上以 mIoU 记录。独立评估头的训练长度与骨干保存间隔含义不同。
- EXP-117 仅作本机耗时参照。按 [训练循环](../src/t038/ssl.py#L211-L246) 和三张已登记更新表的末行，DINOv2-S/14、单张 3090、224、BF16、种子 42，微批 16、累积 8 次，AML-Matek 与 BMC 镜像各一万张。800 次更新的循环分别为 690.73、828.16、667.13 秒。对应 A 原逻辑、B 恢复局部匹配并用八个局部视图、C 关闭 KoLeo。计时包括循环内的阶段检查，不含完整下游评测和最后一次保存。新配方吞吐、评估与落盘时间未实测。

2026-12-16 核查。检索记录 L033–L038。L034 的 OpenAlex 与 arXiv 搜索请求受限，后续用 Crossref、会议论文页、作者预印本、官方实现和本地文献库交叉核对。搜索命中仅作候选。
