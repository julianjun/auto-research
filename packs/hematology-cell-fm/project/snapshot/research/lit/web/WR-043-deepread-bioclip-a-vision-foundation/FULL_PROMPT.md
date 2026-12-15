请阅读下方任务说明（研究课题、约束和任务说明都在里面），按其中“任务”和“输出格式”完成这次指定论文精读提炼。务必联网检索并按任务契约精读原文；不确定的信息留空，绝不编造。所有分析用中文，论文标题保持英文原文。

---

# 网页版 GPT 调研任务包：BioCLIP: A Vision Foundation Model for the Tree of Life（指定论文精读提炼）

> 你是一位严谨、读过大量论文的研究助理，正在帮一位研究者做文献工作。请开启联网搜索（有“深度研究 / Deep research”就用它），按契约核查全文与代码。

## 已有书目（如有新的原文依据可补充）
- DinoBloom: A Foundation Model for Generalizable Cell Embeddings in Hematology (MICCAI)
- Can You Trust Frozen Hematology Foundation Models under Acquisition Shift? (HemaRAI（MICCAI 工作坊）)
- A Novel Harmonization-Aware Framework for Cross-Center Blast Detection in Peripheral Blood Leukocyte Classification (Diagnostics)
- Uni-Hema: Unified Model for Digital Hematopathology (CVPR)
- RedDino: A foundation model for red blood cell analysis (MICCAI)
- CytoDINO: Risk-Aware and Biologically-Informed Adaptation of DINOv3 for Bone Marrow Cytomorphology (arXiv 预印本)
- Genetically Aligned Patient Representations Improve Hematological Diagnosis (MICCAI)
- Benchmarking White Blood Cell Classification Under Domain Shift (ICASSP)
- WBCBench 2026: A Challenge for Robust White Blood Cell Classification Under Class Imbalance (ISBI)
- Evaluating Cross-Domain Transfer and Adaptation-Free External Generalization of Retinal- and ImageNet-Pretrained Models for White Blood Cell Classification (Applied Sciences)
- Task-guided Hierarchical Multi-stain CycleGAN with Contrastive Learning for Robust White Blood Cell Classification (HemaRAI（MICCAI 工作坊）)
- Retrieval-Augmented Vision Foundation Models for Robust Leukemia Cell Classification across Multiple Microscopy Datasets (SPIE · Applications of Machine Learning)
- WBCAtt: A White Blood Cell Dataset Annotated with Detailed Morphological Attributes (NeurIPS · Datasets and Benchmarks)
- WBCAtt+: Fine-Grained Pixel-Level Morphological Annotations for White Blood Cell Images (Medical Image Analysis)
- A Large-scale Multi Domain Leukemia Dataset for the White Blood Cells Detection with Morphological Attributes for Explainability (MICCAI)
- Integrating Clinical Knowledge into Concept Bottleneck Models (MICCAI)
- HemBLIP: A Vision-Language Model for Interpretable Leukemia Cell Morphology Analysis (ISBI（技术日程收录）)
- Deep generative classification of blood cell morphology (Nature Machine Intelligence)
- WBC-CLIP: A multimodal vision-language framework for morphology aware white blood cell analysis (Image and Vision Computing)
- Gated Attention-Augmented Double U-Net for White Blood Cell Segmentation (Journal of Imaging)
- A Curated and Re-annotated Peripheral Blood Cell Dataset Integrating Four Public Resources (Scientific Data)
- An expert-level vision-language model for multitask diagnostic morphology in clinical laboratories (npj Digital Medicine)
- CellSAM: a foundation model for cell segmentation (Nature Methods)
- Explainable AI identifies diagnostic cells of genetic AML subtypes (PLOS Digital Health)
- Deep learning for diagnosis of acute promyelocytic leukemia via recognition of genomically imprinted morphologic features (npj Precision Oncology)
- Computational analysis of peripheral blood smears detects disease-associated cytomorphologies (Nature Communications)
- AI-based hematological malignancy prediction from peripheral blood smears in a large diagnostic laboratory cohort (Leukemia)
- QG-MIL: A Gated Transformer Aggregator for Domain-Agnostic Multiple Instance Learning in Medical Imaging (MICCAI)
- Foundation-model cell features with multiple instance learning versus a whole-field neural network for leukemia subtyping from microscope-captured blood smear images: internal and external validation (medRxiv 预印本)
- Systematic review and meta-analysis of AI methods for immature WBC subtype classification (Machine Learning with Applications)
- Multimodal AI in hematology: a systematic review of fusion approaches for automated diagnosis of blood disorders (The Egyptian Journal of Internal Medicine)
- Pathology Foundation Models are Scanner Sensitive: Benchmark and Mitigation with Contrastive ScanGen Loss (International Workshop on Foundation Models for General Medical AI)
- Evaluating batch correction methods for image-based cell profiling (Nature Communications)
- Avoiding Leakage Poisoning: Concept Interventions Under Distribution Shifts (ICML)
- WILDS: A Benchmark of in-the-Wild Distribution Shifts (ICML)
- Classification of white blood cells (leucocytes) from blood smear imagery using machine and deep learning models: A global scoping review (PLOS ONE)
- Synergizing Deep Learning and Biological Heuristics for Extreme Long-Tail White Blood Cell Classification (2026 IEEE 23rd International Symposium on Biomedical Imaging (ISBI))
- Robust White Blood Cell Classification with Stain-Normalized Decoupled Learning and Ensembling (2026 IEEE 23rd International Symposium on Biomedical Imaging (ISBI))
- VFM-SSL-BMADCC-Framework: vision foundation model and self-supervised learning based automated framework for differential cell counts on whole-slide bone marrow aspirate smears (Frontiers in Medicine)
- DeepHeme, a high-performance, generalizable deep ensemble for bone marrow morphometry and hematologic diagnosis (Science Translational Medicine)
- Automated bone marrow cell classification using ensemble learning: performance, generalization, and clinical interpretability (Frontiers in Medicine)
- Development and multicenter validation of an AI-driven detection system for DLBCL cells in bone marrow smears (Scientific Reports)
- Attention-guided fusion of swin transformer and DINOv2 features for peripheral blood cell classification across eight classes (Discover Artificial Intelligence)
- Decoupling detection and classification to improve morphological phenotype analysis of sickle red blood cells in full-scope microscopy (Biomedical Signal Processing and Control（卷期 2027-01，2026-04 已有预印本）)
- Multi-Stage Fine-Tuning of Pathology Foundation Models with Head-Diverse Ensembling for White Blood Cell Classification (2026 IEEE 23rd International Symposium on Biomedical Imaging (ISBI))
- Ensemble of Small Classifiers For Imbalanced White Blood Cell Classification (2026 IEEE 23rd International Symposium on Biomedical Imaging (ISBI))
- A high-resolution large-scale dataset of pathological and normal white blood cells (Scientific Data)
- A large dataset of white blood cells containing cell locations and types, along with segmented nuclei and cytoplasm (Scientific Reports)
- Test-Time Augmentation for Cross-Domain Leukocyte Classification via OOD Filtering and Self-Ensembling (Journal of Imaging)
- Improving the generalizability of white blood cell classification with few-shot domain adaptation (Journal of Pathology Informatics)
- A large expert-annotated single-cell peripheral blood dataset for hematological disease diagnostics (Scientific Data)
- Reliability-Aware Morphology-Based Automated Platelet Analysis for Identification of CBC Unreliability From Peripheral Blood Smear Images (International Journal of Biomedical Imaging)
- Exhaustive white blood cell extraction and profiling across whole-slide images of blood and bone marrow smears (medRxiv 预印本)
- BloodContourNet: A YOLO-Based Density-Aware Bézier Refinement Framework for Peripheral Blood Cell Detection (Diagnostics)
- Adaptive Stain Normalization for Cross-Domain Medical Histology (Medical Image Computing and Computer Assisted Intervention – MICCAI 2025)
- DWS-YOLO: A Lightweight Detector for Blood Cell Detection (Applied Artificial Intelligence)
- YOLOECL a lightweight model for blood cell detection in intelligent medical testing equipment (Discover Artificial Intelligence)
- Consistency Regularization and Semi-Supervised Blood Cell Detection Algorithm Based on YOLOv5-ALT (Algorithms)
- Rapid multi-species malaria parasite detection using deep learning (npj Digital Medicine)
- Multicentric data challenge for artificial intelligence-based classification of leukocytes: results from the CytologIA consortium (npj Precision Oncology)
## 已排除清单（切勿再次推荐）


