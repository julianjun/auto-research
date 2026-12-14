---
id: "CARD:lendering2026-subspacead-training-free-few"
title: "SubspaceAD: Training-Free Few-Shot Anomaly Detection via Subspace Modeling"
authors: [Camile Lendering, Erkut Akdag, Egor Bondarev]
year: 2026
venue: CVPR
arxiv_id: "2602.23013"
url: "https://openaccess.thecvf.com/content/CVPR2026/html/Lendering_SubspaceAD_Training-Free_Few-Shot_Anomaly_Detection_via_Subspace_Modeling_CVPR_2026_paper.html"
code_url: "https://github.com/CLendering/SubspaceAD"
tags: []
abstraction_tags: []
verified: verified
source: web WR-035
projects: [.]
status: draft
created: "2026-12-13T12:14:38+08:00"
updated: "2026-12-13T12:14:38+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text
evidence_loc: WR-035 P56，网页端记录。选读 §3–4、表 1–3、附录 A、B、D、G 表 5、7、10、11，CVF 正式论文及补充 PDF
depth_gap: needs_code_check
---

# SubspaceAD: Training-Free Few-Shot Anomaly Detection via Subspace Modeling

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
质检部署需控制参照库且不能把错位视作正常

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
冻结 DINOv2-G，聚合第 22–28 层，在正常特征拟合主成分并以残差判异

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
旧系统换了模型大小与先验，速度跨卡，未测生产阈值

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
冻结 DINOv2-G，聚合第 22–28 层，在正常特征拟合主成分并以残差判异

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/CLendering/SubspaceAD
MVTec-AD 与 VisA，一、二、四张正常参考，五次独立抽样，批量零样本另用全类测试集
补表 5 和 11 晶体管单参照原始/旋转图 AUROC 96.6±0.8/89.2±7.6，PRO 64.9±1.1/61.1±1.0%，五次标准差

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text · 依据: WR-035 P56，网页端记录。选读 §3–4、表 1–3、附录 A、B、D、G 表 5、7、10、11，CVF 正式论文及补充 PDF]
