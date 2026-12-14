# T031　发布清单核对

2026-12-14。对照数据根目录 README、各发布说明和已有核查。仅查看公开标签表、文件名和许可，未打开医学图像、生成实验划分、读取权重或试跑。分类的统计由 [只读核对](check-releases.py) 输出到 [分母表](release-counts.txt)。下列名义数量不扣后续发现的重复、坏图或标签冲突。

|分类原件|标注依据、许可|可解释单位及分母|
|---|---|---|
|[KU-Optofil 17333317](https://zenodo.org/records/17333317) |[Scientific Data 2026](https://doi.org/10.1038/s41597-026-06761-y) 的 Expert Annotation and Quality Control 与 Train/Validation/Test Splits。两位从业十年以上技师独立标注，分歧由第三位仲裁。CC BY 4.0。|仅按患者版表配 ZIP，31,484 行与论文总数有差异。排除训练区 3,204 个 unknown。已知患者 192/27/56 互斥，取五类后 188/26/55 人，16,972/2,328/4,866 张，测试嗜碱粒细胞仅 46 张、28 人。|
|[WBCBench bb00cc1a](https://huggingface.co/datasets/Xin-Tian/wbcbench2026/tree/bb00cc1ad76db5158b6f4f86134705009653d88a) |发布 README 的 How collected、Splits、Changes、LICENSE 1.0 第 2–6 节。血液病理专家逐图标注，疑难由五人讨论。用赛后修正标签。仅限获授权者本地非商用科研，不再分发，公开演示或出版按 Tian 等要求引用，至多 10 图。|原始 pristine，训练两段合计 28,946、验证 4,572、测试 14,805 张五类图，296/49/148 片。病例键跨区交集为零。至少 24 人跨官方分区，未获个人映射，不可尝试再识别。外部预测不在该目标拟合，内部参照只到片。|
|[Acevedo PBC v1](https://doi.org/10.17632/snkd93bnjr.1) |DataCite description 明写 expert clinical pathologists。Barcelona DM96，健康供者，CC BY 4.0。|原 ZIP 内层剔除 21 个点开头伴随条目，17,092 个 JPG，五类目录 10,298。已知全库 17,076 份唯一内容、1 组跨类冲突。无患者键，去重后只到同源图组。|
|[CytologIA](https://www.data.gouv.fr/datasets/cytologia) |[npj Precision Oncology 2026](https://doi.org/10.1038/s41698-026-01484-0) Methods、图 3。中心形态专家初标，另四位复核。发布页 licence ouverte 2.0，保留 GFHC 署名、版本与原始链接。|使用最终 CSV 与原图。主办方关联仓库名单按 NAME 匹配为 48,417/20,751 图，交集零，覆盖 69,168 图。与正文 46,479/22,689 数字不同，采用可追溯名单定义的研究分区，不声称复现官方划分。五类开发 15,095 框，留出 6,511 框来自 6,334 张图。无患者或医院键。|

五类的共同核心是普通淋巴、单核、嗜酸和嗜碱。KU 与 WBCBench 第五类均限分叶中性粒。Acevedo 收全中性粒目录，CytologIA 对应 PNN，未证实两者覆盖的成熟阶段完全相同。KU 与 WBCBench 的测试端不可把细胞数当成患者数。同片分析中 EO/BA 同在 62 片，SNE/LY 同在 147 片，LY/MO 同在 143 片。只查询分母，不用标签选择读出。上述四库中，DinoBloom 论文明确排除 Acevedo，其余在公开训练名录未查见，不能承诺逐图未见。

## 病例来源

使用 [rh data find 的逐项结果](data.txt) 中 mil-hehr-v1-exposure、mil-apl-v1-signed、mil-caito-409-v1、mil-haemo-qc9-v1、mil-cnmc-uid-v1 的匹配清单和其公开依据。查重以原件同源组为准，不用历史裁图或特征。来源不同即可研究跨库，互为发布镜像、派生版或同一库内部划分不计跨库。

|发布与许可|核查后可用的对照|边界|
|---|---|---|
|[AML-Hehr TCIA v1](https://doi.org/10.7937/6PPE-4020)，CC BY 4.0|189 人，81,214 张。四亚型 37/36/24/32，供者 60。PML::RARA 24 对其他 AML 105，取 AML 有 60,909 张。|论文 §2 是 189 人，§3 是 242 人，公开树的 splits 只有 BMC。重新抽取 Hehr 的 20% 不能证明未接触，本轮对 DinoBloom 只作训练源。|
|[APL–AML / DeepAPL v1](https://doi.org/10.6084/m9.figshare.14294675.v1)，CC0|原始 Signed slides 的 15,632 个 JPG，患者键含多层目录。发现队列 22/60，时间留出 12/12。|签发和未签发有相同文件，不能合用。同一患者两个目录并袋。保留原时间边界。|
|[cAItomorph](https://doi.org/10.82296/hmgu-nefeli.9bv4e-3ag16)，CC BY 4.0|发布的是内部测试队列 409 人。按细诊断 MDS 38 和供者 99 合计 67,656 图。另有 AML 37，不包含 ALL 7 和 AL 2。|MDS-MPN 不等同 MDS。与 DinoBloom 曾涉及的 MLL23 同院且采样时间交叉，患者重合未知。不同任务复用 99 位供者不可算两次验证。|
|[Haemorasis S-BIAD440](https://www.ebi.ac.uk/biostudies/bioimages/studies/S-BIAD440)，原片遵守 EMBL-EBI 条款及权利人限制，P0/P3 为 CC BY 4.0|本机 353 片。当前 QC 指针 9fe7edcc415062c6，344 个 slide/case。P0 诊断，训练 MDS/正常 155/40，验证 22/6，测试 45/11，排除贫血。|MLL 同机构。原片加既有坐标回裁，需核对定位来源、坐标和训练接触。不同片不能保证不同患者。取图方式是迁移因素。|
|[C-NMC 2019](https://doi.org/10.7937/tcia.2019.dc64i46r)，CC BY 3.0|按原 UID 含 H 前缀。训练 73 人官方三折，初赛 13/15 人，终测无逐例真值。|已筛选的同类细胞按供者归袋，只能作边界对照。|

原始发布、训练接触与许可的缺口按对应数据处理。执行前仅对已选组合补清单交叉、来源、图像级重复及可追溯主体隔离。不得将医学图像、身份或逐病例输出发送至外部服务。
