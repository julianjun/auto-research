# 哪些证据能说明血细胞预训练值得改

2026-12-15 · T037 / T038 · C004 审稿资料 · [逐库核查](t038-data.md)

研究员问，什么现象能让人相信改进 DinoBloom 的预训练有充分理由？这些材料按各篇论文实际比较的对象整理。以下均为原文选读或作者代码静态核查，没有本地复现实验。链接供本轮执笔方查阅，既没有指定必须采纳的解释，也没有指定实验顺序或数量。

## 一篇直接相关的新预印本

[Cheng 等，Generalizable representations of hematologic morphology through large-scale cell-centric pretraining](https://doi.org/10.21203/rs.3.rs-11839172/v1) 于 2026 年 11 月 30 日发布第一版。文中模型名为 **BloodCellFM**。已读预训练、表征评测、分割与检测、讨论局限，并核对 [补充材料 S1、S3 和图表](https://assets-eu.researchsquare.com/files/rs-11839172/v1/4f508e232a52f337f0398cef.pdf) 与 [S2 数据清单](https://assets-eu.researchsquare.com/files/rs-11839172/v1/5757d4c54f60426b518a6198.xlsx)。以下为作者自报，尚未同行评议。

- 补表 S1 的 15 项相加为 1,580,985 个细胞图块。含儿童骨髓全片提取的 730,583 个和 CytoData 的 553,768 个。图块、完整视野和患者不能互换计数。
- 正文的预训练段写从 DINOv3 ViT-B/16 初始化，使用两个全局裁剪，关闭局部裁剪和 Gram 锚定，保留图像级目标、掩码图块目标和 KoLeo 正则。
- 图 6 与补表 S2 涉及 7 个语义分割条目、2 个实例分割条目和 15 个检测条目。语义分割列有 KRD-WBC、Raabin-WBC、Backes 及 Zheng 两组。PCMMD 同时列在实例分割和检测。作者冻结编码器，另外训练分割解码器或检测模块。分任务训练的结果不能直接解释成一个固定预测头跨库迁移的结果。
- 补充材料开头列出的五个对照是 DINOv2、UNI、ResNet-50、Phikon 和 RedDINO。未见 DinoBloom 或未经血细胞续训的 DINOv3 同基座对照。讨论段写明，作者参考过外部基准表现来选第 50,000 步的权重。该稿没有回答在 DINOv2 上、同等数据来源和规模时，哪项训练改动能胜过 DinoBloom。
- 表 S1 写 BCCD 有 6,012 个预训练单元，本地同名发布只有 364 张视野。这两个数字的单位和版本需追溯，不能据同名认定逐图重合或排除重合。

## 通用视觉论文怎样区分现象和原因

| 论文与定位 | 原文比较了什么 | 对解读的限制 |
|---|---|---|
| [Do Better ImageNet Models Transfer Better?](https://openaccess.thecvf.com/content_CVPR_2019/papers/Kornblith_Do_Better_ImageNet_Models_Transfer_Better_CVPR_2019_paper.pdf) · CVPR 2019，图 2–5 | 跨架构比较与同一架构改变训练设置分开，另列固定特征和微调 | 跨架构排名的相关性不能代替对某项训练设置的归因 |
| [What Makes for Good Views for Contrastive Learning?](https://arxiv.org/pdf/2005.10243) · 图 4–5 | 比较视图共享信息、色彩空间、颜色抖动与裁剪变化 | 共享信息减少时，丢掉的是干扰还是任务信号取决于目标。自然图像的结果没有验证染色效应 |
| [DINO](https://openaccess.thecvf.com/content/ICCV2021/papers/Caron_Emerging_Properties_in_Self-Supervised_Vision_Transformers_ICCV_2021_paper.pdf) · ICCV 2021，表 7，[iBOT](https://arxiv.org/pdf/2111.07832) · ICLR 2022，图 3 | 前者做多裁剪等组件消融，后者区分图像级与被遮图块的目标 | 局部裁剪和在全局图里预测局部图块是两件事 |
| [DINOv2](https://arxiv.org/pdf/2304.07193) · §6.1，表 1 | 在 iBOT 起点上逐步加组件，分别报告近邻与线性分类 | 逐步叠加的差值带有前序设置，表 1 没有单独证明每项的普遍效果 |
| [What Do Self-Supervised Vision Transformers Learn?](https://arxiv.org/pdf/2305.00729) · ICLR 2023，图 1、§2、图 12 | 比较对比学习、掩码建模、组合训练及多种读出 | 读出能力变化会影响对表征强弱的判断 |
| [DenseDINO](https://www.ijcai.org/proceedings/2023/0188.pdf) · IJCAI 2023，§3.3、图 4、表 2–3 | 展示多物体图像中不同裁图的对象错位，分列多裁剪配置与损失消融 | 对象错位依赖图像构成，不能仅据裁剪名称推断发生频率 |
| [SelfPatch](https://openaccess.thecvf.com/content/CVPR2022/papers/Yun_Patch-Level_Representation_Learning_for_Self-Supervised_Vision_Transformers_CVPR_2022_paper.pdf) · CVPR 2022，§4.1、表 4–6 | COCO 检测和实例分割用 Mask R-CNN 与特征金字塔微调，另有局部迁移消融 | 与冻结后仅接线性层的评估口径不同 |
| [FastDINOv2](https://proceedings.neurips.cc/paper_files/paper/2025/file/30ef7106aa507365d26fa42c5b7143c3-Paper-Conference.pdf) · NeurIPS 2025，表 3、4、6 和 §5 | 分类破坏测试按变化类型拆开，ADE20K 用冻结主干和两层卷积头 | 人工退化、真实仪器变化与细粒度属性保留各有不同分母 |
| [Two Global Crops Suffice](https://arxiv.org/pdf/2609.28187) · 预印本，表 2–3 | ImageNet-1K，ViT-L/16，消融不同裁剪和训练损失，分开考察分类和对应关系 | 其仅保留 iBOT 目标的条件不同于完整 iBOT 训练，也不是 DinoBloom 的删除局部损失设置 |
| [DINOv3](https://arxiv.org/pdf/2508.10104) · §4.1、图 5–7 | 看同一训练过程多个时点的分类、分割和图块相关性，区分空间一致性与高范数问题 | 不同成品模型快照间的差异不能还原单一模型沿时间的退化轨迹 |
| [Understanding Geometric Representations in Self-Supervised Vision Transformers via Subspace Intervention](https://arxiv.org/pdf/2607.01987) · 表 1、图 2 | 深度任务对比线性、同感受野非线性和可整合空间信息的读出 | 线性层读不出与原特征完全丢失该信息有差别 |
| [A Closer Look at Benchmarking Self-Supervised Pre-training with Image Classification](https://arxiv.org/pdf/2407.12210) · 图 2–4 | 比较不同评测方式的排序以及归一化影响 | 一套探针得出的排名未必适用于另一种用法 |

## 高范数、背景响应和“坍缩”各指什么

| 原文 | 可以独立核查的区别 |
|---|---|
| [Vision Transformers Need Registers](https://arxiv.org/pdf/2309.16588) · ICLR 2024，图 4–5 | 作者按模型大小、层和迭代观察高范数图块，另查位置与像素重建。图 4 的模型规模差异限制了直接外推到小模型的说法 |
| [Do All Vision Transformers Need Registers?](https://arxiv.org/pdf/2603.25803) · 预印本，图 1、4、表 1–2 | 作者扩展到多种架构。不同架构、异常定义和局部任务并不总产生同一排序 |
| [Vision Transformers Don’t Need Trained Registers](https://proceedings.neurips.cc/paper_files/paper/2025/file/51bae6441380c4c4cab87f430be89ac2-Paper-Conference.pdf) · NeurIPS 2025，图 2–4、附录 A.12 | 追踪特定神经元并在推理时改变其激活。直接删掉高范数图块不等于复现该操作 |
| [Vision Transformers Need More Than Registers](https://openaccess.thecvf.com/content/CVPR2026/papers/Shi_Vision_Transformers_Need_More_Than_Registers_CVPR_2026_paper.pdf) · CVPR 2026，表 1–2、图 2 | 区分图块范数与全局向量最关注的位置是否落在标注框内。两种统计量并非同一测量 |
| [Understanding Dimensional Collapse](https://arxiv.org/pdf/2110.09348) · ICLR 2022，图 1–2 | 特征全相同与特征只占较低维子空间各有定义。某个任务掉分本身没有测出这两种情况 |
| [RankMe](https://proceedings.mlr.press/v202/garrido23a/garrido23a.pdf) · ICML 2023，图 1–3、表 1 | 区分投影头嵌入的有效秩、编码器输出的性能和选择超参数的条件。秩是代理测量 |

## 血细胞、其他医学图像和跨领域材料

| 论文与定位 | 研究对象与可比边界 |
|---|---|
| [DinoBloom](https://papers.miccai.org/miccai-2024/paper/3584_paper.pdf) · MICCAI 2024，图 1、§2–3、图 3 | 13 个来源含 Acevedo 外部留出。BMC 和 AML-Hehr 仅取训练部分。AML-Hehr 在 §2 与 §3 的人数及图数不一致。图 3 是主成分可视化，未给检测和分割性能 |
| [RedDino](https://papers.miccai.org/miccai-2025/paper/4083_paper.pdf) · MICCAI 2025，§2.1、§3.1、图 2 | 比较红细胞单细胞与视野切片，开发时用 Elsafty 的两个来源。模型间还存在数据、正则和增强差异 |
| [Uni-Hema](https://openaccess.thecvf.com/content/CVPR2026/papers/Rehman_Uni-Hema_Unified_Model_for_Digital_Hematopathology_CVPR_2026_paper.pdf) · CVPR 2026，§4.1–4.3、表 2 | 分阶段训练视觉、文本和多任务模块。表 2 中检测与分割没有 DinoBloom 的同条件分数。不同任务的数据集条目可能重叠 |
| [Can You Trust Frozen Hematology Foundation Models under Acquisition Shift?](https://arxiv.org/pdf/2608.25148) · HemaRAI 工作坊，§3、表 1、校准段及补充分析 | 0.35 是 15 个编码器在 3 个目标域上的平均校准误差。作者还报告，来源极易识别，却不能单独解释各模型跨库损失的排序。普通目标域标准化和类别平衡再标准化分列 |
| [Cell-DINO](https://doi.org/10.1371/journal.pcbi.1013828) · 表 1、5 与评测协议 | 荧光显微图像，分开比较视野与单细胞任务、亮度、对比度和随机丢通道。通道有生物学含义，不能直接替代血涂片染色 |
| [Virchow2](https://arxiv.org/pdf/2408.00738) · §5、图 2e 及文中指向的附表 | 多倍率病理切片，小规模消融涉及几何变换、曝光反转和正则。作者提示小规模现象未必保持到长训练 |
| [LEMON](https://arxiv.org/pdf/2603.25802) · 预印本，核图块与自监督训练段 | 40×40 单核图块，修改局部匹配和正则。作者解释删除理由不等于在白细胞任务完成独立归因 |
| [Anatomical Invariance Modeling and Semantic Alignment](https://arxiv.org/pdf/2302.05615) · ICCV 2023，图 1–2 | 三维 CT 中，同体积不同位置未必具有共同语义。固定解剖结构与自由分布的血细胞有不同前提 |
| [Pretraining Transfer, Adaptation Dependence, and Dense Evaluation in Low-Label Cell Instance Segmentation](https://doi.org/10.21203/rs.3.rs-10471077/v1) · 预印本，表 2、6 与讨论 | LIVECell 上比较不同转移组件和骨干学习率，文中还核查每图检测数上限。模型是 ResNet-50/Mask R-CNN，不能直接推算 DINO 的结果 |
| [SparseDet](https://openaccess.thecvf.com/content/ICCV2023/papers/Suri_SparseDet_Improving_Sparsely_Annotated_Object_Detection_with_Pseudo-positive_Mining_ICCV_2023_paper.pdf) · ICCV 2023，图 2、§4.1、表 1、4 | 稀疏检测标注有不同删除机制。某些对象缺框、整类按任务定义不标和细胞边界模糊的含义各不相同 |
| [Learning Multiple Dense Prediction Tasks from Partially Annotated Data](https://openaccess.thecvf.com/content/CVPR2022/papers/Li_Learning_Multiple_Dense_Prediction_Tasks_From_Partially_Annotated_Data_CVPR_2022_paper.pdf) · CVPR 2022，部分标注设置 | 每图随机保留若干任务或一个任务。没有直接模拟同一任务内的选择性漏标 |
| [Suave 与 Daino](https://arxiv.org/pdf/2306.07483) · 图示、算法和 ImageNet 表格 | 同时使用分类标签与无标签图像。任务本身不提供混合框、掩膜或临床置信度的结论 |
| [SatlasPretrain](https://openaccess.thecvf.com/content/ICCV2023/papers/Bastani_SatlasPretrain_A_Large-Scale_Dataset_for_Remote_Sensing_Image_Understanding_ICCV_2023_paper.pdf) · ICCV 2023，数据与任务定义 | 遥感数据覆盖不同几何标注与尺度。地理位置、成像通道和标签来源与显微图像不同 |
| [Can You Trust Your Model’s Uncertainty?](https://arxiv.org/pdf/1906.02530) · 图 2–3 | 随偏移强度分别报告准确性与校准。两者是不同的失效后果，人工偏移不能证明某一医院的真实风险 |
| [CheckList](https://aclanthology.org/2020.acl-main.442.pdf) · ACL 2020，§2、图 1 | 语言任务区分最小能力、理应保持的行为和理应改变的行为。类比是否成立取决于输入变化是否应保留目标含义 |

## 作者代码和引文核查

- DinoBloom 固定在 [提交 6c5e86d 的配置合并逻辑](https://github.com/marrlab/DinoBloom/blob/6c5e86de45a1c40649b61ed0b8b6d50afa363bfc/dinov2/utils/config.py#L35-L45)。[默认配置](https://github.com/marrlab/DinoBloom/blob/6c5e86de45a1c40649b61ed0b8b6d50afa363bfc/dinov2/configs/ssl_default_config.yaml#L43-L56) 的 KoLeo 权重是 0.1，iBOT 权重为 1，掩码采样概率为 0.5，比例范围 0.1–0.5。[示例配置](https://github.com/marrlab/DinoBloom/blob/6c5e86de45a1c40649b61ed0b8b6d50afa363bfc/dinov2/configs/train/custom.yaml#L44-L88) 选用 ViT-B/14、独立 iBOT 头和 Sinkhorn-Knopp。命令行可以覆盖默认值。
- 局部裁图数写作 1 时，[训练代码第 348 行](https://github.com/marrlab/DinoBloom/blob/6c5e86de45a1c40649b61ed0b8b6d50afa363bfc/dinov2/train/ssl_meta_arch.py#L348-L374) 跳过局部损失。[第 217 行](https://github.com/marrlab/DinoBloom/blob/6c5e86de45a1c40649b61ed0b8b6d50afa363bfc/dinov2/train/ssl_meta_arch.py#L203-L219) 仍按裁图数计算分母项，第 373 行将它用于全局损失。改变裁图数可能同时改变全局损失的相对权重。
- [默认分支选择](https://github.com/marrlab/DinoBloom/blob/6c5e86de45a1c40649b61ed0b8b6d50afa363bfc/dinov2/train/train.py#L186-L201) 对应 [增强实现](https://github.com/marrlab/DinoBloom/blob/6c5e86de45a1c40649b61ed0b8b6d50afa363bfc/dinov2/data/augmentations.py#L68-L105)，其中颜色抖动概率 0.8，亮度、对比度、饱和度、色相参数为 0.4、0.4、0.2、0.1，随机灰度概率 0.2。这是公开代码能核到的行为，未取得论文原运行日志。
- [RedDino 的同类分支](https://github.com/Snarci/RedDino/blob/65d138039af323c23b4966caa322e0f00317861b/train/dinov2/train/ssl_meta_arch.py#L388-L399) 同样在局部裁图数大于 1 时计入局部匹配损失。
- 首稿的 [DeAP 链接](https://openreview.net/forum?id=neMAx4uBlh) 本次访问受限，具体主张标为 verify_pending。分割上采样引文 [表 1](https://arxiv.org/pdf/2410.19836) 对应 VOC12 的线性分类与不同上采样法。两者不可合并成一个已核实的血细胞协议。
- [ICLR 2026 的 CLS 与图块交互论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/259330ca8e4bd5b984ab70d9918ad21e-Paper-Conference.pdf) 已对照会议论文 §4、图 6，分离归一化涉及训练设置。书目接口限流，自动核验标为 verify_pending。只核到论文怎样做，未复现其结论。

本页用途是让读者复查问题、对照和适用边界。能否据此认定预训练有问题，仍取决于本课题的实测与反例。