## 任务

调研主题：BioCLIP: A Vision Foundation Model for the Tree of Life
通读指定论文的正文、核心表格、附录及官方代码说明，逐条提取复现所需信息和相互矛盾的证据。
- BioCLIP: A Vision Foundation Model for the Tree of Life

## 研究者的硬约束（检索与筛选时必须考虑）

- C10 Gemini 导入 GitHub 的单仓库上限为 5,000 个文件、总大小 100 MB。保持 Gemini 和 Claude 开发、查证所需的上下文，优先消除重复和低价值的大文件与小文件，持续控制增长。
- C11 仅限 T036 首轮。聚焦 DinoBloom 的 CLS Token。Gemini 网页版须主动大量检索和阅读相关外部文献与资料，覆盖 ViT、DINO 和本课题直接相关的工作，跨领域工作按相关性纳入。仅浏览项目仓库不满足本轮要求。
- C12 仅限 T036 本轮。单细胞分类和 MIL 都做。跨域按数据集区分，不要求跨医院。DinoBloom 明确用于预训练的数据只能作为跨库训练源，不能做域内或跨库测试。分类选有判断价值的代表库，MIL 覆盖研究员所列各库，先核实 BM-Cells49 的患者级可行性，Haemorasis 用已处理数据。
- C13 仅限 T036 本轮。八项全部纳入，每项一张显卡、墙钟不超过 1 小时。按空闲情况最多四张卡并行四项，不沿用五个训练种子。
- C14 T036 研究员澄清，覆盖 C13 中的时限和签批稿中计时措辞。一小时是单项安排目标，取消55分钟停止新增计算和60分钟硬停，不中断正在执行的比较。八项全部做，一项一卡，最多四项并行，训练固定一个种子。
- C15 今后每轮探索不限实验个数。按现有算力从第一项启动到最后一项完成，整轮最多 3 小时，并行重叠只算一次。不设最低时长，能提前结束就提前结束，不为凑时间加实验或延长运行。C3 的日常探索时长也不作下限。
- C16 每轮由 Gemini 网页版构思、写首稿、回应审稿和解读结果。Codex 整理原话与背景，核实事实、引用、可解释性、硬约束与预算，获批后执行并记录实测，核对小结。Codex 不代写方案，不以价值判断否决想法或擅自叫停研究。修订后仍有关键分歧，由研究员拍板。
- C17 Gemini 和 Codex 都只能把论文结果当参考。可借鉴动机、思路和做法，声誉及公开代码、配置和输出只影响参考权重。能低成本验证且可能带来新线索的说法，优先安排本地实测。引用本地结果须核对实验编号、数据、划分、方法、生效配置和种子。
- C18 仅限 T037 主线。沿用 DINO 路线，核心贡献须来自血细胞预训练方法。最终须检验在 DINOv2 上、尽量复用 DinoBloom 同一批数据集且数据量同量级时能否超越 DinoBloom。允许原始样本有差别并交代。可另用 DINOv3 或更大数据，但不能单凭换基座或扩数据证明方法有效。
- C19 仅限 T038 首轮。Gemini 须广泛联网检索并核对原文和资料，覆盖血细胞、其他医学领域，尤其是通用视觉顶会改进 DINO 预训练的工作和诊断做法。论文结果只作有限参考。首轮找可以实测、允许被推翻的线索，不预设已有痛点或必须产出论文方法。
- C20 仅限 T038 本轮。研究员指定 SegPC 2021 不使用，因只标选定浆细胞。Raabin-WBC 的分割只用裁好的单细胞图。其余点名的数据集逐个核实并随审稿回传给 Gemini，均为候选。
- C21 本课题从现在起，按并行排队后的整轮预计用时不超过 6 小时（360 分钟）安排，覆盖 C3 的日常卡数和单项时限、C15 的整轮上限。默认直接用 4 张 RTX 3090，CPU 按需使用，不另设核数上限。只有他人大量占用显存、剩余空间不足以运行待排任务时才考虑少用卡。独立任务并行排队，空卡即补位。从第一项启动算到最后一项完成，重叠只算一次。不限项数，不设时长下限，不凑时间。
- C22 探索期优先选择能回答问题的高性价比实验。放宽整轮上限是为了防止高估耗时后过度简化方案。结论同样清楚时选省时的做法，不为用满卡或时长堆规模。也不要为远离上限而削减关键对照、必要的样本覆盖或重复，导致即使跑完也分不清几种解释。
- C23 仅限 T040 的第一轮 T041。研究员取消本轮预计总时长上限，覆盖 C21 的整轮时限和更早的默认时限。沿用四张 RTX 3090 按需并行、空卡补位，通宵排完获批项目。逐项估时并列出并行后的总时长。不凑时长，不默认用五个种子堆重复，保留回答问题所需的完整预训练、对照与评估。
- C24 仅限 T040。核心改动放在血细胞领域预训练期间。首轮 T041 四条支线并行，从已下载的公开数据中取约十万样本，以完整预训练为主。下游只评分类和分割，均含域内与跨域。按固定步数保存权重及开发集评估结果，评估不参与早停。测试涵盖预训练已用来源的隔离留出及从未用过的来源，训练样本和同源副本不得进入测试。
- C25 仅限 T041。Gemini 和 Codex 须广泛检索，超出点名论文与仓库范围。Gemini 要读大量外部原文，尤其关注 DINO、ViT 和可迁移的最新顶会顶刊工作。训练机制支线大胆提出可检验的假说和配套实验供研究员选择，交代血细胞中的依据，频域和 iBOT 是例子。

