---
id: "CARD:ranzinger2024-am-radio-agglomerative-vision"
title: "AM-RADIO: Agglomerative Vision Foundation Model Reduce All Domains Into One"
authors: [Mike Ranzinger, Greg Heinrich, Jan Kautz, Pavlo Molchanov]
year: 2024
venue: 2024 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)
doi: 10.1109/cvpr52733.2024.01187
arxiv_id: "2312.06709"
url: "https://openaccess.thecvf.com/content/CVPR2024/papers/Ranzinger_AM-RADIO_Agglomerative_Vision_Foundation_Model_Reduce_All_Domains_Into_One_CVPR_2024_paper.pdf"
code_url: "https://github.com/NVlabs/RADIO"
tags: []
abstraction_tags: []
verified: verified
source: web WR-035
projects: [.]
status: draft
created: "2026-12-13T12:12:41+08:00"
updated: "2026-12-13T12:12:41+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: WR-035 P42，网页端记录。选读 §4、表 1、3、7、图 4，CVF 正式论文 PDF
depth_gap: needs_code_check
---

# AM-RADIO: Agglomerative Vision Foundation Model Reduce All Domains Into One

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
多任务共用编码器且输入分辨率可变

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
冻结教师，学生及适配头匹配全局与局部特征

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
误差突跳本身只测教师匹配，不能替代任务测试

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
冻结教师，学生及适配头匹配全局与局部特征

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/NVlabs/RADIO
主模型用 DataComp-1B，表 3 改用 LAION-400M 学生实验，教师预训练重叠未知
表 3 无局部到双教师，ADE20K 41.18→48.13，零样本 75.77→74.85，未见差值区间

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P42，网页端记录。选读 §4、表 1、3、7、图 4，CVF 正式论文 PDF]
