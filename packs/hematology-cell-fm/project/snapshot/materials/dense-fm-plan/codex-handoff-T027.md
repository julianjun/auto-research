# Codex 交接文档：T026 主线 & T027 首轮（血细胞分割 Dense Linear Probing）

- **主线任务**：`T026`（已建单并完成 `rh task frame`，关联笔记 `N0029`）
- **首轮任务**：`T027`（`owner=codex_coder`，关联笔记 `N0030`；取证 JSON 已备妥于 `scratch/dense-fm-plan/plan.json`，尚未执行 `rh task plan` 送审与人类批准）
- **核心研究问题**：在血细胞分割与检测的密集空间下游任务上，血液领域续训基础模型（**DinoBloom**、**RedDino**）相比通用视觉基础模型（**DINOv2**、**DINOv3**）是否反而落后？若落后，是预训练阶段破坏了局部空间表征（如移除 local-crop / KoLeo 损失、单细胞中心先验），还是读出头（BatchNorm 统计漂移）或末层过拟合所致？
- **参考原文与官方代码已落盘（本地只读核对）**：
  - `scratch/dense-fm-plan/refs/dinov3_lin_cfg.txt`（`facebookresearch/dinov3` `config-ade20k-linear-training.yaml`）
  - `scratch/dense-fm-plan/refs/dinov3_lin_head.txt`（`facebookresearch/dinov3` `LinearHead`）
  - `scratch/dense-fm-plan/refs/dinov3_seg_train.txt` & `dinov3_seg_eval.txt` & `dinov3_seg_models.txt`
  - `scratch/dense-fm-plan/refs/dinov3_paper_excerpt.txt`（DINOv3 arXiv:2508.10104 §4.2 Gram Anchoring & §6.1 Dense Linear Probing）
  - `scratch/dense-fm-plan/refs/reddino_ssl.txt`（`Snarci/RedDino` `ssl_meta_arch.py`）
  - `scratch/wr-001/01-published.txt`（DinoBloom MICCAI 2024 全文）

---

## 1. 重要前置说明：模型权重清单与 DINOv3 状态

### 1.1 本地已核验权重（6 个，同架构 ViT-S/14 与 ViT-B/14，可直接开跑）
校验基线见 `scratch/transfer-plan/prep/vit-sha256.txt` 与 `~/home/hema-foundation/models/manifest.json`：

| 模型 | 架构 / Patch | 领域属性 | 本地权重路径 | SHA-256 前 12 位 |
|---|---|---|---|---|
| `DinoBloom-S` | ViT-S/14 (384d) | 血液 WBC/BM 续训 | `~/models/dinobloom/e025b6824330fc57b3b9dfe1f66ec5141c1bc4ff/pytorch_model_s.bin` | `76d40c40ef74` |
| `DinoBloom-B` | ViT-B/14 (768d) | 血液 WBC/BM 续训 | `~/models/dinobloom/e025b6824330fc57b3b9dfe1f66ec5141c1bc4ff/pytorch_model_b.bin` | `fdd8e51fd983` |
| `RedDino-S` | ViT-S/14 (384d) | 血液 RBC 续训 | `~/home/hema-foundation/models/reddino/small/model.safetensors` | `848aa4aa1012` |
| `RedDino-B` | ViT-B/14 (768d) | 血液 RBC 续训 | `~/home/hema-foundation/models/reddino/base/model.safetensors` | `e7f8a3ab9306` |
| `DINOv2-S` | ViT-S/14 (384d) | 通用 LVD-142M（上游基座） | `~/home/hema-foundation/models/dinov2/small/model.safetensors` | `ae1e99fcefd5` |
| `DINOv2-B` | ViT-B/14 (768d) | 通用 LVD-142M（上游基座） | `~/home/hema-foundation/models/dinov2/base/model.safetensors` | `d73036b56966` |

> 可复用 `src/dense_transfer/features.py` 的权重加载与数值一致性自检逻辑（注意扩展支持 `ViT-B/14` 768 维，以及 `DINOv3` 接口）。

### 1.2 DINOv3 状态（需研究员确认）
- 本机 `~/home/hema-foundation/models/` **目前无 DINOv3 权重**（`dinov3_2026-11-07.manifest.json` 显示此前已取消下载）。
- 实测本机 HuggingFace token 访问 `facebook/dinov3-vits16-pretrain-lvd1689m` 与 `facebook/dinov3-vitb16-pretrain-lvd1689m` 返回 **`403 Forbidden`**（Meta gated repo 权限未开通）。
- **工程约定**：代码架构须原生预留 `DINOv3-S/16` 与 `DINOv3-B/16` 适配器（读取 `~/home/hema-foundation/models/dinov3/{small,base}`）。
  - 若研究员在开跑前已获权并落盘 DINOv3，则 8 模型同批跑完；
  - 若暂不等待，则先跑完上述 6 个同架构 ViT-S/14 & ViT-B/14 模型，后续 DINOv3 落盘后零改动补跑并表。
