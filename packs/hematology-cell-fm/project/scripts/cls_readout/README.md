# T036 · 冻结 DinoBloom-B 后，怎样取一颗细胞的特征？

[研究员的问题与八项比较](../../snapshot/lines/T035.md) · [看板](../../snapshot/BOARD.md) · [本轮运行参数](../../configs/cls_readout/round.json)

每张图只展示同一批样本上两种方法的平衡准确率差。向右表示前一种方法得分更高。单项区间由 1,000 次配对抽样得到。每个方法训练一次，固定种子 42。图中的区间不能说明换种子是否稳定。

| 比较 | 主要输入和计分单位 | 汇总证据 |
|---|---|---|
| 1　[换数据集](../../snapshot/experiments/EXP-095/paired-differences.png) | KU 患者、WBCBench 真实图按送检键、Acevedo 与属性库共同留出的底图 | [各类召回](../../snapshot/experiments/EXP-095/classes.csv) · [双向错例数](../../snapshot/experiments/EXP-095/errors.csv) |
| 2　[细微形态](../../snapshot/experiments/EXP-096/paired-differences.png) | CytologIA 的母图，WBCAtt+ 的底图。单核子群只看空泡和染色质 | [分数](../../snapshot/experiments/EXP-096/scores.csv) · [配对差](../../snapshot/experiments/EXP-096/contrasts.csv) |
| 3　[同视野换相机](../../snapshot/experiments/EXP-099/paired-differences.png) | LeukemiaAttri 中只用专家标注相机训练。按视野成组重抽 | [配准筛选](../../snapshot/experiments/EXP-099/diagnostics.csv) · [配对差](../../snapshot/experiments/EXP-099/contrasts.csv) |
| 4　[读不同层](../../snapshot/experiments/EXP-097/paired-differences.png) | 外周血按患者或送检键，骨髓目标按患者。第九至十二层求平均 | [各类召回](../../snapshot/experiments/EXP-097/classes.csv) · [配对差](../../snapshot/experiments/EXP-097/contrasts.csv) |
| 5　[处理高范数图块](../../snapshot/experiments/EXP-100/paired-differences.png) | 外周血及骨髓分别计分。空间落点另在 WBCAtt+ 核查 | [空间落点](../../snapshot/experiments/EXP-100/diagnostics.csv) · [配对差](../../snapshot/experiments/EXP-100/contrasts.csv) |
| 6　[读出与病例汇总](../../snapshot/experiments/EXP-101/paired-differences.png) | 三种读出各用两种病例汇总。按患者或涂片计分 | [分数与排序](../../snapshot/experiments/EXP-101/scores.csv) · [直接差和交互差](../../snapshot/experiments/EXP-101/contrasts.csv) |
| 7　[自动挑图块](../../snapshot/experiments/EXP-102/paired-differences.png) | 单查询对线性头。四查询与等参两层整图头比。每项属性单独训练分类头 | [训练参数量](../../snapshot/experiments/EXP-102/fits.csv) · [区域权重](../../snapshot/experiments/EXP-102/diagnostics.csv) |
| 8　[每颗细胞拆成三组](../../snapshot/experiments/EXP-098/paired-differences.png) | 同一汇总器比较整图、球面聚类、随机等分和同组大小打乱 | [各类召回](../../snapshot/experiments/EXP-098/classes.csv) · [配对差](../../snapshot/experiments/EXP-098/contrasts.csv) |

## 读数约定

- `scores.csv` 中的平衡准确率与宏平均 F1 是百分数，AUROC 与校准误差用 0 到 1 表示。平衡准确率给每类召回相同权重。实际分类取最大概率类别，没用外测标签重设阈值。排序能力强也可能漏判大量少数类。
- `contrasts.csv` 以百分点计，左项减右项。带括号的病例行是两种汇总器下读出收益的差。直接比较两套系统看单独两项相减的行。`p_holm` 在同任务对照内按 Holm 方法校正，未跨所有数据集或全部属性校正。
- `cls` 是末层整图摘要，`patch` 是归一化图块的平均，`last4` 是连续末四层整图摘要平均。`avg` 后缀表示整袋均值，`ab` 表示门控注意力。`sphere` 是球面聚类，`even` 是随机等分，`shuffle` 保持每组大小、随机打乱归属。
- 五库包含只作训练源的 AML-Hehr，形成两条跨库比较和两项库内比较。Sidhom 为亚型判断，cAItomorph 子集为 AML 与健康供者，两者题目不同。Hehr 和 cAItomorph 同机构、采集期不同，未排除患者重合。Haemorasis 使用处理版三种原诊断，按涂片或病例解释。BM-Cells49 只用明确归组的七组。带 `internal` 的两项是独立训练的补充参照，不与跨库结果合并。
- 划分、坏图和分组计数见各实验 `diagnostics.csv`。无患者键的 AML-Matek 和 BMC 只按图作源端验证，选参可能偏乐观。相机标签转移与配准仍会带来误差。形态属性与细胞种类相关，不能只看全体属性平均分。
- 单卡一小时是安排目标。按 C14 不设强制超时。先做各自的主对照，剩余时间再启动预先列好的补充项。不同训练头的绝对分数不能直接当作读出差。

## 本地复核

每个实验由项目账本单独启动，编号和命令可在看板查看。[入口](run.py) 读取账本传入的实验目录和显卡设置。[读图与分组](../../src/cls_readout/data.py) 依照发布缓存构造各项独立清单。[冻结模型](../../src/cls_readout/model.py) 使用 e025b682 的 B/14 权重、224 像素输入和原模型归一化。[特征缓存](../../src/cls_readout/extract.py) 核对版本、程序、输入顺序、标签与分区，写完后原子发布。磁盘上只保存汇总向量。

[核查脚本](verify.py) 从本地逐样本预测复算分数和两方向错例，核对跨实验共用的整图对照。[画图脚本](figures.py) 只读取汇总表。[错例索引](diagnostics.py) 只在服务器私有目录生成。病例级错误仅展示类别组合。原始医学图、个体预测、标识和模型文件均留在本机。

本轮仅供科研。WBCBench 2026 仅使用授权的真实原图，遵守 Tian 等（ISBI 2026）的[数据使用条款](https://huggingface.co/datasets/Xin-Tian/wbcbench2026/blob/main/LICENSE)。其余原始发布和用途边界见[数据核查记录](../../snapshot/context/data-checks.json)。