检索年份范围 截至检索当天
## 全文精读与检索契约

绝不编造论文、荣誉、实验或引用。你只负责文献检索与客观全文提取。严禁替研究者决定选题、提出主观 Idea 或撰写指挥实验的建议。
凡有公开全文必须通读方法、实验设置、核心表格、局限和附录。交叉查 arXiv、PMC、CVF OpenAccess、OpenReview、papers.miccai.org、出版社与作者主页。有官方代码须查 README、实现配置、权重与许可，注明实际定位。只有确认硬付费墙且无公开预印本时才允许 abstract-only，只记录读到的事实。
开头给出《检索覆盖说明》，列出领域任务词与临床同义词、去术语化的方法/统计词、3–5 篇代表工作或数据集作为锚点。滚雪球检索须覆盖近 2–3 年前向引用与后向参考文献，列出检索范围、日期与缺口。
优先通用 AI/CV/ML 核心主会（CVPR/ICCV/ECCV/NeurIPS/ICLR/ICML/AAAI/IJCAI/ACM MM/ACL/EMNLP/KDD）、MICCAI 主会、IPMI 和旗舰期刊（Nature/Science/Cell/Lancet/NEJM 研究系列、TPAMI/IJCV/TMI/TIP/MedIA/JMLR），以及下文“本课题领域出处”列出的领域旗舰期刊。其次检索 MIDL/ISBI/WACV/BMVC/BIBM/ICASSP 和专业期刊。
按用途读：领域期刊、临床研究、权威指南与报告只提取真实痛点、场景、后果和数据特点，不借算法；顶会顶刊重点提取 motivation 怎样从现象抓到问题、方法怎样设计；同类 baseline 提取做了什么、怎么评测、没测什么。
每篇写 claims（作者的核心主张、成立条件、证据位置）和 untested_premise（作者默认成立但没有直接检验的前提）。研究者会把这些前提当作待检验的靶子，请如实写，不要替作者圆。
论文里的数值是作者报告的结果，不是已知事实：照原表摘录时注明表号、设置，以及有没有公开代码、配置和可复现输出，不要写成“已证明”或“X 一定优于 Y”。顶会、大厂论文也可能划分泄漏或挑了种子，研究者会用自己的小实验去核实。
宁缺毋滥，严禁用 MDPI、PLOS ONE、Scientific Reports、Frontiers、Hindawi、Cureus、地方小刊或短摘要凑数。非优先来源仅当首发关键公开基准或提供无顶会替代的完全同设定证据时单列，填写 exception_note。高质量工作只有 12 篇就只列 12 篇。
旧字段 read_priority 仅兼容历史档案，本次无需提供。阅读优先级与研究决策由研究者判断。