- **Patch-14 vs Patch-16 公平对齐规则**：
  - 按**相同 token 网格分辨率**对齐主表：裁图用 `32×32` tokens（p14 输入 `448×448`，p16 输入 `512×512`）或 `16×16` tokens（`224×224` vs `256×256`）；全视野用 `36×36` tokens（p14 输入 `504×504`，p16 输入 `576×576`，保持长宽比补边或按 DINOv3 `eval.py` 滑窗推理）。

---

## 2. 数据集分层选择（覆盖 10 个候选库中的核心 7 个，避免冗余与陷阱）

全部数据从 `$HEMA_DATA_ROOT` 只读读取（严格复用 `research/data-checks.json` 的图鉴 v2 事实）：

### 2.1 分支 A（单细胞 / 目标框裁图 · 核质三类 `0=BG, 1=Cytoplasm, 2=Nucleus`）
1. **`wbcatt_plus`（WBCAtt+）**：10,298 张 `360×360` 单细胞裁图（Acevedo/PBC 底图，**DinoBloom 预训练明确留出**）。
   - 三类映射：`{0, 3, 4} -> 0 (BG)`，`{1, 5} -> 1 (Cytoplasm)`，`{2} -> 2 (Nucleus)`。
   - 严格沿用官方 train/val/test 划分（6,169 / 1,030 / 3,099）；另可加报域内原生 6 类（BG/胞质/核/血小板/红细胞/空泡）作为附表参考。
2. **`raabin-wbc`（Raabin-WBC）**：使用 `GroundTruths_bmpformat` 中 **927 张可分核质**的裁图（`0=BG, 100=Nucleus->2, 255=Cytoplasm->1`；218 张仅整细胞标注的嗜碱粒排除出三类、可用于二类整细胞评测）。**注意**：DinoBloom 与 RedDino 原文均将其列入预训练来源，是极佳的“预训练已见对照”。
   - 域内划分：按 80/20（内部划出 train/val/test，留意同涂片/前缀不跨区，若无可靠涂片键则明确记录为图像级划分并写明局限）。
3. **`sslseg`（SSL Seg · WBC）**：400 对裁图，天然含两个采集域（Dataset 1: 300 张 `120×120`；Dataset 2: 100 张 `300×300`；`0=BG, 128=Cyto->1, 255=Nuc->2`）。**务必分别报告 Dom1 与 Dom2**。DinoBloom 曾见，RedDino 未列。
4. **`segpc_2021`（SegPC 2021 · 框裁 ROI）**：骨髓浆细胞，train 298 视野（1,643 实例）、val 199 视野（990 实例）；test 无真值不用。
   - **硬规则**：整视野存在大量未标注细胞，**禁止直接整视野评测**；必须从每个 `y` 实例掩膜外接框向外扩 `1.5×` 取方形裁图（保留该实例对应核/质标签，实测 BMP 灰度 20=胞质->1、40=核->2，运行前脚本校验唯一值），且**严格按母视野 ID 分组隔离**，同一母图的多颗细胞不跨集。
5. **`krd-wbc`（KRD-WBC · 附加二类未见外测）**：600 张 `512×512` 单细胞二值掩膜（阈值 128 二值化；核对 `Imaeg`/`Categoriy` 拼写）。用于三类模型预测合并 `{Cyto ∪ Nuc} -> Whole-WBC` 的跨域 0/1/5-shot 外测。

> **暂不纳入首轮源域的裁图库**：`pcmmd`（3,546 浆细胞二值裁图）已在全景留位，若时间充裕可顺手作为 `SegPC(合并整细胞) -> PCMMD` 跨域二类外测（<2 分钟），否则留作后续扩展。

### 2.2 分支 B（全视野多细胞密集分割 · 重点打击单细胞续训先验）
1. **`bm_cells49`（BM-Cells49，2026-08 完全未见）**：2,466 张骨髓全视野，官方 `five_fold_split.xlsx` 已核验**患者 ID 严格零交集**。
   - 固定划分：Fold 1 为测试集（98 人，510 视野），Fold 2 为验证集，Fold 3–5 为训练集（剔除 5 张无标注图，说明分母）。
   - 两个全视野任务：
     - **B1 二类全视野**：All annotated BM cells vs BG；
     - **B2 骨髓大系语义分割**：将 49 类映射为标准血液学大系（如 `0=BG, 1=红系, 2=粒系, 3=淋系, 4=单核系, 5=浆细胞与巨核/其他有核`），具体映射表写入配置 JSON 并随结果归档。
