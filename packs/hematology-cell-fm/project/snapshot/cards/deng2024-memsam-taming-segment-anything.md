---
id: "CARD:deng2024-memsam-taming-segment-anything"
title: "MemSAM: Taming Segment Anything Model for Echocardiography Video Segmentation"
authors: [Xiaolong Deng, Huisi Wu, Runhao Zeng, Jing Qin]
year: 2024
venue: 2024 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)
doi: 10.1109/cvpr52733.2024.00919
url: "https://ieeexplore.ieee.org/abstract/document/10656025"
code_url: "https://github.com/dengxl0520/MemSAM"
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
read_depth: full-text+code
evidence_loc: WR-035 P82，网页端记录。CVF 正文选读 §3、§4.1–4.4、表 3。test_video.py 的 point_numbers、EchoVideoDataset、get_eval
depth_gap: needs_fulltext
---

# MemSAM: Taming Segment Anything Model for Echocardiography Video Segmentation

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
心超视频只提供两端标签时减少逐帧交互

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
首帧前景随机点，后续记忆提示，SAM 部分更新图像编码器，其他部分继承冻结

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
已知端点，未实测人给点。不能把视频收益解释成节省实际总工时

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
首帧前景随机点，后续记忆提示，SAM 部分更新图像编码器，其他部分继承冻结

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/dengxl0520/MemSAM
CAMUS 500 例 7/1/2，Semi 训练用两端，完整标注测试，EchoNet 原切分，10 帧端点已知
表 3 mDice 全部 93.31，去点 93.17，去记忆提示 91.11，未报此表种子区间
WR-035 网页端报告所引代码或说明文件，未在本地复跑。CVF 正文选读 §3、§4.1–4.4、表 3。test_video.py 的 point_numbers、EchoVideoDataset、get_eval

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
CAMUS 500 例 7/1/2，Semi 训练用两端，完整标注测试，EchoNet 原切分，10 帧端点已知

## 笔记


[来源: WR-035 · 阅读深度: full-text+code · 依据: WR-035 P82，网页端记录。CVF 正文选读 §3、§4.1–4.4、表 3。test_video.py 的 point_numbers、EchoVideoDataset、get_eval]
