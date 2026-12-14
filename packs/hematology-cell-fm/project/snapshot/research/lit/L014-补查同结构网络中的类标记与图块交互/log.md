---
id: L014
title: 补查同结构网络中的类标记与图块交互
route: same-track
queries: [Revisiting and Patch Token Interaction, vision transformer token interactions, Marouani]
abstraction: null
sources: [arxiv, s2]
source_status:
  arxiv:
    empty: 1
    ok: 1
    network_error: 1
  s2:
    network_error: 2
    rate_limited: 1
year_from: 2025
obs: []
idea: null
n_results: 5
picked: [5]
screened: true
created: "2026-12-14T22:45:12+08:00"
author: codex_coder
warnings:
- s2 对查询“Revisiting and Patch Token Interaction”network_error（可设置 S2_API_KEY）
- s2 对查询“vision transformer token interactions”rate_limited（可设置 S2_API_KEY）
- arxiv 对查询“Marouani”network_error
- s2 对查询“Marouani”network_error（可设置 S2_API_KEY）
screened_at: "2026-12-14T22:45:38+08:00"
---

# 检索日志 L014：补查同结构网络中的类标记与图块交互

- 路线：**same-track**
- 查询：`Revisiting and Patch Token Interaction`；`vision transformer token interactions`；`Marouani`
- 数据源：arxiv(empty×1,ok×1,network_error×1)，s2(network_error×2,rate_limited×1)
- 结果：5 篇（去重后），完整数据见 `results.jsonl`
- ⚠️ s2 对查询“Revisiting and Patch Token Interaction”network_error（可设置 S2_API_KEY）
- ⚠️ s2 对查询“vision transformer token interactions”rate_limited（可设置 S2_API_KEY）
- ⚠️ arxiv 对查询“Marouani”network_error
- ⚠️ s2 对查询“Marouani”network_error（可设置 S2_API_KEY）

## 结果（按综合得分）

| # | 标题 | 年份 | 发表 | 标记 | 来源 |
|---|---|---|---|---|---|
| 1 | [Vision Token Pruning via Query-Vision Interaction Decomposition](https://arxiv.org/abs/2610.33215) | 2026 | arXiv | preprint 自称:NeurIPS | arxiv |
| 2 | [Vision Transformers Need Better Token Interaction](https://arxiv.org/abs/2605.23868) | 2026 | arXiv | preprint | arxiv |
| 3 | [Good Token Hunting: A Hitchhiker's Guide to Token Selection for Visual Geometry Transformers](https://arxiv.org/abs/2605.23892) | 2026 | arXiv | preprint | arxiv |
| 4 | [CAViT -- Channel-Aware Vision Transformer for Dynamic Feature Fusion](https://arxiv.org/abs/2602.05598) | 2026 | arXiv | preprint ★best paper award 自称:CVPR | arxiv |
| 5 | [Revisiting [CLS] and Patch Token Interaction in Vision Transformers](https://arxiv.org/abs/2602.08626) | 2026 | arXiv | preprint 自称:ICLR | arxiv |

## 筛选记录

<!-- 用 `rh lit pick L014 <序号> --why "..."` 记录每篇入选理由；全部看完后 `rh lit pick L014 --done`。 -->
- #5 Revisiting [CLS] and Patch Token Interaction in Vision Transformers（arXiv 2026）— 补齐 ICLR 主会原文，从层归一化机制区别重新训练与冻结读出。

## 结论

- （这一轮检索告诉了我们什么？哪些方向已被做过？哪些跨域机制值得借鉴？）