2. **`bbbc041seg`（BBBC041Seg，未见，RedDino 主场对照）**：1,328 张外周血全视野，二值前景（密集红细胞+白细胞+感染细胞 vs BG）。按原图 70/15/15 固定种子划分。**核心科学意义**：检验以红细胞为主场的 RedDino 在密集红细胞全视野分割上是否能战胜 DINOv2/DINOv3。
3. **`univali_2026`（UNIVALI Leukocyte，2026 未见）**：原发布做过增强再划分，**不做域内主结论**；仅做去重（排除非白细胞 `Restos celulares`/`Artefato`/`Eritroblasto` 后按感知哈希去近重复，抽 500 张干净全视野）作为 `BM-Cells49(全视野有核) -> UNIVALI` 跨域 0/1/5-shot 外测目标。
4. **`wbc-segmentation`（WBC Nuclei · Backes）**：367 张 `640×480` 外周血全视野白细胞核二值掩膜（**注明与 BCCD 364 张完全重合，DinoBloom 预训练曾接触**）。测 (1) 5 折原图隔离域内全视野核分割；(2) `WBCAtt+ 核通道 -> Backes 全视野` 跨尺度（单细胞训→全视野测）压力测试。

---

## 3. 锁定评测协议（严格对齐 DINOv3 官方 Dense Linear Probing）

### 3.1 模型与线性头（按 `dinov3_lin_head.txt` & `dinov3_lin_cfg.txt`）
- **骨干**：全程 `eval()` + `requires_grad_(False)`（严禁更新任何骨干参数或解冻 LayerNorm）。
- **特征提取**：取 `LAST` 层 patch tokens，经骨干自带末层 `norm`（`use_backbone_norm=True`），不使用 `[CLS]` token（`use_cls_token=False`），reshape 为 `[B, C, H_p, W_p]`。
- **主线性头（DINOv3 官方 `LinearHead`）**：
  - `Dropout2d(0.1)` → `BatchNorm2d(C)`（多卡可用 SyncBN 或单卡 BN，所有模型完全一致）→ `Conv2d(C, num_classes, kernel_size=1)`（weight `N(0, 0.01)`，bias `0`）→ `F.interpolate(..., size=gt_hw, mode="bilinear", align_corners=False)`。
  - **损失**：纯像素级 Cross-Entropy Loss（`celoss_weight=1.0`, `diceloss_weight=0.0`，与官方 yaml 一致；多类不均衡时仅在附表做类别加权敏感性检查，不篡改主协议）。
  - **优化**：FP32 线性头训练，AdamW（`weight_decay=1e-3`, `betas=(0.9, 0.999)`），Warmup + Cosine/OneCycle，学习率网格仅在**源域验证集**上统一选定（如 `{1e-4, 5e-4, 1e-3, 5e-3}`），锁定后用于全部种子与跨域测试。
  - **加速技巧**：因为骨干完全冻结，**域内与跨域可先缓存各图像冻结 patch 特征（或单卡/双卡低开销前向）**，大幅压缩训练与 1/5-shot 多支持集种子耗时！但注意：若做数据增强（随机翻转/缩放），需确保所有骨干享受完全一致的预处理与增强（首轮优先“无随机增强固定特征缓存”或“仅固定水平翻转”以保证 100% 公平可复现且在 1.5h 内跑完，配置里明写）。

### 3.2 三项彼此独立的可执行实验（对应 `T027` 三个 `now` runs）

#### Run 1：单细胞与框裁图核质三类 Dense Linear Probing（域内 + 跨域 0/1/5-shot）
- **域内（4 库各自独立）**：WBCAtt+、Raabin-WBC（927 核质完整）、SSLSeg（Dom1/Dom2）、SegPC-2021（1.5× 框裁，按母图划分）。每项 3 训练种子 `[17, 29, 43]`。
- **跨域（0-shot / 1-shot / 5-shot）**：
  - 正向（主）：源 `WBCAtt+`（DinoBloom 留出）→ 目标 `Raabin-WBC`、`SSLSeg-Dom1`、`SSLSeg-Dom2`、`SegPC-2021(crop)`（三类），以及 `KRD-WBC`（预测合并核+质二类）。
  - 反向（对照）：源 `Raabin-WBC` → 目标 `WBCAtt+`、`SSLSeg-Dom1/2`、`SegPC-2021(crop)`。
  - **1-shot / 5-shot 规则**：从目标域训练集（严格与目标测试集隔离！）随机抽取 `K ∈ {1, 5}` 张标注图像（确保覆盖所有前景类别）× **5 组固定支持集种子** `[11, 23, 37, 53, 71]`；在**源域预训练好的线性头初始化上**仅微调线性头（冻结骨干，固定少量步数/早停依据仅看支持集损失或源域锁定步数，**绝不碰目标测试集调参**！同时可顺带报“从零初始化 1/5-shot 线性头”对比，看源头迁移是帮还是害）。