## 本课题领域出处（只用于痛点、场景与数据事实，不借方法）

- 领域旗舰期刊：Blood / Leukemia / Haematologica / American Journal of Hematology / Journal of Hematology & Oncology / Lancet Haematology
- 权威指南与报告：专业学会临床指南与专家共识 / 监管机构对 AI 医疗器械的审评报告与指导原则 / 大型多中心外部验证研究 / 医学影像 AI 报告规范（如 CLAIM、TRIPOD+AI 类清单） / WHO Classification of Haematolymphoid Tumours（第 5 版） / International Consensus Classification（ICC）of myeloid neoplasms and acute leukemias / ICSH 外周血细胞形态学命名与分级标准化建议 / CLSI H20 参考白细胞分类计数方法 / 各国血液学会关于外周血涂片复检的规则与共识

## 纳入标准（防过检：每篇必须写明满足哪一条）

- **R1** 与检索主题同任务或同设定的代表工作、强 baseline 或公开基准。
- **R2** 对研究者的问题提供直接证据：现象、反例、失败分析、对照实验。
- **R3** 提供领域事实：真实场景的痛点、后果、数据特点、评测惯例（含权威指南与报告）。
- **R4** 提供可借鉴的机制或分析工具，且出自顶会主会、顶刊或知名 AI 机构技术报告。
只沾关键词、说不出满足哪条的不要列。宁缺毋滥。

