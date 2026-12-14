---
id: L001
title: 冻结读出与跨域袋预测
route: same-track
queries:
- DinoBloom
- CLS token cross-domain few-shot learning
- whole slide patch tokens multiple instance learning
abstraction: null
sources: [openalex, dblp, arxiv]
source_status:
  openalex:
    network_error: 2
    rate_limited: 1
  dblp:
    error: 1
    network_error: 2
  arxiv:
    network_error: 3
year_from: 2023
obs: []
idea: null
n_results: 0
picked: []
screened: true
created: "2026-12-14T22:25:54+08:00"
author: codex_coder
warnings:
- openalex 对查询“DinoBloom”network_error（可设置 OPENALEX_API_KEY）
- dblp 对查询“DinoBloom”error（DBLP 可能返回反爬页面，改用 openalex/s2）
- arxiv 对查询“DinoBloom”network_error
- openalex 对查询“CLS token cross-domain few-shot learning”network_error（可设置 OPENALEX_API_KEY）
- dblp 对查询“CLS token cross-domain few-shot learning”network_error（DBLP 可能返回反爬页面，改用 openalex/s2）
- arxiv 对查询“CLS token cross-domain few-shot learning”network_error
- openalex 对查询“whole slide patch tokens multiple instance learning”rate_limited（可设置 OPENALEX_API_KEY）
- dblp 对查询“whole slide patch tokens multiple instance learning”network_error（DBLP 可能返回反爬页面，改用 openalex/s2）
- arxiv 对查询“whole slide patch tokens multiple instance learning”network_error
screened_at: "2026-12-14T22:26:38+08:00"
---

# 检索日志 L001：冻结读出与跨域袋预测

- 路线：**same-track**
- 查询：`DinoBloom`；`CLS token cross-domain few-shot learning`；`whole slide patch tokens multiple instance learning`
- 数据源：openalex(network_error×2,rate_limited×1)，dblp(error×1,network_error×2)，arxiv(network_error×3)
- 结果：0 篇（去重后），完整数据见 `results.jsonl`
- ⚠️ openalex 对查询“DinoBloom”network_error（可设置 OPENALEX_API_KEY）
- ⚠️ dblp 对查询“DinoBloom”error（DBLP 可能返回反爬页面，改用 openalex/s2）
- ⚠️ arxiv 对查询“DinoBloom”network_error
- ⚠️ openalex 对查询“CLS token cross-domain few-shot learning”network_error（可设置 OPENALEX_API_KEY）
- ⚠️ dblp 对查询“CLS token cross-domain few-shot learning”network_error（DBLP 可能返回反爬页面，改用 openalex/s2）
- ⚠️ arxiv 对查询“CLS token cross-domain few-shot learning”network_error
- ⚠️ openalex 对查询“whole slide patch tokens multiple instance learning”rate_limited（可设置 OPENALEX_API_KEY）
- ⚠️ dblp 对查询“whole slide patch tokens multiple instance learning”network_error（DBLP 可能返回反爬页面，改用 openalex/s2）
- ⚠️ arxiv 对查询“whole slide patch tokens multiple instance learning”network_error

## 结果（按综合得分）

| # | 标题 | 年份 | 发表 | 标记 | 来源 |
|---|---|---|---|---|---|

## 筛选记录

<!-- 用 `rh lit pick L001 <序号> --why "..."` 记录每篇入选理由；全部看完后 `rh lit pick L001 --done`。 -->

## 结论

- （这一轮检索告诉了我们什么？哪些方向已被做过？哪些跨域机制值得借鉴？）