#### Run 2：全视野多细胞 Dense Linear Probing（骨髓 + 外周血白细胞 + 密集红细胞）
- **域内**：
  - `BM-Cells49`（Fold 1 患者隔离测试）：B1 全视野有核二类 + B2 六大血液谱系语义分割。
  - `BBBC041Seg`（80/20 或 70/15/15）：全视野密集红细胞+白细胞二类（RedDino 主场检验）。
  - `WBC Nuclei · Backes`（5 折原图隔离）：全视野白细胞核二类。
- **跨域（0/1/5-shot）**：
  - `BM-Cells49 (B1 有核) → UNIVALI (去重干净子集)`（全视野→全视野跨域）。
  - `WBCAtt+ (核通道) → WBC Nuclei · Backes`（单细胞裁图→全视野跨尺度压力测试）。

#### Run 3：线性头 BN 统计漂移与中间层深度对照探针（排除非表征混杂）
- 在 1 组裁图迁移（`WBCAtt+ ↔ Raabin-WBC` + `SegPC-2021 crop`）与 2 个全视野库（`BM-Cells49 B1`、`BBBC041Seg`）上，复用冻结特征对比：
  1. `LAST + BN + 1×1 Conv`（DINOv3 官方默认）
  2. `LAST + No-BN + 1×1 Conv`（纯骨干 LayerNorm 后接线性层，排除跨域 0-shot 源域 BN running mean/var 漂移）
  3. `FOUR_LAST (blocks 9–12 concat) + BN + 1×1 Conv`（DINOv3 原生 `BackboneLayersSet.FOUR_LAST`）
  4. 单层探针 `block 6 / block 9 / block 12`（定位空间特征是在末层才丢失，还是贯穿全网）。
- 附加轻量表征诊断：计算各模型在裁图与全视野上的 **patch 空间余弦相似度矩阵/有效秩/高范数异常 token 比例**，直接检验是否出现 DINOv3 §4 所述的密集特征塌缩！

---

## 4. 指标、统计与可视化（必须交付）

1. **核心定量指标（所有表格必须齐全）**：
   - 主指标：**前景 mIoU**（不含背景的各类平均 IoU，以及三类/多类各自 IoU：如 `Nucleus IoU`、`Cytoplasm IoU`）、**Macro-Dice**、**Boundary F1 (BF-score, 2px/4px 容差)**。
   - **不确定性与显著性**：3 训练种子（1/5-shot 为 5 支持种子）均值±标准差；**配对 bootstrap（2,000 次，BM-Cells49 按患者聚类、SegPC 按母视野聚类）95% 置信区间**，并显式输出 **`Δ = Domain_FM - General_DINO` 的配对差值 95% CI**！
   - 明确标注每个库的**预训练接触标签**（Seen / Held-out / Unseen）。
2. **肉眼复核错例图（高优先级，存实验目录并用 `rh exp metrics --badcase` 登记）**：
   - 每个核心库与跨域对输出网格拼图（原图 | GT 掩膜 | DINOv2-B | DinoBloom-B | RedDino-B [| DINOv3-B] | 预测差异图）：
     - 分层抽样：**“DINOv2 显著赢领域模型” Top-6**、**“领域模型显著赢 DINOv2” Top-4**、**“共同失败” Top-4**。
3. **账本与纪律硬约束**：
   - **先完成送审与人类批准再执行！**（若用户未批准，严禁启动训练或写实验结果；执行后每个 Run 单独用 `rh exp new --task T027 --question N0030` 登记、跑完 `rh exp close` 并填满人话四要素与 `--headline-metric`/`--figure`/`--badcase`/`--table`）。
   - **算力控制**：使用 2 张空闲 RTX 3090（GPU 2/3 当前全空），总耗时控制在 1–1.5 小时内；绝不删除或移动任何原始数据集与权重；不在仓库根目录建文件（代码放 `src/dense_probe/`、`scripts/dense_probe/`、`configs/dense_probe/`，中间产物放 `scratch/dense-fm-plan/`）。