## 输出格式（必须遵守，否则无法自动入库）

先用中文写分析（按上面的任务组织）。然后**对每一篇论文**输出一个 ```paper 代码块，块内每行 `字段: 值`，不知道就写 unknown，不要省略字段名。字段说明：

- `title`：论文完整英文标题（必须与原文一致）
- `year`：年份
- `venue`：会议/期刊 + 年份，如 CVPR 2024；预印本写 arXiv
- `honor`：best paper / best paper candidate / oral / spotlight / highlight / poster / unknown（只写你在官方页面或 OpenReview 上看到的）
- `arxiv`：arXiv 号，如 2404.09556；不确定就留空，绝不猜
- `doi`：DOI；不确定就留空
- `url`：论文页面链接（官方/OpenReview/CVF/arXiv）
- `code`：官方代码链接；没有写 none
- `venue_type`：conference-main / workshop / journal / preprint；卫星会在 venue 中明确写 Workshop
- `journal_if_est`：期刊 IF 区间，注明来源年份；未知填 unknown，仅供参考
- `paper_category`：general-algo 通用算法 / med-algo 医学算法 / med-domain 临床或数据贡献
- `read_depth`：full-text+code / full-text / abstract-only，按实际阅读记录
- `evidence_loc`：原文章节、表号、附录、代码仓 README/配置/权重定位
- `problem_and_setting`：具体任务、输入输出、域内/跨中心直测/适应/目标微调协议
- `method_summary`：架构、训练机制及实现细节，列出开放的权重与脚本
- `key_findings`：引用原表号、数据集、指标及数值，说明实验发现
- `data_and_splits`：公开或私有、样本和病人数、划分单位与同源风险
- `compute`：GPU 型号、数量、训练及推理耗时，未报告写 unknown
- `limitations`：作者承认或实验直接揭示的局限
- `takeaway_algo`：客观提取一个可复用机制；常规应用写 none（常规方法应用，无特殊算法机制价值）
- `takeaway_domain_data`：可复用的领域证据、公开资源或评测事实，纯通用算法写 none
- `exception_note`：非首选来源仍入选的独有数据或同设定证据；其他留空
- `inclusion`：满足下文哪条纳入标准（写编号）及一句理由；说不出就不要列这篇
- `claims`：作者的核心主张：在什么条件下声称什么，证据在哪个表/图
- `untested_premise`：作者默认成立、但没有直接检验的前提；没有写 none

示例：

```paper
title: …
year: …
venue: …
honor: …
arxiv: …
doi: …
url: …
code: …
venue_type: …
journal_if_est: …
paper_category: …
read_depth: …
evidence_loc: …
problem_and_setting: …
method_summary: …
key_findings: …
data_and_splits: …
compute: …
limitations: …
takeaway_algo: …
takeaway_domain_data: …
exception_note: …
inclusion: …
claims: …
untested_premise: …
```
