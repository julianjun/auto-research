---
id: "CARD:stevens2023-bioclip-vision-foundation-model"
title: "BioCLIP: A Vision Foundation Model for the Tree of Life"
authors:
- Samuel Stevens
- Jiaman Wu
- Matthew J Thompson
- Elizabeth G Campolongo
- Chan Hee Song
- David Edward Carlyn
- Li Dong
- Wasila M Dahdul
year: 2023
venue: arXiv
arxiv_id: "2311.18803"
url: "https://arxiv.org/abs/2311.18803"
code_url: "https://github.com/Imageomics/bioclip"
tags: []
abstraction_tags: []
verified: verified
source: lit add
projects: [.]
status: draft
created: "2026-12-16T01:55:38+08:00"
updated: "2026-12-16T01:55:38+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text+code
evidence_loc: "CVPR 2024 正式版 pp. 19412–19424，正文选读 §3.1–3.2、§4.1–4.6，表 3–6。CVF 论文页明确关联 arXiv:2311.18803。https://openaccess.thecvf.com/content/CVPR2024/html/Stevens_BioCLIP_A_Vision_Foundation_Model_for_the_Tree_of_Life_CVPR_2024_paper.html 正式 DOI 10.1109/CVPR52733.2024.01836。"
depth_gap: needs_fulltext
---

# BioCLIP: A Vision Foundation Model for the Tree of Life

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
动物、植物和真菌图像的细粒度分类。比较生物分类树与不同名称表达对未见物种迁移的影响。

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
按从根到叶的次序把分类层级拼成文本。图像和文字编码器在共享空间做对比学习。论文按每图与一种可用命名形式配对来描述混合训练，公开代码的随机分支按批选择命名形式，包含学名、俗名、分类路径和相应组合。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
物种树有七级分类结构。文中没有直接检验血细胞多库标注的冲突、缺失或像素监督。表 4 的零样本和少样本分类采用不同信息和分类规则，不能直接解释目标域分割曲线。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
区分标签层级、文本格式与测试时可用信息，核对表 5 文本组合和表 6 目标函数对照的不同分母。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/Imageomics/bioclip
TreeOfLife-10M 主训练与 1M 样本消融分开。表 5 在预训练排除的 Rare Species 上交叉比较训练与测试名称。表 6 在 1M 上比较不同预训练目标。零样本用文本分类，少样本用图像类中心。
论文表 5 显示只用单一名称格式训练时更换测试格式可明显掉分，结果取决于训练和测试两端的文字。属原文报告，未经本地复现。
Imageomics/bioclip 的 src/training/data.py 第390–392行将五种文本分别编码后与图像一起返回。src/training/train.py 第92–98行的 text_type=random 分支按 step 设随机种子，每批从五组文本中选一整组。代码文件 blob 5a08be0c1e788c8e12f31deaf05ef7d9a24e3069 和 2c169233b10645223ff3c30e8c92beb79133cbe5。未核实作者实际发布权重的运行参数。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
（待填写）

## 笔记


[来源: 手动投喂 · 阅读深度: full-text+code · 依据: CVPR 2024 正式版 pp. 19412–19424，正文选读 §3.1–3.2、§4.1–4.6，表 3–6。CVF 论文页明确关联 arXiv:2311.18803。https://openaccess.thecvf.com/content/CVPR2024/html/Stevens_BioCLIP_A_Vision_Foundation_Model_for_the_Tree_of_Life_CVPR_2024_paper.html 正式 DOI 10.1109/CVPR52733.2024.01836。]
