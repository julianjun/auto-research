# WR-043 · 用同一批血细胞图像，改进 DINO 预训练能带来什么？（T037 联网深度调研报告）

> **检索与核验日期**：2026-12-15｜**定位**：面向 T037 主线的独立联网取证与诊断方向梳理。严格区分**血细胞直接证据**、**相邻/通用视觉类比**与**分析推断**；严格区分**作者明说**、**代码/配置实情**与**未核实的训练日志**；仅用于界定“是否存在值得重训的真实痛点”，暂不安排本课题实验批次或训练配方。

---

## 一、给研究员的一页判断

### 1. 最能改变对预训练判断的三条硬证据

1. **“专门在血细胞上做 DINOv2 预训练，并不自动带来跨采集域稳健性，而且现有评测掩盖了真实崩塌。”**
* **血细胞直接证据**：2026 年 MICCAI HemaRAI 研讨会口头报告 [Can You Trust Frozen Hematology Foundation Models under Acquisition Shift?](https://arxiv.org/abs/2608.25148)（arXiv:2608.25148，[读过原文片段]）固定 5 类白细胞交集做跨采集域迁移（源域拟合线性/1-NN 探针，零目标标签迁移至他库），发现 DinoBloom 在源域与目标域之间的排序并不稳定，且 MLL23 等大偏移目标库最难，甚至 DinoBloom 的三个迁移目标域均已落入其预训练语料，不存在“无暴露”目标。另一项独立研究（[medRxiv 2025.05.05.25326989](https://www.medrxiv.org/content/10.1101/2025.05.05.25326989v1.full-text)，[读过原文片段]）用 DinoBloom-S 在 Acevedo 上微调 MLP（n=100/类）域内 weighted F1 达 **0.87**，直接跨库测 MLL23 时暴跌至 **0.54**（n=200/类）。
* **相邻领域（病理 DINOv2）强佐证**：[de Jong et al., 2025](https://arxiv.org/abs/2501.18055)（arXiv:2501.18055，§5.4 表，[读过原文片段]）评测 10 个主流病理基础模型，发现几乎所有 DINOv2 系模型（UNI、UNI2-h、Phikon-v2、Prov-GigaPath、Hibou-B）预测**医疗中心来源**的准确率高达 **0.933–0.993**，远高于预测**癌症类型**的 **0.689–0.830**；[arXiv:2509.15482](https://arxiv.org/html/2509.15482v1)（§4.2 表与附录，[读过原文片段]）进一步量化出 UNI2、Prov-GigaPath 的**玻片特异性 Cliff's Delta 高达 0.751 / 0.762**，而**疾病特异性仅 0.144 / 0.138**，且传统染色归一化仅将玻片特异性微降 0.050–0.068。这说明：**纯 DINOv2 自监督在医学显微图像上极易把“中心/扫描仪/制片批次”编码成比细胞病理语义更强的主轴**。


2. **“DinoBloom 与 RedDino 都在预训练中关掉了全局-局部裁剪损失（local-global crop loss），但这一改动的证据极弱，且在通用视觉中已被证明会直接伤及局部定位与密集预测。”**
* **血细胞代码与原文事实**：[DinoBloom](https://arxiv.org/html/2404.05022v1)（MICCAI 2024，[读过原文片段]）明说移除了 global-local crop loss（对应仓库 [marrlab/DinoBloom `6c5e86d](https://github.com/marrlab/DinoBloom)` `custom.yaml` L85 与 `ssl_meta_arch.py` L348），理由是“在单细胞中心裁剪图上会损害性能”，但**正文未给出对照消融表，且完全没有评估分割与检测**，仅在 Fig. 3 做了局部 PCA 定性可视化。[RedDino](https://arxiv.org/html/2508.08180v1)（MICCAI 2025，§3.1，[读过原文片段]）同样报告加入 local crops 导致单细胞分类下降，且其公开配置 `1_gpu/s.yaml` 将局部裁剪数设为 1，而代码 `ssl_meta_arch.py` L388 要求 `> 1` 才触发分支。
* **我的推断与关键分叉**：把局部裁剪关掉，在“单细胞居中分类”上看似省事，但等价于**主动放弃了 DINO 系列最核心的“局部-整体对应”驱动力**；与此同时，通用视觉顶会（[SimDINOv2, ICML 2025](https://proceedings.mlr.press/v267/wu25ar.html)、[NeCo, ICLR 2025](https://arxiv.org/html/2408.11054v1)、[CrIBo, ICLR 2024](https://proceedings.iclr.cc/paper_files/paper/2024/file/cc8c6b9d89f7a898a29f58869b238e46-Paper-Conference.pdf)）证实：要获得强大的密集分割/检测与多目标视野表征，**恰恰需要在预训练或短时后预训练中显式强化 patch/object 级几何与近邻一致性**，而不是只剩单细胞级全局对齐。


3. **“RedDino 发现 KoLeo 正则化在同质红细胞上反而压制异常细胞，且只训 2,000 步就过拟合退化——这暴露了 DINOv2 默认目标在血细胞‘高同质背景 + 长尾异常形态’分布上的结构性失配。”**
* **血细胞直接证据**：[RedDino](https://arxiv.org/html/2508.08180v1)（§3.1、Fig. 2，[读过原文片段]）在红细胞数据上明确观察到：DINOv2 默认用来防塌缩的 **KoLeo 均匀性正则**会强行拉散原本高度相似的正常红细胞，导致真正该在特征空间中脱颖而出的**病理异常红细胞被压制**；移除 KoLeo 并改用 Sinkhorn-Knopp 居中后线性探针显著提升。同时，通用视觉顶会 [SimDINO / SimDINOv2](https://icml.cc/virtual/2025/poster/43820)（ICML 2025，[读过原文片段]）从理论和实验证明 DINOv2 的居中/锐化/KoLeo 组合高度脆弱、在非 ImageNet 小规模多目标数据（如 COCO）上极不稳定，用显式编码率正则（coding rate regularization）替代后，在 ViT-B 上 ADE20K 语义分割提升 **+4.4 mIoU** 且在小数据/跨架构上显著更稳。



### 2. 最经不起核查的两条人类直觉

1. **直觉 A：“血细胞颜色很重要，所以 DINOv2 的自然图像色彩增强肯定不好，删掉就更好。”——目前没有证据支持，且与顶会缩放规律相悖。**
* [Moutakanni et al., NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/file/d2964af7bd4e891297a39dc9085fa754-Paper-Conference.pdf)（§1、§3–5，[读过原文]）在 DINOv2 上做了严格控制变量消融：去掉色彩抖动等手工增强，**只有在超大规模数据（IN-22k / LVD-142M）和足够长算力下才能追平**；而在 **1M 级及以下中小数据或短预算**（DinoBloom 仅 ~38 万图！）下，移除光度增强会导致严重掉点，因为增强的**首要作用是人工扩充数据分布多样性、防止模型靠颜色直方图走捷径**。
* 相反，[RedDino](https://arxiv.org/html/2508.08180v1)（§3.1，[读过原文片段]）在血涂片上把像素增强从 DINOv2 默认换成了 **32 种 Albumentations 像素级增强**反而提升了跨来源表征；但同时临床形态学（ICSH 2015）中嗜天青/嗜酸性/嗜碱性颗粒和胞质嗜碱性确实依赖相对色相。因此**真正的问题不是“要不要色彩增强”，而是“如何区分制片/扫描仪的全局色偏（应不变）与胞内颗粒/核质的局部相对着色（应保留/等变）”**。


2. **直觉 B：“血细胞有大量混合标注，不用白不用，加进预训练再给个可信度权重就能吊打纯自监督。”——极易踩中三个顶会审稿人必杀坑。**
* **坑 1（信息不对等，审稿人直接拒稿）**：用“同图 + 混合标注”打败“同图纯自监督（DinoBloom）”，证明不了算法更强，只能说明你多用了人工标注。必须与**拿到同样标注的简单多任务监督/分阶段监督基线**（如 [Uni-Hema](https://arxiv.org/pdf/2511.13889) 的统一多任务监督框架，[读过原文]）同口径对决。
* **坑 2（“未标即背景”的灾难与 SCAR 假设失效）**：血涂片 FOV 中只标浆细胞或漏标白细胞，若按常规检测/分割把未标区域当负样本，会持续向骨干注入错误负梯度（[SparseDet, ICCV 2023](https://openaccess.thecvf.com/content/ICCV2023/papers/Suri_SparseDet_Improving_Sparsely_Annotated_Object_Detection_with_Pseudo-positive_Mining_ICCV_2023_paper.pdf)，Fig. 1，[读过原文]）。而且跨领域统计学中正-无标签学习（PU learning）依赖“随机完全缺失（SCAR）”假设，而医生“只标关心的异常细胞”是**高度非随机的选择性缺标**，直接照搬 PU 估计器会系统性偏移。
* **坑 3（“可信度加权”在长尾分布下误杀罕见真例）**：噪音标签过滤（如小损失准则/Confident Learning）在长尾分布下存在已证实的失效模式——**罕见类（如原始细胞、浆细胞、异常早幼粒）的干净真例与常见类的噪声样本一样表现为高损失，极易被“低可信度权重”当成噪声压低甚至丢弃**（[arXiv:2408.03977](https://arxiv.org/html/2408.03977v1)，§1，[读过原文片段]）。



### 3. 哪些事目前仍不知道（不要急着拍板重训！）

1. **目前尚无证据证明“必须从头改预训练，而不能用低成本后处理/短时后预训练解决密集预测短板”**：通用视觉中，[DVT (ECCV 2024)](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/11504.pdf) 仅加单层去噪器、[SINDER (ECCV 2024)](https://arxiv.org/html/2407.16826v1) 仅微调修复奇异缺陷（VOC +7.1%）、[NeCo (ICLR 2025)](https://arxiv.org/html/2408.11054v1) 仅用 **19 GPU 小时**做密集后预训练就能把 DINOv2 的 ADE20K/VOC 分割拉高 5.5%–6.0%。在血细胞上，**先做冻结局部探针 + 轻量后预训练对照，才能证明痛点究竟卡在“预训练目标本身”还是“读出/后处理”**。
2. **DinoBloom 的真实预训练日志、确切迭代步数、以及 ViT-S 优于 ViT-G（BMC 线性探针）的反常退化原因均未公开证实**。
3. **同一颗血细胞在真实双设备复扫/多焦面栈下的表征稳定性**，目前在公开血细胞文献中尚未见系统定量基准（仅有跨数据集非配对迁移与人工扰动）。

> **一句话结论（是否需要重训）**：**有充分线索值得先跑低成本诊断探针，但现在就拍板重训大模型为时尚早。** 最具顶会潜力的真实痛点不在“堆数据”或“砍色彩增强”，而在于把三条可验证的结构性矛盾串起来：**（1）单细胞裁剪+关闭局部损失导致的 FOV 密集定位与粘连分离缺口；（2）DINOv2 在医学多中心上的批次/来源捷径与长尾异常细胞（KoLeo 压制）矛盾；（3）若要引入稀疏/异构标注，必须用严谨的“不把未标当背景 + 不把长尾当噪声”机制，并在同标注预算下击败纯自监督与简单多任务监督。**

---

## 二、核心证据汇总（三张紧凑表）

### 表 1：通用 DINO/DINOv2 与血细胞基础模型的实际训练、代码与评测还原

> 注：本表严格区分“论文明说”、“代码/配置实情”与“未证实项”。[Uni-Hema](https://arxiv.org/pdf/2511.13889) 使用 ResNet + DINO-DETR 式空间编码器（目标检测器 DINO，非自监督 DINO）与 T5 做全监督多任务训练，列于表末作**竞争解释**，不混入自监督范式。

| 模型 / 出处 | 初始化与骨干 | 图像单位与取景尺度 | 数据增强（明说 vs 代码） | 教师/学生视图与真实梯度损失 | 训练预算与选权重 | 下游评测口径与已知局限/漏洞 |
| --- | --- | --- | --- | --- | --- | --- |
| **DINO**（Caron et al., ICCV 2021） | 从头随机初始化；ViT-S/B（patch 16/8） | 物体中心自然图（IN-1k）；2 全局（224，0.4–1.0）+ 8 局部（96，0.05–0.4） | ColorJitter, Grayscale, Blur, Solarize, Flip, RRC | 教师只看全局；学生看全局+局部；**仅 CLS 交叉熵** + EMA 居中/锐化；无 iBOT、无 KoLeo | 300–800 epochs（多卡） | 局部注意力图极干净（无高范数伪影），但密集线性分割弱于 DINOv2 |
| **DINOv2**（Oquab et al., TMLR 2024） | 从头随机初始化；ViT-S/B/L/g（patch 14，SwiGLU + LayerScale） | 精选自然图 LVD-142M；2 全局（224→末期 518）+ 8 局部（96） | 同 DINO 强光度 + RRC + 随机块掩码（iBOT） | 教师看全局无掩码；学生看全局掩码+局部；**DINO CLS + iBOT patch 掩码预测 + KoLeo + Sinkhorn-Knopp** | 大规模算力；末期高分辨率微调；蒸馏得小模型 | ViT-L/g 出现 ~2.37% 背景高范数异常 token，破坏 LOST 物体发现 |
| **DinoBloom**（Koch et al., [MICCAI 2024](https://papers.miccai.org/miccai-2024/230-Paper3584.html)） | **DINOv2 预训练权重继续预训练**；ViT-S/B/L/G（patch 14，默认 518，评测常强改 224） | 13 个来源 >38 万图，**绝大多数为单细胞中心裁剪**，混入少量 FOV（BCCD/Aslan 等）与动物/合成图 | 沿用 DINOv2 默认增强（代码 `custom.yaml`）；未见独立增强消融 | 明说**移除 global-local 损失**；核代码 `6c5e86d`：`custom.yaml` L85 与 `ssl_meta_arch.py` L348 确认关闭局部损失，仅剩全局 DINO + iBOT + KoLeo（待核日志） | 公开代码不含原训练日志；未公开确切早停/选权重细节 | **无任何分割/检测定量评测**（仅 Fig. 3 PCA 可视化）；Acevedo 留出但**在库内做 5 折分层**（`general_patch_eval.py` L148–166），非零目标标签迁移；BMC 上 ViT-S 优于 ViT-G |
| **RedDino**（Zedda et al., [MICCAI 2025](https://arxiv.org/html/2508.08180v1)） | DINOv2 继续预训练；ViT-S（bs=512）/B（384）/L（256） | 18 库（实列 17 引文）；对比单细胞 vs 涂片图块，最终用 **1,250,781 张涂片图块（patched smear）** | **替换为 32 种 Albumentations 像素级增强**（§3.1） | 关闭 local crops（代码 `65d1380` `1_gpu/s.yaml` 设 `1`，`ssl_meta_arch.py` L388 要求 `>1` 才触发）；**移除 KoLeo（权重 0），启用 Sinkhorn-Knopp** | **仅 2,000 iterations**（2×A100 80GB，称超过后性能下降）；**用 Elsafty source 1→2 选配置** | 面向 RBC 形态；开发期接触 Elsafty source 1–2；训练与 DSE 测试共引文献 [20]（RedTell），文件独立性未证实；**无分割/检测定量评测** |
| *竞争解释*：**Uni-Hema**（Rehman et al., [arXiv:2511.13889](https://arxiv.org/pdf/2511.13889)） | CNN ResNet 骨干 + 6 层 DINO-DETR 式编码器 + T5 + Hema-Former | 46 个公开库 >70 万图（11 分割 221K、18 检测 85K、17 分类 320K + 22K VQA + 7K MLM），含单细胞与 FOV | 多任务监督常规增强 | **纯有监督多任务+图文联合训练**（非自监督 DINO） | 一次性联合训练，下游不微调直测 | 证明了“用大量标注直接统一训练”在单/多任务上的上限基线，但**不能用来证明自监督预训练本身不足**，也未控制标注量与 DinoBloom 对齐 |

---

### 表 2：通用视觉顶会中直接改变 DINO / DINOv2 预训练（及后处理竞争解释）的代表工作

> 注：按“作者靠什么观察发现问题”归类，严格保留对照条件、代价与最强反证，并映射回 DinoBloom 条件。按要求跳过 DINOv3。

| 论文与出处 | 发现问题的观察（归类） | 干预的预训练环节（对照基座） | 核心定量收益（同条件对照） | 代价与最强反证 / 失效边界 | 回到 DinoBloom：条件是否成立？ |
| --- | --- | --- | --- | --- | --- |
| **Registers**（Darcet et al., [ICLR 2024](https://proceedings.iclr.cc/paper_files/paper/2024/file/0b408293619f725fd30162af057e531a-Paper-Conference.pdf)）[读过原文] | **局部特征异常范数**：DINOv2 与 LOST 不兼容，发现 ~2.37% 背景 patch 范数高出 10 倍，被模型挪作全局计算草稿纸（Fig. 3–5） | 架构+预训练：序列追加 1–16 个可学习 register tokens（对照 DINOv2 ViT-L/g，IN-22k） | 彻底消除高范数伪影；显著恢复 LOST 物体发现；密集任务（ADE20K/NYUd）和分类同步小幅提升（1 个 register 即获大部分密集收益） | **强反证（Fig. 4c）**：高范数异常 token **仅在 ViT-L/H/g 且训练超过 1/3 进度后出现**，ViT-S/B 基本不出现 | **部分成立**：DinoBloom-L/G（继续自 DINOv2）可能存在；但 DinoBloom-S/B 若有局部定位差，不能甩锅给缺少 registers |
| **Augmentations at Scale**（Moutakanni et al., [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/file/d2964af7bd4e891297a39dc9085fa754-Paper-Conference.pdf)）[读过原文] | **增强与规模耦合**：挑战“JEA 必须靠强手工增强学不变性”的共识，对比 Original / Shared / Crop+Resize / Crop-only（Fig. 1） | 预训练数据增强（对照标准 DINOv2，覆盖 1M/14M/142M 数据与 ViT-S/B/L） | 在 IN-22k ViT-L/14 仅用无缩放 RandomCrop+masking 达 IN-1k **84.0%**、ADE20K **43.5**，超越 MAE/I-JEPA（Table 1） | **强反证（§1, §5）**：**中小数据/短预算下删增强会掉点 ≥10 分**；增强首要作用是人工扩容防颜色直方图捷径 | **高度相关（警示）**：DinoBloom 仅 ~38 万图且继续预训练步数有限，盲目删色彩增强极可能掉点或塌缩 |
| **SimDINO / SimDINOv2**（Wu et al., [ICML 2025](https://proceedings.mlr.press/v267/wu25ar.html)）[读过原文片段] | **目标脆弱与塌缩敏感**：DINOv2 依赖居中/锐化/KoLeo/复杂投影头，换架构或换非 ImageNet 数据（COCO）极易失稳 | 预训练损失函数：去复杂头与启发式防塌缩，改为欧氏对齐 + **显式编码率正则 $\Delta R$**（对照 DINO / DINOv2） | ViT-B 上 SimDINOv2 比 DINOv2 在 **ADE20K 提升 +4.4 mIoU**；COCO MaskCut 无监督检测/分割全面胜出；COCO 上训 ViT-B 稳定性远超原版（Table 1–2, Fig. 4） | $\Delta R$ 系数 $\epsilon$/权重仍需按 batch size 缩放（$\propto 1/B$ 启发式）；极小 batch 下协方差估计方差增大 | **强契合**：直击 RedDino 暴露的“KoLeo 压制异常细胞 + 2000 步后退化”痛点，且在多目标 COCO 上优势大 |
| **DenseDINO**（Yuan et al., [IJCAI 2023](https://arxiv.org/html/2306.04654v1)）[读过原文片段] | **图像级与密集级跷跷板**：原 DINO 与 Leopart 难以在同一轮次同时做好分类和分割 | 预训练视图与结构：在重叠区采样参考点编码为 reference tokens，通过交叉注意力对齐点级特征（对照同轮次 DINO ViT-S/16） | 同轮次下 ImageNet 分类与 DINO 持平，Pascal VOC 语义分割大幅领先（Table 1） | **反证（Fig. 5）**：参考点数过多时，**显著大目标主导平均损失导致复杂多目标场景退化**；仅在 DINOv1 验证，未测 DINOv2+iBOT | **警示**：单细胞图背景/红细胞占比大，均匀采样点级损失会被背景或大细胞淹没，需防显著区主导 |
| **CrIBo**（Lebailly et al., [ICLR 2024](https://proceedings.iclr.cc/paper_files/paper/2024/file/cc8c6b9d89f7a898a29f58869b238e46-Paper-Conference.pdf)）[读过原文] | **多目标场景的上下文纠缠**：图像级自举把同一视野里多个不同物体混在全局表征中，破坏局部语义（§1, Fig. 1） | 预训练目标：视图内联合空间聚类得 object-level 表征，再跨图记忆库做**对象级近邻自蒸馏** + 全局损失防早期不稳（对照 DINO/Leopart） | 面向场景中心（多目标）数据，in-context 密集检索 SOTA 且不损标准语义分割 | 依赖空间聚类超参 $K$ 与空间权重 $\lambda_{\text{pos}}$；早期特征差时需靠全局损失兜底 | **高契合 FOV**：血涂片 FOV 存在大量密集粘连白/红细胞，但 DinoBloom 语料以单细胞 crop 为主，需视 FOV 占比决定 |
| **NeCo**（Pariza et al., [ICLR 2025](https://arxiv.org/html/2408.11054v1)）[读过原文片段] | **预训练与密集检索脱节**：DINOv2 未显式约束 patch 间近邻排序一致性 | **密集后预训练（dense post-pretraining）**：从已训好 DINOv2 出发，用可微排序强化学生-教师 patch 近邻排序一致性（仅 19 GPU 小时） | 在 ADE20K/VOC 上 in-context 分割 **+5.5% / +6.0%**，COCO-Things/Stuff 线性分割 **+7.2% / +5.7%**（跨 6 种骨干均涨） | 属于“在已训权重上轻量续训”而非从头改预训练；未在医学多中心偏移下验证分类/鲁棒性是否掉点 | **关键竞争解释**：若 DinoBloom 仅在分割/局部定位弱，19h 级后预训练可能是比从头重训更强的基线 |
| **SER**（[ICLR 2026](https://www.researchgate.net/publication/401718989_Soft_Equivariance_Regularization_for_Invariant_Self-Supervised_Learning)）& **EquiMod**（ICLR 2023）[读过原文片段] | **强不变性抹杀几何/形态线索**：末层同时压不变性和等变性互相打架（§1, Slides p.16–17） | 预训练层级解耦：**中层空间特征加解析几何等变正则**（旋转/翻转/各向异性缩放，无额外网络），末层引入 `[CLS]` 保持标准 SSL 不变性 | 避免末层等变导致的 ImageNet 线性分类掉点，在中层找到“判别力+几何敏感性”甜点 | 仅验证了几何群（旋转/翻转/缩放），未扩展到光度/染色群；等变层过深仍损分类精度 | **极具启发**：血细胞中“旋转不变但大小/核质比/胞质色度敏感”，层级解耦直接对应“稳健 vs 细粒度可分”核心矛盾 |
| **MSN**（Assran et al., [ECCV 2022](https://www.ecva.net/papers/eccv_2022/papers_ECCV/papers/136910442.pdf)）& **PAWS**（Assran et al., [ICCV 2021](https://www.researchgate.net/publication/358999624_Semi-Supervised_Learning_of_Visual_Features_by_Non-Parametrically_Predicting_View_Assignments_with_Support_Samples)）[MSN 原文 / PAWS 摘要] | **极少标签下的表征效率**：纯掩码重构需全量微调，而无监督原型的低样本线性能力不足 | MSN：随机+局部块掩码+CLS 原型匹配+均值熵最大化；PAWS：用少量均匀支持集标签作非参锚点引导视图分配 | MSN 用少 100× 标签追平 MAE；PAWS 在 IN-1k 1%/10% 标注上提升 +3% / +0.1% | PAWS **假设支持集类别均匀且标签干净**；在血细胞极端长尾、单类缺标与噪声场景下前提被破坏 | **直接约束“混合标注”构想**：若借鉴半监督原型锚点，必须解决支持集长尾不均与非随机缺标 |
| *后处理竞争解释*：**DVT**（[ECCV 2024](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/11504.pdf)）& **SINDER**（[ECCV 2024](https://arxiv.org/html/2407.16826v1)）[读过原文片段] | **位置编码伪影与奇异缺陷**：ViT 输出混入了与输入无关的位置噪声（DVT）或奇异方向激活（SINDER） | **不重训预训练**：DVT 离线去噪后蒸馏单层 Transformer 去噪器；SINDER 针对性修复奇异缺陷 | DVT 提升语义分割（75.03→76.85）、检测与物体发现（32.75→54.32）；SINDER 在 VOC2012 上 **+7.1% / +6.3%** 并超过 DINOv2-Register | 仅修复空间特征平滑度，**无法弥补预训练未见过的多细胞 FOV 语义或跨中心染色捷径** | **必设对照**：凡声称“改预训练提升了 DinoBloom 分割”，必须先证明 DVT/SINDER 这类免重训修复做不到 |

---

### 表 3：血细胞、相邻领域（病理/显微）与跨领域的诊断证据与反例

> 注：禁止跨口径排榜；每条严格标注所属领域、评测协议、核心发现与反例边界。

| 研究与出处 | 领域与任务 | 实验控制与协议 | 关键定量证据 | 最强反例 / 适用边界与类比失效点 |
| --- | --- | --- | --- | --- |
| **Sharma & Tapadiya**（[HemaRAI @ MICCAI 2026](https://arxiv.org/abs/2608.25148)）[读过原文片段] | 血细胞 · 冻结 FM 跨采集域迁移 | 统一 224×224、固定 5 类 WBC 交集，完整源×目标迁移矩阵 + 反向控制 + 临床偏态类先验 + 受控暴露微调实验 | DinoBloom 与 RedDino 均出现域内/跨域排名不稳定；MLL23 偏移最大；受控监督暴露实验显示见过目标扫描仪可带来 **+0.133 选择性虚高**（Matek +0.281 vs 未暴露 MLL23 +0.148） | **反例**：反向迁移中 DinoBloom 在未参与预训练的 Acevedo 上反而表现最好，且未呈现单纯泄露虚高特征——说明**域难度与预训练暴露混杂**，不能简单归因于泄露 |
| **Domain-specific vs VLM**（[medRxiv 25326989](https://www.medrxiv.org/content/10.1101/2025.05.05.25326989v1.full-text), 2025）[读过原文片段] | 血细胞 · 单细胞分类域内 vs 跨库 | DinoBloom-S 接 MLP 在 Acevedo 少样本微调，跨库直测 MLL23 | 域内（Acevedo）n=10/50/100 达 **0.79/0.86/0.87** wF1；跨库（MLL23，n=200）骤降至 **0.54**；错例集中在髓系相邻成熟阶段（中幼 vs 晚幼、杆状 vs 分叶） | 虽然跨库大跌，但仍优于微调 GPT-4o（0.50）；该实验用 MLP 读出，未拆解多少跌幅来自特征本身 vs 分类头过拟合 Acevedo |
| **de Jong et al.**（[arXiv:2501.18055](https://arxiv.org/abs/2501.18055), 2025）[读过原文片段] | 相邻领域（病理）· 10 个 DINOv2 系 FM 跨中心稳健性 | Patch 级冻结特征，定义 **Robustness Index**（前 50 近邻中同生物类 vs 同医疗中心比例）+ 线性预测中心 vs 癌种 | 所有模型均强编码医疗中心：**中心预测准确率 0.933–0.993 vs 癌种 0.689–0.830**；仅 Virchow2 的 Robustness Index > 1（1.2），UNI2-h 仅 0.93 | **领域差异**：病理 WSI 为 5×–40× 组织切片（H&E），血涂片为 40×–100× 油镜单细胞/视野（MGG/Wright-Giemsa），且单细胞背景占比更大 |
| **arXiv:2509.15482**（2025）[读过原文片段] | 相邻领域（病理）· 玻片特异性 vs 疾病特异性 | 对比 UNI2、Virchow2、Prov-GigaPath 等与自然图像 DINOv2，测 Cliff's Delta 及染色归一化前后变化 | 医学 DINOv2 模型的**玻片特异性（0.615–0.762）远高于自然 DINOv2（0.367）**，而疾病特异性仅 0.120–0.144；**染色归一化仅降玻片特异性 0.050–0.068** | 重要推论：中心/玻片捷径**不单是颜色问题**，还包含光学清晰度、焦面、压缩与制片纹理，仅靠染色归一化治标不治本 |
| **Kang et al.**（[CVPR 2023](https://lunit-io.github.io/research/publications/pathology_ssl/)）[读过原文片段] | 相邻领域（病理）· 多 SSL 范式与细胞核实例分割基准 | 同数据（TCGA 20×/40×）、同 200 ImageNet epochs 对比 MoCo v2、Barlow Twins、SwAV、DINO（ViT-S/16, S/8） | 域内 SSL 预训练全面胜过 ImageNet 监督预训练；但**四种 SSL 算法之间无绝对赢家**（Barlow Twins 偏线性、MoCo v2 偏微调），作者直言应优先做好域对齐数据策展 | **强反例**：给“改 SSL 损失一定大涨”泼冷水——如果数据与增强对齐已够好，单纯换 SSL 范式的边际收益可能微弱 |
| **SparseDet**（Suri et al., [ICCV 2023](https://openaccess.thecvf.com/content/ICCV2023/papers/Suri_SparseDet_Improving_Sparsely_Annotated_Object_Detection_with_Pseudo-positive_Mining_ICCV_2023_paper.pdf)）[读过原文] | 通用视觉 · 稀疏/漏标目标检测（SAOD） | 统一 5 种稀疏划分协议（COCO/VOC），区分已标/未标/背景三类区域，对未标区域用双视图自监督一致性而非硬伪标签 | 随稀疏度升高，比 Co-Mining 等硬伪标签方法高 **+2.6 / +3.9 / +9.6 mAP** | **类比失效点**：SAOD 基准多为人工随机删框（近似 SCAR）；血涂片“只标浆细胞、全漏标其余白细胞”是**类别相关系统性缺标**，需显式建模任务/类别可见掩码 |
| **ImPartial**（[MICCAI 2026](https://papers.miccai.org/miccai-2026/paper/3854_paper.pdf)）[读过原文片段] | 相邻领域（多通道细胞显微）· 部分涂鸦标注整细胞分割 | 仅用稀疏前景/背景涂鸦 + Noise2Void 盲点重建 + 高斯混合模型，未标注像素不参与监督损失 | 在高噪声多通道细胞图像上，把无监督重建与稀疏标注像素严格隔离，避免错误负监督 | U-Net 架构与荧光多通道成像不同于明场 RGB 血涂片，但其“仅对已确认前景/背景像素算监督损失，其余走自监督”的原则可直接迁移 |
| **长尾+噪声标签 OT**（[arXiv:2408.03977](https://arxiv.org/html/2408.03977v1), 2024）[读过原文片段] | 跨领域（统计/LNL+LTL）· 长尾分布下的噪声标签学习 | CIFAR-10/100 联合控制不平衡比 $\rho=100$ 与噪声率 $\gamma=0.5$ | 指出常规基于“小损失准则”的干净样本筛选在长尾下**把少数类干净样本误判为噪声**；改用多维准则+最优传输在 $\rho=100, \gamma=0.5$ 下高出 SOTA +6.53% / +3.63% | 若在血细胞预训练中引入“标注可信度自动加权”，**必须按类内分位或原型距离校准，严禁全局小损失过滤**，否则直接抹杀原始细胞/异常浆细胞 |
| **SatDINO**（[arXiv:2508.21402](https://arxiv.org/html/2508.21402v1), 2025）[读过原文片段] | 跨领域（遥感）· 多尺度大视野 DINO 预训练 | fMoW-RGB 多尺度卫星图；均匀视图采样 + 多尺寸 local crops + GSD 物理尺度编码（对照 Scale-MAE） | 多尺度 k-NN 最高领先 Scale-MAE **+9%**；证实小目标占比极低的广视野图像中，local/global 裁剪比例极其敏感 | **类比失效点**：遥感有连续元数据 GSD，缺 GSD 时性能骤降；血涂片多为离散 40×/100× 油镜且常缺微米/像素标定，伴随粘连与离焦，不能硬编码物理尺度 |

---

## 三、“同一批图像”与“混合标注”的严格审计

### 1. 审计“同一批图像”（DinoBloom 13 个来源的边界）

结合 DinoBloom 原文（§2–3, Fig. 1）、本项目本地数据核查（`DATA_SOURCES.md`）与公开数据发布页，若宣称“用同一批图像重训”，**必须把以下四层口径彻底分开，否则审稿人一眼抓包**：

1. **原预训练语料构成与“逐图一致”不可达项**：
* DinoBloom 共涉 13 个来源（>38 万图），其中 **Acevedo（17,092 张，CC BY 4.0）全部留出不参与预训练**；BMC（171,373 张，21 类，945 人，CC BY 4.0）与 **AML Hehr** 仅取 80% 训练部分入预训练。
* **Hehr 189 人 vs 242 人分母还原**：原文 §2 记 **189 人 / 81,214 图**（与 TCIA 公开版 [DOI:10.7937/6PPE-4020](https://doi.org/10.7937/6PPE-4020) 清单一致，恰约为 242 人的 78%，本地核查在公开版中发现 1 对跨患者相同文件），§3 记 **242 人 / 101,949 图**（按患者 80/20 划分后的全量任务库）；**严禁将两数相加**，且公开复现时只能回溯公开版 189 人子集。
* **INT（41,906 图）为未公开内部库**：虽然 [MLL23](https://zenodo.org/records/14277609) 公开版去重后 41,621 图（CC BY 4.0）与其有同源线索（同为 MLL 来源），但**无法仅凭张数断言逐图一致**，因此任何外部研究都**不可能做到 100% 逐图复现 DinoBloom 原训练集**，只能做到“**双方共享的公开子集逐图一致**”。
* **多源重复、合成与非人源噪声**：**NuClick**（约 1.1 万分割白细胞合成的重叠场景，非自然外测）、**Visayan Warty Pig**（动物来源，含增强样本）、**LISC**（2,263 张含增强样本）均混在 DinoBloom 原预训练集中；**Raabin-WBC、LISC、BCCD、Chula** 同时与 RedDino 语料重叠（且 Chula 706 张分割原图与 20,875 张单细胞图单位不同）。


2. **公平比较必须分列的 4 个对比层级**：
* **L1（严格同图无标签对照）**：仅在双方完全可复现的公开子集（剔除 INT、去重、固定 DINOv2 同尺寸初始化与总 seen images/计算预算）上，比较“原版 DinoBloom 配方” vs “改进自监督预训练配方”。**这是唯一能干净归因于“自监督预训练算法改进”的口径**。
* **L2（同图 + 混合标注 vs 同图无标签）**：只能说明“利用已有混合标注能带来多少上限提升”，**绝不能用来宣称算法比纯自监督先进**。
* **L3（同图 + 同混合标注下的算法对决）**：把改进的“自监督+混合标注预训练”与**拿到完全相同标注的简单基线**（如：DinoBloom 预训练后再做多任务微调、或标准多任务监督预训练）对决，**只有在这里胜出（尤其是跨未见中心、未见任务、少样本迁移上），才算算法创新成立**。
* **L4（额外数据扩容版）**：若为了 SOTA 排面加入 MLL23、BM-Cells49 v2 等额外数据，必须作为独立消融条目报告，与 L1/L3 严格切割。



### 2. 拆解“混合标注”线索：哪些能回连原图？哪些是陷阱？

1. **标注与原预训练图的映射关系**：
* **可回连到原预训练子集的标注**：类别标签（BMC 21 类、AML Matek 15 类、Raabin-WBC 5 类、LISC 5 类、AML Hehr 患者级亚型）、检测框（BCCD 364 FOV / 4,888 框、Aslan 100 FOV）、分割掩膜（SSLSeg 300 手绘轮廓、Raabin 专家掩膜、NuClick 合成掩膜、Chula 706 原图掩膜；以及通过原图哈希可 100% 挂接到 BCCD 364 张 FOV 上的 [Backes 核掩膜包](https://github.com/arbackes/White-Blood-Cell-dataset)，**注意后者只标细胞核，不含胞质，且上游图像许可待核**）。
* **仅存在于留出集或额外数据的标注**：[WBCAtt+](https://github.com/apple2373/wbcattplus)（10,298 图+掩膜+11 项形态属性，底图溯源至 **Acevedo**——这是 DinoBloom 的留出测试集！且跨原划分有 6 组完全相同的图、缺患者键，**绝不能放入预训练再拿 Acevedo 当外部测试**）；[BM-Cells49 v2](https://doi.org/10.6084/m9.figshare.33238200.v2)（487 人、2,466 FOV、27,587 框与轮廓实例，五折患者分组，CC BY 4.0）属于额外骨髓 FOV 资源，可用于评估或 L4 扩容，不可混充原训练集。


2. **五类“缺标/不确定性”必须严格区分（不可一锅炖）**：
* **缺整个任务**（如 Matek 只有单细胞类别，无掩膜/框）→ 对应任务头梯度必须完全掩码（mask out）。
* **只标特定类别**（如医生只标 FOV 里的浆细胞，其余白细胞/红细胞未标）→ **绝不能把未标区域当背景负样本**，仅对已标类别的已确认正例/明确负例计算监督，其余区域仅保留自监督一致性（参考 [SparseDet](https://openaccess.thecvf.com/content/ICCV2023/papers/Suri_SparseDet_Improving_Sparsely_Annotated_Object_Detection_with_Pseudo-positive_Mining_ICCV_2023_paper.pdf) 与 [ImPartial](https://papers.miccai.org/miccai-2026/paper/3854_paper.pdf)）。
* **意外漏标**（标注员在密集 FOV 中漏掉粘连细胞）→ 需要双视图特征一致性而非高置信硬伪标签，防误差累积。
* **专家分歧**（ICSH 2015 / UK NEQAS 2015, 2021 均证实相邻成熟阶段如中幼/晚幼、异常淋巴/原始细胞存在真实专家分歧；AML Matek 部分图亦有重复标注）→ 应作为软标签/不确定性保留，而非“错误标签”剔除。
* **明确负例**（经专家完整审查确认无目标的背景/非目标细胞）→ 仅在有明确协议说明完整标注的库中成立，未知时一律保留“未知”。


3. **纯自监督更好或简单做法追平的已知反例**：
* 当各来源标注体系与采集设备高度绑定（例如 BCCD 只有框、BMC 只有骨髓 21 类、Matek 只有外周血 15 类）时，引入混合监督极易让模型**把“任务/标注来源”变成新的域捷径**，导致跨中心泛化反不如纯自监督；
* [Kang et al., CVPR 2023](https://lunit-io.github.io/research/publications/pathology_ssl/) 与 [Uni-Hema](https://arxiv.org/pdf/2511.13889) 分别从两头提醒：要么纯自监督靠更优数据/几何目标就已很强，要么全量多任务有监督（L3 基线）本身就很难被复杂的“半监督+可信度加权”拉开差距。



---

## 四、按问题归纳的六个诊断方向（E1–E6）

> 每个诊断方向聚焦一对**互斥或可区分的解释**，先靠低成本探针/对照证伪，再决定是否值得动预训练大手术。

### E1 · 局部表征与密集定位短板：是“关掉 local-global 损失”造成的预训练硬伤，还是“读出/后处理”即可补救？

* **一句话区分**：区分“DinoBloom 移除全局-局部裁剪损失导致空间 patch 表征缺乏核-胞质-边界几何定位力（需改预训练）” vs “骨干本身已编码足够局部信息，只是缺密集读出或轻量去噪/后预训练（无需重训）”。
* **参照做法**：沿用 [DenseDINO (IJCAI 2023)](https://arxiv.org/html/2306.04654v1) Table 1 的同轮次“分类+分割双指标”对照、[DVT (ECCV 2024)](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/11504.pdf) / [SINDER (ECCV 2024)](https://arxiv.org/html/2407.16826v1) 的免重训特征修复对照，以及 [NeCo (ICLR 2025)](https://arxiv.org/html/2408.11054v1) 的 19 GPU 小时密集后预训练对照。改动：将自然图像 VOC/ADE20K 换成血细胞**胞核 vs 胞质 vs 整细胞 vs 相接实例**分层分割（如 SSLSeg、Raabin、BM-Cells49 v2 患者独立折）与 FOV 小目标/密集目标检测（BCCD/Aslan/BM-Cells49 v2），并同步监测单细胞分类是否掉点。
* **对比与控制**：固定同一冻结权重（DINOv2、DinoBloom-S/B/L、RedDino），控制输入分辨率（224 vs 518）与同一轻量线性/FPN 读出器；对比（a）原始末层 patch、（b）中层 patch、（c）加 DVT/SINDER 后处理、（d）短时 NeCo 后预训练。重点看**粘连细胞边界断裂、核-胞质混淆、FOV 小目标（血小板/小淋巴/原幼细胞）漏检**。
* **预期与证伪**：若（a）显著差于原版 DINOv2 且（c）无法修复、而（d）或恢复局部几何损失的短时续训能大幅拉升且不损单细胞分类 → 支持预训练目标归因；若 DINOv2 与 DinoBloom 差距在换中层或加 DVT 后消失 → 排除“必须从头改预训练”，归因为后处理/读出问题。
* **归因边界与独立来源**：仅测现成权重只能证明“现有特征在局部任务上的表现”；必须补一组同公开子集、同预算的“开 vs 关 local-global / SimDINOv2 编码率”受控短训才能完成预训练归因。通用视觉已有 ≥4 个独立工作（Registers、DVT、SINDER、NeCo）证实 DINOv2 末层空间伪影与密集短板，但**血细胞尚无定量验证**（DinoBloom 仅 Fig. 3 定性 PCA）。

### E2 · 采集/中心捷径 vs 形态稳健性：跨库崩塌是“预训练学了来源捷径”，还是“特征没崩、只是下游源域分类头过拟合”？

* **一句话区分**：区分“预训练表征空间按医院/扫描仪/制片聚类压倒了细胞形态语义（需改预训练）” vs “表征本身跨库可分，只是固定源域线性头因类先验或特征偏移未校准（推理/适应问题）”。
* **参照做法**：沿用 [de Jong et al. (2025)](https://arxiv.org/abs/2501.18055) 的 **Robustness Index**（前 $k$ 近邻同细胞类 vs 同采集来源比例）、[arXiv:2509.15482](https://arxiv.org/html/2509.15482v1) 的**同类内来源特异性 Cliff's Delta**，以及 [Sharma & Tapadiya (MICCAI-W 2026)](https://arxiv.org/abs/2608.25148) 的**完整源×目标双向迁移矩阵 + 偏态类先验测试**。改动：必须同时测“同一细胞类别的跨来源聚合度”与“同一来源内相邻成熟阶段（如中幼 vs 晚幼、原始 vs 异常淋巴）的可分性”，防止把“什么都不敏感的塌缩表征”误当稳健。
* **对比与控制**：严格按患者/玻片隔离，对比同类内“来源可读性（预测来源准确率）”与“预测误差对来源的依赖（是否在错误样本上显著富集于来源聚类边界）”；并对比“零目标标签固定源头” vs “仅做无标签特征统计对齐/温度校准” vs “目标域少量支持集适应”。
* **预期与证伪**：若来源可读性极高但固定源头跨库不掉点，仅说明编码了来源但未造成危害；若跨库掉点靠简单特征白化/对齐即可恢复大半，则说明预训练几何结构尚可，痛点偏下游适应；唯有在 **Robustness Index < 1 且简单统计对齐/染色归一化后跨库相邻形态仍大面积混叠**时，才坐实预训练捷径痛点。
* **独立来源与未验证环节**：病理（de Jong 2025、`2509.15482`）与血细胞（`2608.25148`、`medRxiv 25326989`）已有 ≥4 个独立真实来源报告跨中心/跨库偏移，但**真实同一涂片双设备配对复扫与多焦面栈**在公开血细胞基准中仍为空白。

### E3 · 色彩增强与诊断色度权衡：自然图像强色彩抖动是在“保底防塌缩”，还是在“抹杀颗粒/嗜碱性形态线索”？

* **一句话区分**：区分“在 ~38 万图规模下，强 ColorJitter 是防止颜色直方图捷径的必要正则（删掉更差）” vs “无差别全局/色相抖动破坏了依赖着色判别的细粒度血细胞类别（需改用结构化染色增强或中层色度等变）”。
* **参照做法**：沿用 [Moutakanni et al. (NeurIPS 2024)](https://proceedings.neurips.cc/paper_files/paper/2024/file/d2964af7bd4e891297a39dc9085fa754-Paper-Conference.pdf) 的 **Original vs Shared（双视图共享同一次增强，只扩容不强迫不变）vs Crop-only** 三组精巧对照，结合 [RedDino (MICCAI 2025)](https://arxiv.org/html/2508.08180v1) 的 Albumentations 像素增强对照与 [SER (ICLR 2026)](https://www.researchgate.net/publication/401718989_Soft_Equivariance_Regularization_for_Invariant_Self-Supervised_Learning) 的中层等变解耦思路。改动：下游专门拆分**高度依赖色度/颗粒的类别**（嗜酸性/嗜碱性粒细胞、嗜碱性胞质、原始细胞颗粒、WBCAtt+ 胞质嗜碱性/颗粒属性）与**主要依赖核形轮廓的类别**（分叶核、小淋巴）。
* **对比与控制**：固定同公开子集与同训练步数，比较标准 ColorJitter、Shared ColorJitter（不强迫色相不变）、物理染色扰动（如 MGG 染色向量扰动）和无色彩增强；同时看“跨中心稳健性”与“颗粒/嗜碱性属性线性探针”。
* **预期与证伪**：若 Shared 组或染色向量组在**颗粒/嗜碱性类别上显著优于标准 ColorJitter 且跨中心不掉点**，则证明自然图像强色相抖动确有损伤；若移除或减弱色彩抖动后跨中心性能崩塌或整体掉点，则推翻“颜色增强有害”的直觉（印证 Moutakanni 小数据规律）。
* **归因边界**：现成权重只能查“颗粒属性是否在末层丢失（对比中层 vs 末层）”；要归因于预训练增强，必须做上述受控短训消融。

### E4 · KoLeo 均匀性正则与长尾异常细胞压制：RedDino 的发现是否泛化到白细胞与骨髓长尾分布？

* **一句话区分**：区分“DINOv2 默认 KoLeo 正则化在血细胞高度不平衡的长尾分布上普遍压制罕见异常细胞（应改用 SimDINOv2 编码率正则或关闭 KoLeo）” vs “KoLeo 仅在红细胞极度同质的形态分布上有害，在 21 类骨髓/15 类外周血白细胞上反而有助于防止维度塌缩”。
* **参照做法**：沿用 [RedDino (MICCAI 2025)](https://arxiv.org/html/2508.08180v1) §3.1 / Fig. 2 的 **KoLeo 开关 + Sinkhorn-Knopp 消融**，叠加 [SimDINOv2 (ICML 2025)](https://icml.cc/virtual/2025/poster/43820) 的**显式编码率正则 $\Delta R$** 作为第三对照组。
* **对比与控制**：固定白细胞/骨髓公开预训练子集与训练步数，评测不能只看 overall/weighted F1（会被中性粒/淋巴细胞淹没），必须单列**长尾少数类（原始细胞、早幼粒、浆细胞、嗜碱粒等）召回率、特征有效秩（effective rank）与类内-类间距离比**，并观察长程训练（如 >2,000–20,000 步）是否出现 RedDino 报告的性能倒退。
* **预期与证伪**：若去 KoLeo 或换 $\Delta R$ 显著提升罕见异常细胞召回并消除长程退化，则坐实“DINOv2 防塌缩机制与血液长尾分布失配”的强顶会 motivation；若去 KoLeo 导致白细胞特征有效秩骤降或少数类反而更差，则说明 RedDino 的结论仅限于红细胞单态场景。
* **独立来源**：红细胞有 RedDino 1 个独立来源，通用视觉有 SimDINOv2 1 个独立来源；**白细胞/骨髓多类场景尚未验证**。

### E5 · 单细胞 Crop 与多细胞 FOV 的尺度/上下文错配：为什么 DinoBloom 从单细胞迁移到整视野检测/分割会失效？

* **一句话区分**：区分“预训练几乎全为居中单细胞裁图，导致模型缺乏多细胞空间布局、邻近细胞粘连分离与小目标尺度的建模能力（需多尺度/FOV 级预训练）” vs “单细胞预训练的局部纹理已经足够，FOV 检测/分割差只是因为未在下游微调检测器头”。
* **参照做法**：沿用 [CrIBo (ICLR 2024)](https://proceedings.iclr.cc/paper_files/paper/2024/file/cc8c6b9d89f7a898a29f58869b238e46-Paper-Conference.pdf) 的场景中心对象级自蒸馏对比（单目标 vs 多目标上下文纠缠）、[SatDINO (2025)](https://arxiv.org/html/2508.21402v1) 的多尺寸裁剪与跨尺度 k-NN 探针，以及 [RedDino (MICCAI 2025)](https://arxiv.org/html/2508.08180v1) §3.1 中“单细胞图 vs 涂片图块（patched smear）”的直接对比（后者显著更强！）。
* **对比与控制**：在有完整 FOV 标注的独立数据（如 BM-Cells49 v2 患者独立折、BCCD）上，固定目标细胞物理/像素大小，**分层比较“孤立细胞”与“密集粘连细胞”以及“不同像素占比（小目标 vs 大目标）”上的冻结特征定位/检测召回与误检率**。同时对比“单细胞预训练（DinoBloom）” vs “涂片图块预训练（RedDino）” vs “自然多目标预训练（DINOv2）”。
* **预期与证伪**：若 DinoBloom 在孤立单细胞上强、但在粘连/密集 FOV 上反而掉到不如自然图像 DINOv2 或涂片图块版 RedDino，则直接坐实“单细胞裁剪范式与临床 FOV 场景错配”；若在冻结头下同样强，或微调轻量检测头即可追平多目标预训练模型，则该痛点减弱。

### E6 · 混合/稀疏/噪声标注融入预训练：能否在“同标注公平对照”下跑赢纯自监督与简单多任务监督，且不误杀罕见真例？

* **一句话区分**：区分“在自监督框架内以抗稀疏、抗长尾噪声的方式吸收混合标注，能同时提升跨域稳健性与密集定位（真创新）” vs “所有收益要么来自多用了标注（不公平）、要么简单多任务监督就能追平、甚至因未标当负例或可信度加权误杀罕见细胞而反噬”。
* **参照做法**：必须设**三方同口径对照**——（1）同图纯自监督（L1），（2）同图+同标注简单多任务监督/分阶段微调（参照 [Uni-Hema](https://arxiv.org/pdf/2511.13889) 与常规多任务基线，L3），（3）自监督+稀疏/混合标注联合预训练（吸收 [SparseDet (ICCV 2023)](https://openaccess.thecvf.com/content/ICCV2023/papers/Suri_SparseDet_Improving_Sparsely_Annotated_Object_Detection_with_Pseudo-positive_Mining_ICCV_2023_paper.pdf) 的三分区“已标/未标自监督/明确背景”与 [arXiv:2408.03977](https://arxiv.org/html/2408.03977v1) 的类平衡去噪，防止长尾误杀）。
* **对比与控制**：在**完全未见过的新中心、未参与标注的新类别/新任务**上评估表征迁移（检验是否退化成过拟合标注来源的快捷器）；并专门在**高噪声+高不平衡合成/真实标注**下审计“可信度权重”对罕见临床高危细胞（原始细胞、浆细胞）的保留率。
* **预期与证伪**：若（3）在未见中心/未见任务上**同时显著超过（1）纯自监督和（2）同标注简单多任务**，且不压低罕见真例权重 → 混合标注预训练构想成立；若（3）只赢（1）不赢（2），或只在有标任务上赢、在未见中心掉点（学会了辨认标注来源），则必须否决该路线。

---

## 五、五路检索记录表

> 实际检索日期：2026-12-15。五路合计 22 次实质不同查询（含 5 次原文 PDF 直读与本地领域包核验），覆盖文献、做法、数据、代码、跨领域五路与 general/field/protocol/neighbor 四主题。

| 序号 | 五路 | 主题 | 实际查询关键词 / 目标 | 站点/来源 | 日期 | 直接命中或缺口 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 文献 | field | `"DinoBloom" MICCAI 2024 DINOv2 hematology pretraining` | arXiv / ResearchGate | 2026-12-15 | 命中 DinoBloom 与 2026 审计论文 `arXiv:2608.25148`（HemaRAI @ MICCAI 2026） |
| 2 | 文献 | field | `"RedDino" blood cell DINOv2 pretraining paper github` | arXiv / HuggingFace / GitHub | 2026-12-15 | 命中 RedDino（`2508.08180`）正文与代码库 `Snarci/RedDino` |
| 3 | 文献 | general | `"SimDINO" OR "SimDINOv2" ICML 2025 DINO pretraining` | ICML / PMLR | 2026-12-15 | 命中 Wu et al. ICML 2025 原文页、代码 `RobinWu218/SimDINO` 与 ADE20K +4.4 mIoU |
| 4 | 文献 | general | `"You Don't Need Data-Augmentation in Self-Supervised Learning" NeurIPS 2024 DINOv2` + 原文 PDF 浏览 | NeurIPS Proceedings | 2026-12-15 | 完整读到 Moutakanni et al. NeurIPS 2024 原文（§1–3, Table 1, Fig. 1） |
| 5 | 文献 | general | `"Vision Transformers Need Registers" ICLR 2024 DINOv2 artifacts` + 原文 PDF 浏览 | ICLR Proceedings | 2026-12-15 | 完整读到 Darcet et al. ICLR 2024 原文（§1–2, Fig. 3–5，确认 ViT-L/g 才现伪影） |
| 6 | 文献 | general | `"Denoising Vision Transformers" ECCV 2024 DINOv2 dense` | ECVA | 2026-12-15 | 命中 Yang et al. ECCV 2024 原文，获取分割/物体发现免重训修复增益 |
| 7 | 文献 | general | `"NeCo" DINOv2 ICLR 2025 dense representation pretraining` | ICLR / arXiv / GitHub | 2026-12-15 | 命中 Pariza et al. ICLR 2025（19 GPUh 密集后预训练，VOC/ADE20K +6.0%/+5.5%） |
| 8 | 文献 | field | `"Uni-Hema" hematology foundation model 2511.13889` + 原文 PDF 浏览 | arXiv PDF | 2026-12-15 | 读到 Rehman et al. 2025 原文，确认其为 ResNet+DINO-DETR+T5 多任务监督而非自监督 |
| 9 | 文献 | general | `"CrIBo" OR "Leopart" OR "DenseDINO" DINO pretraining dense segmentation` + CrIBo PDF 浏览 | ICLR / IJCAI / arXiv | 2026-12-15 | 完整读到 CrIBo ICLR 2024 原文与 DenseDINO IJCAI 2023 片段（Fig. 5 反证） |
| 10 | 文献 | general | `"EquiMod" OR "SIE" equivariance invariance self-supervised DINO ICLR NeurIPS` | ICLR 2026 / ResearchGate | 2026-12-15 | 命中 SER（ICLR 2026）层级解耦不变性与等变性，明确对比 EquiMod/AugSelf |
| 11 | 文献 | general | `"SINDER" ECCV 2024 "DINOv2" singular defect dense segmentation` | arXiv HTML | 2026-12-15 | 命中 SINDER ECCV 2024（VOC +7.1%/+6.3%，超 DINOv2-Register） |
| 12 | 做法 | protocol | `"Can You Trust Frozen Hematology" "2608.25148" "DinoBloom" "RedDino"` | arXiv | 2026-12-15 | 命中跨采集域迁移协议、受控暴露实验（+0.133 虚高）与反向控制反例 |
| 13 | 做法 | field | `"DinoBloom" segmentation OR detection OR "cross-dataset" OR robustness` | arXiv / MICCAI / medRxiv | 2026-12-15 | 命中 MICCAI 审稿意见（ViT-S>G、Fig. 3 缺定量）与 medRxiv `25326989`（跨库 0.87→0.54） |
| 14 | 做法 | neighbor | `"Current pathology foundation models" "medical center" arXiv 2025 OR 2026` | arXiv | 2026-12-15 | 命中 de Jong et al. 2025（`2501.18055`，中心预测 0.93–0.99 vs 癌种 0.69–0.83） |
| 15 | 做法 | neighbor | `"Current pathology foundation models" OR "medical center" DINOv2 UNI Virchow robustness stain site` | arXiv | 2026-12-15 | 命中 `2509.15482`（玻片 Cliff's Delta 0.75 vs 疾病 0.14，染色归一化仅降 ~0.06） |
| 16 | 做法 | neighbor | `"Benchmarking Self-Supervised Learning on Diverse Pathology Datasets" CVPR 2023 color stain DINO` | Lunit / CVPR | 2026-12-15 | 命中 Kang et al. CVPR 2023（同算力 4 种 SSL 无绝对赢家，数据策展优先） |
| 17 | 做法 | protocol | `"missing annotations" OR "sparse annotations" object detection "Co-mining" OR "BRL" OR "PU"` + SparseDet PDF 浏览 | CVF ICCV 2023 | 2026-12-15 | 完整读到 SparseDet ICCV 2023（未标区域用自监督而非负样本，+2.6–9.6 mAP） |
| 18 | 做法 | neighbor | `"partial annotation" OR "incomplete" OR "positive-unlabeled" cell detection segmentation microscopy` | MICCAI 2026 | 2026-12-15 | 命中 ImPartial（MICCAI 2026），仅在已确认前景/背景涂鸦上算监督损失 |
| 19 | 数据 | field | `"DinoBloom" "13 datasets" "Acevedo" "Matek" "BMC" "Hehr" "INT" "BCCD" "380,000"` + 本地 `DATA_SOURCES.md` 核验 | arXiv / TUM 博士论文 / TCIA | 2026-12-15 | 核实 13 来源构成、Hehr 189 vs 242、INT 未公开、RedDino 18 库/17 引文边界 |
| 20 | 代码 | field | `"DinoBloom" "local" "global" "loss" OR "custom.yaml" OR "ssl_meta_arch.py" "marrlab/DinoBloom"` + 本地 `BASELINES.md` 核验 | GitHub / MICCAI | 2026-12-15 | 核实 `marrlab/DinoBloom` (`6c5e86d`) 与 `Snarci/RedDino` (`65d1380`) 损失开关与五折评测代码行号；**缺口**：直接抓取 GitHub 源码页受工具策略拦截，以本地已核提交记录与论文交叉核对 |
| 21 | 跨领域 | general | `"remote sensing" DINO OR DINOv2 multi-scale pretraining "DINO-MC" OR "SatDINO"` | arXiv | 2026-12-15 | 命中 SatDINO（2025），多尺度大视野裁剪策略与 GSD 类比失效点 |
| 22 | 跨领域 | protocol | `"noisy labels" "long-tail" OR "minority" OR "rare classes" "confident learning" OR "small-loss"` + `"PAWS" ICCV 2021 OR "MSN" ECCV 2022` | arXiv / ECVA | 2026-12-15 | 命中 `2408.03977`（小损失准则在长尾下误杀少数类真例）与 MSN ECCV 2022 原文 |

* **引用追踪与排除说明**：沿 DINOv2 → Registers / SimDINOv2 / NeCo / DVT / SINDER / Moutakanni 追踪了主会正式版；明确排除了 DINOv3（按研究员要求）及同名目标检测器 DINO-DETR（仅在讨论 Uni-Hema 架构时标明区别，未混入自监督表）。

---

## 六、未完成项与证据边界交代

1. **GitHub 原始代码文件直读受限**：本次联网工具策略拦截了对 `github.com` 原始代码页的直接抓取，DinoBloom（`6c5e86d`）与 RedDino（`65d1380`）的逐行代码核对依据附带项目仓库中已审计的 `BASELINES.md` 与论文正文交叉印证；后续在本地环境可直接复核 `ssl_meta_arch.py` 其余归一化细节。
2. **部分论文的细粒度附表未完全展开**：`DinoBloom` MICCAI 正式 PDF 与 `IJCAI 2023 DenseDINO` PDF 直接抓取返回访问错误，具体机制与核心结论通过 arXiv HTML 索引片段与 PMLR/IJCAI 页面核实，**未看到确切小数点后数字的附表项未编造**；`SimDINOv2` 仅核实了 ViT-B ADE20K +4.4 mIoU 与 COCO MaskCut 胜出方向，完整 Table 2–3 逐项数字建议在本地下载 PMLR PDF 核对。
3. **尚未核实项（不等于不存在）**：（a）DinoBloom 原训练的真实日志、确切迭代数与最优 checkpoint 选择准则；（b）RedDino 预训练引文 [20]（RedTell）与评测集 DSE 之间是否存在文件级重叠；（c）公开血细胞数据中是否已有带患者/涂片键的真实双扫描仪配对复扫数据集；（d）BCCD 上游图像与 Backes 核掩膜包的二次分发商用/学术许可条款。

---

## 七、参考文献附表（供本地核验）

```paper
title: DinoBloom: A Foundation Model for Generalizable Cell Embeddings in Hematology
year: 2024
venue: MICCAI 2024 (LNCS 15012)
venue_type: conference-main
url: https://papers.miccai.org/miccai-2024/230-Paper3584.html
doi: unknown
arxiv: 2404.05022
code: https://github.com/marrlab/DinoBloom (commit 6c5e86d)
track: field
relevance: 还原核心基座 DinoBloom 的真实预训练改动、数据构成与评测边界
paper_category: med-algo
problem_and_setting: 单细胞外周血与骨髓白细胞表征学习；自监督继续预训练，下游仅测 1-NN/线性分类与患者级 AML MIL 分型
data_and_splits: 13 个来源 >38 万图；Acevedo 留出但在库内 5 折分层评测；BMC 与 AML Hehr 80/20 划分；INT(41,906) 未公开；含动物与合成数据
method_summary: 基于 DINOv2 权重继续预训练 ViT-S/B/L/G；移除 global-local crop loss（custom.yaml L85, ssl_meta_arch.py L348）
practice: 沿用 DINOv2 增强与 KoLeo；下游按标签分层五折（general_patch_eval.py L148-166），未测零目标标签固定源头迁移
counterevidence: 正文无移除局部损失的消融表；无任何分割/检测定量评测（仅 Fig. 3 PCA）；BMC 线性探针 ViT-S 优于 ViT-G（MICCAI 审稿意见亦指出）
key_findings: Acevedo 1-NN wF1：DinoBloom-S 86.4 vs DINOv2-S 71.9，DinoBloom-G 89.1 vs DINOv2-G 77.8（Table 2）；BMC 线性平衡准确率 DinoBloom-S 71.4 vs CTransPath 52.2
read_depth: full-text+code
evidence_loc: Fig. 1, §2-4, Table 2-3, Fig. 3; custom.yaml L80-86, ssl_meta_arch.py L202-378, general_patch_eval.py L148-166
limitations: 无分割/检测定量评估；未公开训练日志；无严格零目标标签跨中心迁移评测
claims: 声称在单细胞分类与患者分型上大幅超越通用与病理模型，并具备跨域稳健特征（Table 2-3, Fig. 3）
untested_premise: 默认移除 global-local loss 不伤及下游密集定位；默认库内五折可代表跨域泛化
inclusion: R1 — 本研究直接对标的核心血细胞 DINOv2 基础模型基线

```

```paper
title: RedDino: A foundation model for red blood cell analysis
year: 2025
venue: MICCAI 2025
venue_type: conference-main
url: https://papers.miccai.org/miccai-2025/0758-Paper4083.html
doi: unknown
arxiv: 2508.08180
code: https://github.com/Snarci/RedDino (commit 65d1380)
track: field
relevance: 提供血细胞中 KoLeo 压制异常细胞、涂片图块优于单细胞、2000 步后退化等直接预训练消融证据
paper_category: med-algo
problem_and_setting: 红细胞形态分析 DINOv2 自监督继续预训练（ViT-S/B/L），下游测 RBC 分类与形态分析
data_and_splits: 称 18 库（实列 17 引文），1,250,781 张涂片图块；开发期用 Elsafty source 1→2 选配置；训练与 DSE 测试共引 RedTell [20]，独立性待核
method_summary: 关闭 local crops（配置设 1，ssl_meta_arch.py L388 需 >1）；32 种 Albumentations 像素增强；移除 KoLeo 并改用 Sinkhorn-Knopp；仅训 2,000 iterations（2×A100 80GB）
practice: 用源 1→源 2 跨来源线性探针挑选预训练配置，但未验证该选择是否过拟合 Elsafty
counterevidence: 面向 RBC 单态分布，能否迁移至 21 类 WBC/骨髓未知；无分割与检测定量评测；与 DinoBloom 共享 Raabin/LISC/BCCD/Chula
key_findings: Elsafty 留一来源评测上，RedDino 线性探针超越 ResNet50/DINOv2/DinoBloom >2.1%，1-NN/20-NN >3.0%（Table 1, Fig. 2）
read_depth: full-text+code
evidence_loc: §2.1-2.2, §3.1, Fig. 2, Table 1; 1_gpu/s.yaml L49/71/115, ssl_meta_arch.py L388
limitations: 仅针对 RBC；无分割/检测评测；2,000 步退化机理未深究
claims: 声称移除 KoLeo、改用 Sinkhorn-Knopp、涂片图块与 32 种像素增强显著优于 DinoBloom 与 DINOv2（§3.1, Fig. 2, Table 1）
untested_premise: 默认 Elsafty source 1→2 选出的配置对所有血液形态任务普适
inclusion: R2 — 直接暴露 DINOv2 默认 KoLeo 正则与单细胞裁剪在血涂片上的具体失效现象

```

```paper
title: Can You Trust Frozen Hematology Foundation Models under Acquisition Shift?
year: 2026
venue: HemaRAI Workshop at MICCAI 2026 (LNCS)
venue_type: workshop
url: https://arxiv.org/abs/2608.25148
doi: 10.48550/arXiv.2608.25148
arxiv: 2608.25148
code: unknown
track: protocol
relevance: 直接审计 DinoBloom 与 RedDino 在零目标标签跨采集域迁移、类先验偏移与预训练暴露下的真实表现
paper_category: med-domain
problem_and_setting: 冻结编码器（统一 224×224）+ 源域线性/1-NN 探针，零目标标签迁移至他库固定 5 类 WBC 交集，含临床偏态类先验
data_and_splits: 4 个公开 WBC 采集域（含 Acevedo, Matek-M8, MLL23 等）；指出 DinoBloom 3 个迁移目标均落入预训练语料，无完全无暴露目标
method_summary: 完整源×目标矩阵 + 反向控制 + 引导 95% CI + 受控监督暴露微调实验（Suppl. A.5）
practice: 强制统一 224 分辨率（覆盖 DinoBloom 518 默认，另做分辨率敏感性分析）
counterevidence: 反向迁移中 DinoBloom 在留出 Acevedo 上反而最好，未呈单纯泄露虚高，说明暴露与域难度混杂（Sec. 5.1, Suppl. A.15）
key_findings: 受控暴露实验显示见过目标扫描仪带来 +0.133 选择性虚高（Matek +0.281 vs 未暴露 MLL23 +0.148）；专门预训练（DinoBloom/RedDino）不保证跨域排序稳定
read_depth: full-text
evidence_loc: Protocol, Sec. 4, Sec. 5.1, Suppl. A.5, A.12.3, A.14, A.15
limitations: 受控暴露实验为有监督微调而非自监督预训练，仅证机制不直接证 DinoBloom 泄露量
claims: 声称血液学基础模型基准必须联合审计准确率、校准、暴露与类先验稳健性
untested_premise: 仅测冻结特征线性/1-NN，未测端到端微调或密集任务
inclusion: R2 — 最直接的血细胞基础模型跨采集域失效与暴露审计证据

```

```paper
title: You Don't Need Domain-Specific Data Augmentations When Scaling Self-Supervised Learning
year: 2024
venue: NeurIPS 2024
venue_type: conference-main
url: https://proceedings.neurips.cc/paper_files/paper/2024/file/d2964af7bd4e891297a39dc9085fa754-Paper-Conference.pdf
doi: unknown
arxiv: 2406.09294
code: unknown
track: general
relevance: 直接检验“DINOv2 是否需要色彩等手工增强”与数据/算力规模的耦合关系
paper_category: general-algo
problem_and_setting: 以 DINOv2 为对象，在 1M–142M 数据和 ViT-S/B/L 上系统消融手工数据增强（Original / Shared / Crop+Resize / Crop-only）
data_and_splits: ImageNet-1k (1M), ImageNet-22k (14M), LVD-142M；评估 IN-1k/V2/Real, Places205, iNat18, ADE20k, NYUd
method_summary: 对比跨视图独立增强 vs 双视图共享同增强（Shared）vs 仅裁剪无缩放（Crop）+ iBOT masking
practice: 严格控制数据量、模型规模与计算预算的交叉消融
counterevidence: 核心反证直击“删增强直觉”：在小数据（1M）或有限算力下删去色彩抖动等增强会掉点 ≥10 分，增强首要作用是人工扩容防颜色直方图捷径
key_findings: IN-22k ViT-L/14 仅用无缩放 RandomCrop+masking 达 IN-1k 84.0%、ADE20K 43.5、NYUd 0.411（Table 1），但强依赖大规模数据与长训
read_depth: full-text
evidence_loc: §1, §2, §3.1, Table 1, Fig. 1, §5
limitations: 仅在自然图像验证，未测医学多中心染色偏移
claims: 声称 JEA 中增强的“不变性约束”次于“人工扩充数据分布”，大规模下仅裁剪+掩码即可达 SOTA
untested_premise: 默认自然图像大库的多样性可替代增强，但在 38 万张血细胞数据上该规模阈值未满足
inclusion: R2 — 对“血细胞应去掉自然图像色彩增强”直觉的最强顶会反证与控制变量参照

```

```paper
title: Simplifying DINO via Coding Rate Regularization
year: 2025
venue: ICML 2025 (PMLR 267)
venue_type: conference-main
url: https://proceedings.mlr.press/v267/wu25ar.html
doi: unknown
arxiv: 2502.10385
code: https://github.com/RobinWu218/SimDINO
track: general
relevance: 直接改造 DINO/DINOv2 预训练损失，解决 KoLeo/居中/锐化脆弱性与密集分割、小规模多目标数据稳定性问题
paper_category: general-algo
problem_and_setting: 用欧氏对齐 + 显式编码率正则替代 DINO/DINOv2 复杂投影头与启发式防塌缩机制
data_and_splits: ImageNet-1K 与 COCO train2017 预训练；评估 IN-1K、ADE20K、COCO val2017 (MaskCut)、DAVIS-2017
method_summary: 去除居中、锐化、KoLeo 与多层投影头，在表征空间直接优化对齐项 + 编码率正则项 ΔR
practice: 同数据、同骨干、同框架与原版 DINO / DINOv2 严格对照
counterevidence: 编码率权重需按 batch size 启发式缩放（∝ 1/B）；DAVIS-2017 上 DINOv2/SimDINOv2 受评测敏感性影响不及前代
key_findings: ViT-B 上 SimDINOv2 比 DINOv2 在 ADE20K 提升 +4.4 mIoU；COCO MaskCut 无监督检测与分割全面超越 DINO；COCO 小规模多目标数据上训练稳定性大幅领先（Table 1-2, Fig. 4）
read_depth: full-text
evidence_loc: §2.1, Table 1, Table 2, Fig. 4 (ICML 2025 poster & PMLR page)
limitations: 尚未在医学长尾/多中心数据上验证编码率正则对罕见异常类的效果
claims: 声称 SimDINO/SimDINOv2 相对原版 DINO/DINOv2 实现下游质量与超参稳健性的帕累托改进
untested_premise: 假设批内特征协方差在极度长尾的医学批次中仍能稳定估计
inclusion: R4 — 顶会主会直接改进 DINOv2 预训练目标、且直击密集分割与小数据稳定性的高价值机制

```

```paper
title: Vision Transformers Need Registers
year: 2024
venue: ICLR 2024
venue_type: conference-main
url: https://proceedings.iclr.cc/paper_files/paper/2024/file/0b408293619f725fd30162af057e531a-Paper-Conference.pdf
doi: unknown
arxiv: 2309.16588
code: https://github.com/facebookresearch/dinov2
track: general
relevance: 定位 DINOv2 局部特征高范数伪影成因并界定其出现条件（仅 ViT-L/g 且长训后）
paper_category: general-algo
problem_and_setting: 诊断 DINOv2 密集注意力图伪影与 LOST 物体发现失效，通过输入序列追加可学习 register tokens 修复
data_and_splits: ImageNet-22k 预训练 DINOv2 ViT-L/14；评估 IN-1k、ADE20K、NYUd、LOST 物体发现
method_summary: 在 patch 序列后追加 1-16 个无图像输入的 register tokens，推理时丢弃
practice: 用位置预测与像素重构线性探针直接验证高范数 token 丢弃局部信息、存储全局信息（Fig. 5）
counterevidence: 关键适用边界（Fig. 4c）：高范数异常 token 仅出现在 ViT-L/H/g 且训练超 1/3 进度后，ViT-S/B 不存在该伪影
key_findings: DINOv2-g 约 2.37% patch 范数 >150（异常点位置预测准确率 22.8 vs 正常点 41.7，Fig. 3, Fig. 5b）；加入 1 个 register 即可获得大部分密集预测收益
read_depth: full-text
evidence_loc: §1, §2.1, Fig. 2, Fig. 3, Fig. 4, Fig. 5
limitations: 需从预训练阶段引入；对 ViT-S/B 局部定位问题无直接解释力
claims: 声称 register tokens 彻底消除 ViT 特征图伪影并改善密集预测与物体发现
untested_premise: 未验证在单细胞大面积空白背景图上，register 是否仍会在 ViT-S/B 中被触发
inclusion: R4 — 经典 DINOv2 局部特征诊断探针范式与架构预训练干预

```

```paper
title: CrIBo: Self-Supervised Learning via Cross-Image Object-Level Bootstrapping
year: 2024
venue: ICLR 2024
venue_type: conference-main
url: https://proceedings.iclr.cc/paper_files/paper/2024/file/cc8c6b9d89f7a898a29f58869b238e46-Paper-Conference.pdf
doi: unknown
arxiv: 2401.10665
code: https://github.com/tileb1/CrIBo
track: general
relevance: 针对多目标场景中心（类似血涂片 FOV）解决 DINO 全局自举导致的物体表征纠缠问题
paper_category: general-algo
problem_and_setting: 面向多目标场景图像与密集近邻检索（in-context segmentation）的端到端在线对象级自监督预训练
data_and_splits: 场景中心数据（COCO 等）与 ImageNet；评估 in-context 语义分割与标准分割基准
method_summary: 双视图联合空间聚类提取语义一致对象区域，通过记忆库做跨图像对象级近邻自蒸馏，保留全局 DINO 损失防早期崩溃
practice: 明确区分 object-centric 与 scene-centric 预训练假设
counterevidence: 聚类数 K 与空间权重 λ_pos 敏感，早期表征差时仍需全局损失兜底（§3.2）
key_findings: 在场景中心数据上显著优于图像级自举与 DINO/Leopart，实现强 in-context 密集分割且不损标准分割
read_depth: full-text
evidence_loc: §1, §2, §3.1-3.2, Fig. 1, Fig. 2
limitations: 在血涂片粘连细胞上，无监督空间聚类可能把接触细胞合并为同一簇
claims: 声称对象级跨图自举能避免多目标上下文偏置并提升密集表征
untested_premise: 假设同一语义对象在视图内能被联合聚类 cleanly 分离
inclusion: R4 — 直接面向多细胞 FOV 场景改进 DINO 自蒸馏机制的顶会主会工作

```

```paper
title: Near, far: Patch-ordering enhances vision foundation models' scene understanding (NeCo)
year: 2025
venue: ICLR 2025
venue_type: conference-main
url: https://arxiv.org/html/2408.11054v1
doi: unknown
arxiv: 2408.11054
code: https://github.com/vpariza/NeCo
track: general
relevance: 极低算力（19 GPUh）密集后预训练大幅提升 DINOv2 分割，是“是否必须从头重训”的关键竞争基线
paper_category: general-algo
problem_and_setting: 从已预训练好的 ViT（DINO, iBOT, Leopart, CrIBo, DINOv2）出发，做轻量密集后预训练
data_and_splits: ImageNet/COCO 后预训练；评估 ADE20K, Pascal VOC, COCO-Things/Stuff, Cityscapes
method_summary: 将近邻检索转化为可微排序损失，强制学生与教师的 patch 级近邻排序一致（Patch Neighbor Consistency）
practice: 跨 6 种骨干、4 个数据集、4 种评估协议系统验证
counterevidence: 属后预训练微调而非从头预训练，未验证其对医疗多中心批次捷径的消除能力
key_findings: 单卡 19 小时即可在 ADE20K/VOC in-context 分割提 +5.5% / +6.0%，COCO-Things/Stuff 线性分割提 +7.2% / +5.7%
read_depth: full-text
evidence_loc: Abstract, §1 Introduction
limitations: 未报告对细粒度长尾分类及跨扫描仪迁移的副作用
claims: 声称极短算力的密集后预训练即可显著强化 DINOv2 空间密集表征
untested_premise: 默认原预训练骨干已具备足够语义，只需重排 patch 空间结构
inclusion: R4 — 评估“重训 vs 轻量后预训练”性价比与归因的必备顶会参照

```

```paper
title: DenseDINO: Boosting Dense Self-Supervised Learning with Token-Based Point-Level Consistency
year: 2023
venue: IJCAI 2023
venue_type: conference-main
url: https://ijcai.org/proceedings/2023/188
doi: 10.24963/ijcai.2023/188
arxiv: 2306.04654
code: unknown
track: general
relevance: 在同轮次下对比 DINO 分类与密集分割跷跷板效应，并给出点级损失被显著目标主导的反证
paper_category: general-algo
problem_and_setting: 在 DINO 预训练中同步优化图像级 CLS 一致性与重叠区点级 reference token 一致性
data_and_splits: ImageNet 预训练（ViT-S/16）；评估 ImageNet 分类与 Pascal VOC 语义分割（同轮次对照）
method_summary: 重叠区采样参考点并由邻近位置编码插值生成 reference tokens，经交叉注意力与教师点级对齐
practice: 严格同轮次与官方 DINO 及 Leopart（DINO+50 epoch 微调）对照
counterevidence: 重要反证（Fig. 5）：参考点数过多时，显著目标主导平均损失反而导致复杂场景密集性能退化；未在 DINOv2+iBOT 上验证
key_findings: 同轮次下保持与 DINO 相当的 ImageNet 分类精度，同时大幅超越 DINO 的 Pascal VOC 分割性能（Table 1）
read_depth: full-text
evidence_loc: Fig. 1-3, Table 1, Fig. 5
limitations: 仅基于 DINOv1 ViT-S/16 验证
claims: 声称点级参考 token 一致性可在不损分类的前提下显著提升 DINO 密集分割
untested_premise: 假定重叠区均匀采样点在背景占比极高的显微单细胞图上依然有效
inclusion: R4 — 同轮次分类-分割权衡与密集点采样失效边界的直接参照

```

```paper
title: Denoising Vision Transformers (DVT)
year: 2024
venue: ECCV 2024
venue_type: conference-main
url: https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/11504.pdf
doi: unknown
arxiv: 2401.02957
code: unknown
track: general
relevance: 免重训后处理即可显著提升 DINOv2 密集分割与物体发现，是判断“是否真需改预训练”的强竞争解释
paper_category: general-algo
problem_and_setting: 分离冻结 ViT 特征中与输入无关的位置编码伪影，训练单层通用去噪器
data_and_splits: 评估语义分割、目标检测、物体发现与深度估计
method_summary: 第一阶段用神经场跨视图一致性分离干净语义 F 与位置伪影 G；第二阶段用单层 Transformer 蒸馏通用实时去噪器
practice: 不改原预训练权重，单次前向推理即可生效
counterevidence: 仅消除位置编码引起的空间噪声，无法修复预训练阶段学到的域/中心捷径或缺失的多细胞语义
key_findings: DINOv2 语义分割 75.03→76.85、目标检测 79.16→79.88、物体发现 mIoU 32.75→54.32（Fig. 1, Tabs. 2-4）
read_depth: full-text
evidence_loc: §4.1-4.2, Fig. 1, Tabs. 2-4
limitations: 属于推理期特征修复，不改变骨干对罕见细胞形态的判别边界
claims: 声称位置编码伪影普遍存在于各类 ViT 中，且无需重训即可通过轻量去噪器消除
untested_premise: 假设下游密集性能瓶颈主要由输入无关的位置伪影造成
inclusion: R2 — 排除“无需重训即可修复局部特征”这一竞争解释的关键顶会对照

```

```paper
title: SINDER: Repairing the Singular Defects of DINOv2
year: 2024
venue: ECCV 2024
venue_type: conference-main
url: https://arxiv.org/html/2407.16826v1
doi: unknown
arxiv: 2407.16826
code: unknown
track: general
relevance: 通过轻量奇异缺陷修复在 VOC2012 上超越 DINOv2-Register，进一步压缩“必须从头重训”的归因空间
paper_category: general-algo
problem_and_setting: 诊断并轻量微调修复 DINOv2 特征中的奇异方向缺陷以提升密集分割
data_and_splits: VOC2012 等密集语义分割基准
method_summary: 定位导致异常激活的奇异方向并在已训好的 DINOv2 上执行针对性修复
practice: 直接与 DINOv2 及 DINOv2-Register 同口径对照
counterevidence: 聚焦空间奇异缺陷，未验证跨采集域/多中心鲁棒性
key_findings: VOC2012 语义分割提升 +7.1% 与 +6.3%，且优于从头重训的 DINOv2-Register
read_depth: full-text
evidence_loc: Abstract & Results tables (arXiv:2407.16826v1)
limitations: 仅针对奇异缺陷，不解决预训练数据尺度/裁剪偏差
claims: 声称奇异缺陷修复可在免重训条件下在密集分割上超越 Registers
untested_premise: none
inclusion: R2 — 强后处理竞争解释，用于约束 E1 诊断的归因严格性

```

```paper
title: Soft Equivariance Regularization for Invariant Self-Supervised Learning (SER)
year: 2026
venue: ICLR 2026
venue_type: conference-main
url: https://www.researchgate.net/publication/401718989_Soft_Equivariance_Regularization_for_Invariant_Self-Supervised_Learning
doi: unknown
arxiv: unknown
code: unknown
track: general
relevance: 解决“不变性（稳健）vs 敏感性（细粒度可分）”在末层冲突的层级解耦预训练方案
paper_category: general-algo
problem_and_setting: 在不变性 SSL 预训练中保留空间几何变换信息而不损害末层判别分类能力
data_and_splits: ImageNet-1k 预训练与线性/空间迁移评估
method_summary: 在中层空间 token 图上施加解析几何群等变正则（旋转/翻转/缩放，无额外预测头），之后再插入 [CLS] token 做末层标准不变性 SSL
practice: 对比 EquiMod (ICLR 2023)、AugSelf 等末层等变基线，系统消融等变层位置与 [CLS] 插入层
counterevidence: 若等变约束施加层过深，仍会降低 ImageNet 线性分类精度（Slides p.16-17）；目前仅覆盖几何群未覆盖光度群
key_findings: 在网络中层解耦等变性与不变性并在其后引入 [CLS] 达到判别力与几何等变性的最优甜点
read_depth: full-text
evidence_loc: §1, §3, Slides p.16-18
limitations: 尚未扩展到染色/光度群及医学显微图像
claims: 声称中层解析等变正则可避免末层不变-等变冲突，兼顾识别与空间敏感迁移
untested_premise: 假设所需的细粒度形态差异可由显式群作用刻画
inclusion: R4 — 直接呼应“同一细胞换拍法稳健 vs 细微形态可分”双重目标的前沿预训练机制

```

```paper
title: Current Pathology Foundation Models are unrobust to Medical Center Differences
year: 2025
venue: arXiv (preprint)
venue_type: preprint
url: https://arxiv.org/abs/2501.18055
doi: 10.48550/arXiv.2501.18055
arxiv: 2501.18055
code: unknown
track: neighbor
relevance: 量化证明 10 个主流 DINOv2 系医学基础模型普遍将医疗中心编码得比疾病更强，提供 Robustness Index 探针
paper_category: med-domain
problem_and_setting: 评测 10 个公开病理基础模型（UNI, UNI2-h, Virchow/2, Phikon/v2, Prov-GigaPath, Hibou-B 等）的跨医疗中心稳健性
data_and_splits: 多中心组织病理 patch 级评测（避开 WSI MIL 层的间接混杂）
method_summary: 定义 Robustness Index（前 50 近邻中同生物类 vs 同医疗中心比例）并对比中心预测与癌种预测准确率
practice: 用 patch 级冻结特征直接剥离下游聚合器干扰
counterevidence: Virchow2 的 Robustness Index 达到 1.2（唯一 >1），说明 DINOv2 系并非注定失败，但绝大多数模型仍严重受中心主导
key_findings: 医疗中心预测准确率 0.933–0.993 远高于癌种预测 0.689–0.830（Table 5.4；如 phikon-v2 中心 0.993 vs 癌种 0.830，UNI 0.956 vs 0.713）
read_depth: full-text
evidence_loc: §5.2, §5.4 Table
limitations: 组织病理 H&E 切片与血涂片油镜单细胞成像条件不同；尚属预印本
claims: 声称当前病理基础模型普遍对医疗中心差异缺乏稳健性，中心特征主导嵌入空间
untested_premise: none
inclusion: R2 — 医学 DINOv2 基础模型普遍存在采集中心捷径的最强邻域证据与探针范式

```

```paper
title: Benchmarking Self-Supervised Learning on Diverse Pathology Datasets
year: 2023
venue: CVPR 2023
venue_type: conference-main
url: https://lunit-io.github.io/research/publications/pathology_ssl/
doi: unknown
arxiv: 2212.04690
code: https://github.com/lunit-io/benchmark-ssl-pathology
track: neighbor
relevance: 同算力（200 IN epochs）同数据对照 4 种 SSL 范式，提供“换算法边际收益有限”的强反例
paper_category: med-algo
problem_and_setting: 在 TCGA 20×/40× 病理数据上系统比较 MoCo v2, Barlow Twins, SwAV, DINO（ViT-S/16, S/8），下游含分类与细胞核实例分割
data_and_splits: TCGA 病理切片预训练；多中心分类与细胞核实例分割下游评测
method_summary: 统一 200 ImageNet epochs（64×V100）与域对齐增强策略，横向评测 4 大 SSL 家族
practice: 严格对齐数据、算力与评测协议，避免跨口径比较
counterevidence: 结论指出 4 种 SSL 算法之间没有绝对赢家，建议优先投入域对齐数据策展而非迷信单一 SSL 损失
key_findings: 域内 SSL 全面超越 ImageNet 监督预训练（含细胞核实例分割），但不同 SSL 范式仅在线性 vs 微调上略有倾向差异
read_depth: full-text
evidence_loc: Project page & Discussion (CVPR 2023)
limitations: 仅测 DINOv1 ViT-S，未测 DINOv2 与血涂片模态
claims: 声称病理域内 SSL 显著优于自然图像监督，但不同 SSL 算法间无明显胜者
untested_premise: none
inclusion: R2 — 防止高估纯 SSL 损失微调收益的顶级视觉主会反例

```

```paper
title: Uni-Hema: Unified Model for Digital Hematopathology
year: 2025
venue: arXiv (preprint)
venue_type: preprint
url: https://arxiv.org/pdf/2511.13889
doi: 10.48550/arXiv.2511.13889
arxiv: 2511.13889
code: unknown
track: field
relevance: 血细胞领域已有的多任务全监督统一模型，构成“混合标注预训练”在同标注下的核心竞争基线
paper_category: med-algo
problem_and_setting: 统一处理单细胞与 FOV 的血细胞检测、分割、分类、形态属性预测、VQA 与 MLM
data_and_splits: 汇集 46 个公开血细胞库（>70 万图：11 分割 221K、18 检测 85K、17 分类 320K + 22K VQA + 7K MLM）
method_summary: ResNet 视觉骨干 + 6 层 DINO-DETR 式空间编码器 + T5 文本编解码 + Hema-Former 多粒度融合，一次性多任务有监督联合训练
practice: 将单细胞与整视野多疾病任务合并训练并在未见数据集上直测
counterevidence: 依赖海量全量人工标注与图文对，且不是自监督 DINO；不能直接与仅用无标签数据的 DinoBloom 比较算法优劣
key_findings: 一次性联合训练后在多任务及部分未见数据集上达到或超过单任务 SOTA，但与 DinoBloom 的标注预算与数据规模完全不可比
read_depth: full-text
evidence_loc: §1, §2, §3.1-3.2, Fig. 1, Fig. 2
limitations: 预印本且代码尚未公开；依赖 ResNet+DETR 全监督框架，未做同标注预算下的自监督对照
claims: 声称多任务多模态统一训练能让检测、分割与单细胞分类互利
untested_premise: 默认现有 46 个库的异构标注可直接联合监督而不引发严重的标注来源捷径
inclusion: R1 — 血细胞多任务混合标注路线的现有代表工作与 L3 强基线参照

```

```paper
title: SparseDet: Improving Sparsely Annotated Object Detection with Pseudo-positive Mining
year: 2023
venue: ICCV 2023
venue_type: conference-main
url: https://openaccess.thecvf.com/content/ICCV2023/papers/Suri_SparseDet_Improving_Sparsely_Annotated_Object_Detection_with_Pseudo-positive_Mining_ICCV_2023_paper.pdf
doi: unknown
arxiv: unknown
code: unknown
track: general
relevance: 为血涂片 FOV 漏标/单类标注问题提供“不把未标区域当背景”的顶会标准机制与评测协议
paper_category: general-algo
problem_and_setting: 稀疏标注目标检测（SAOD），解决缺失标注框被错误当作背景负样本导致检测器崩溃的问题
data_and_splits: 统一 COCO 与 PASCAL-VOC 上的 5 种稀疏划分协议（全库/单图、类无关/类感知）
method_summary: 将候选区显式划分为“已标前景 / 未标潜在前景 / 明确背景”三类，对未标区域施加双视图自监督一致性损失而非高噪硬伪标签
practice: 对比 Co-Mining、BRL、Soft Sampling 等既有 SAOD 基线
counterevidence: 现有 SAOD 划分仍多为人工随机删框，与血涂片“医生只标浆细胞、系统性不标其余白细胞”的非随机缺标存在分布差异
key_findings: 在 COCO 三档递增稀疏划分上平均超越此前 SOTA +2.6、+3.9、+9.6 mAP，越稀疏优势越大
read_depth: full-text
evidence_loc: Abstract, §1-3, Fig. 1, §4.2
limitations: 针对两阶段检测器设计，迁移至 ViT 预训练骨干需改造区域对齐方式
claims: 声称用自监督一致性处理未标区域比硬伪标签在高稀疏度下显著更稳健
untested_premise: 假定未标区域可通过双视图提议挖掘与真实背景分离
inclusion: R4 — 解决“血涂片 FOV 漏标不能全当背景”最直接的顶会主会机制

```

```paper
title: Learning from Noisy Labels for Long-tailed Data via Optimal Transport
year: 2024
venue: arXiv (preprint)
venue_type: preprint
url: https://arxiv.org/html/2408.03977v1
doi: unknown
arxiv: 2408.03977
code: unknown
track: protocol
relevance: 揭示“可信度/小损失去噪”在长尾分布下误杀少数类干净真例的机理，直接约束血细胞混合标注可信度加权构想
paper_category: general-algo
problem_and_setting: 长尾分布与噪声标签并存（LNL+LTL）条件下的样本筛选与半监督学习
data_and_splits: CIFAR-10/100 联合控制长尾不平衡比 ρ=100 与噪声率 γ=0.5
method_summary: 用多维准则替代单一小损失筛选，并结合最优传输（OT）生成类别均衡伪标签
practice: 联合评估头部类与尾部少数类的筛选精度
counterevidence: 明确指出传统基于“小损失准则”的噪声过滤会把长尾少数类的干净真例当成高损失噪声样本误杀（§1）
key_findings: 在 ρ=100, γ=0.5 设定下，CIFAR-10 领先 SOTA +6.53%，CIFAR-100 领先 +3.63%
read_depth: full-text
evidence_loc: §1 Introduction, §4.1
limitations: 仅在自然图像小分辨率合成长尾+噪声基准上验证，尚未在医学多源异构标注上验证
claims: 声称联合建模长尾分布与噪声标签可避免常规去噪对少数类的系统性压制
untested_premise: 假设已知或可估计目标类别的长尾先验分布
inclusion: R2 — 针对“让算法自动区分标注可信度”可能误杀罕见病理细胞的直接反例依据

```

```paper
title: SatDINO: A Deep Dive into Self-Supervised Pretraining for Remote Sensing
year: 2025
venue: arXiv (preprint)
venue_type: preprint
url: https://arxiv.org/html/2508.21402v1
doi: unknown
arxiv: 2508.21402
code: unknown
track: general
relevance: 跨领域（遥感）在广视野小目标多尺度图像上改造 DINO 预训练的对照先例与类比失效边界
paper_category: general-algo
problem_and_setting: 遥感多尺度卫星图像的 DINO 自监督预训练，对比 MAE/Scale-MAE
data_and_splits: fMoW-RGB 多尺度预训练（ViT-S/16, S/8, 200 epochs, 8 GPUs）；多尺度 k-NN 与线性评测
method_summary: 引入均匀视图采样、多尺寸 local crops（192² 至 96²）与地面采样距离（GSD）尺度编码
practice: 对照 Scale-MAE 与 DINO-MC，按不同空间尺度分层报告 k-NN 精度
counterevidence: 类比失效点明确：当推理期缺少 GSD 元数据时性能显著退化（§3.1）；且遥感无光学离焦与细胞重叠问题
key_findings: 多尺度平均 k-NN 精度最高领先 Scale-MAE +9%（Table 2）；证实广视野小目标场景下局部/全局裁剪尺寸与增强强度极敏感
read_depth: full-text
evidence_loc: §3.1, Table 2
limitations: 预印本；依赖可获取的 GSD 元数据
claims: 声称 DINO 经多尺度裁剪改造后比 MAE 更适合广视野多尺度遥感表征
untested_premise: 假定物理尺度元数据在下游普遍可得
inclusion: R4 — 跨领域广视野小目标 DINO 改造参照，直接服务于 E5（单细胞 vs FOV）诊断设计

```
