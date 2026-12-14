# WR-025 T001 十大顶会 54 届荣誉与全量接收口径最终核验

开启联网搜索或深度研究，在这一项任务中核验 **2021–2026 年十大顶会全部 54 个有效届次**。交付逐届核验表和逐篇荣誉数据，供研究团队在同一批次核对并补入本地资产库。当前库已有所有届次的接收底表，本包中的本地数量只是差异检查起点。完成状态由逐届官方接收分母、逐档名单范围和能够定位到论文的证据共同决定。

## 会议与档位口径

| 会议 | 有效年份 | 核验范围 |
| --- | --- | --- |
| CVPR | 2021–2026 | Award、Oral，2023 起核验 Highlight |
| ICCV | 2021、2023、2025 | Award、Oral。核实 2025 的官方 Highlight |
| ECCV | 2022、2024、2026 | Award、Oral。纳入实际存在的 Highlight 或 Spotlight |
| NeurIPS | 2021–2026 | Award、Oral、Spotlight。逐届核对会场、主会和正式独立轨道 |
| ICLR | 2021–2026 | Award、Oral、Spotlight。ICLR 2023 将官方 Notable-top-5% 映射为 oral，将 Notable-top-25% 映射为 spotlight，保留原标签并分别核对名单 |
| ICML | 2021–2026 | Award、Oral、Spotlight。对 Spotlight Poster 保留官方原词并确认它是明确选出的档位 |
| AAAI | 2021–2026 | 论文 Award。有官方主会 Oral 分类的年份纳入 Oral |
| IJCAI | 2021–2026 | 当届正式论文 Award。Oral 按当前约定记录为无公开独立区分 |
| ACM-MM | 2021–2026 | 主会论文 Award、正式公开的提名和 Oral。ACM MM 2023 官方主轨页有稿件 ID，另核出版社分组与逐篇标题；2026 区分论文集登记范围与主会范围 |
| MICCAI | 2021–2026 | Best Paper、Young Scientist 等当届论文 Award 和 Oral。核对主会卷、日程及不同奖项的实际论文标题 |

Award 包括当届正式论文的 Best/Outstanding/Distinguished Paper、学生论文奖、荣誉提及及官方明确公布、属于任务范围的入围名单。保留获奖、提名、荣誉提及的原文区别。普通 Poster 和普通接收用于接收底表核验。邀请报告、工作坊、评审奖、旅行奖及与当届新发表论文无关的历史奖项各自独立，勿计为当届主会论文荣誉。若会议有正式独立论文轨道，按主会或该轨道分别列清，论文在多场次重复出现时按同届、同轨、同档和论文身份去重。论文拥有多个正式荣誉时，每个荣誉档位一行。

## 执行与退出条件

1. 先核验下方缺口，再逐项复核其余届次、档位和正式轨道。优先使用会议官方接受名单、奖项页、日程、官方节目册、OpenReview 官方页面及正式出版商元数据。对官方名单链接、分页、卷册、子轨道和会场逐项核对。权威索引可用于定位元数据，荣誉以能证明论文档位的官方证据为准。核验使用公开资料和论文落地页，严禁下载论文 PDF。
2. 每届报告主会接收范围和可验证的分母。标明分母来自官方明示总数或独立枚举，明确是否包含正式分轨、是否扣除撤稿及论文集中的非论文记录。有官方可枚举底表时提供完整入口或机器可读索引。发现名单与论文集范围不同、主会名单只有稿件 ID、同一标题或 DOI 出现多次等情况，列出具体差异和对齐证据。
3. 每个适用档位给出完整的逐篇名单，正式英文标题、论文身份和标签出处须一一对应。对只公开部分名单的档位交付已核实子集，并列清短缺范围。用官方说明区分该届未设该档、官方未公开、入口不可达、尚未定位和名单不完整。404、403、反爬、登录要求、只找到首页和搜索不到均不能支持“没有该档”。
4. 单列下方尚未对齐的候选。只在同一届官方题名、稳定 ID 或作者等证据对得上时修正标题或提供别名关系。逐篇记录证据强弱及确实无法定位的项目。所有实质性缺口交研究团队判断，保持在最终清单中。
5. 按十会 54 届实际完成调查，并以官方数或可复算的完整枚举数与交付行数校验每个档位。摘要只收原始公开文本，优先为本次新增和纠正的荣誉论文补证。任何没有可验证来源的名额、论文、荣誉或摘要都保留为待核。年份按会议届次填写。不要只给若干示例、抽样、计划或部分会议信息来代替最终交付。

## 一次回传的成品

请把以下文件作为同一次最终回复的一个下载包，另附中文摘要说明何处已核完、何处仍需人工判断。结果很多时优先生成附件，保持表头一致。若无法生成下载附件，在同一对话分段输出可合并的具名 CSV，并附总清单、分段行数和余下项。以 UTF-8 CSV 输出，含逗号、引号、换行的值按标准 CSV 转义。论文标题使用官方英文原文，可用字段保留官方题名与展示别名。

| 文件 | 列名与用途 |
| --- | --- |
| honors.csv | venue,year,tier,title,url,official_label,doi,official_id,paper_url,track,site,locator,decision。收齐已证实的正式荣誉记录，tier 为 award / oral / spotlight / highlight，url 指向能证实荣誉的官方页面，locator 给出页码、表行、场次、条目标题或锚点，decision 标明获奖、入围等差别。 |
| coverage.csv | venue,year,tier,status,official_count,returned_count,count_method,track_scope,site_scope,official_url,reason。每个有效届次和适用档位一行。没有可靠官方分母时保留空值并解释。status 使用 complete / partial / not_offered / not_published / access_blocked / not_located / count_mismatch。已知条件性档位也记录是否设立、是否公开。 |
| accepted-sources.csv | venue,year,track,official_count,count_method,official_url,metadata_url,coverage_status,scope_notes。报告 54 届的接收底表权威入口和可对账分母，分卷或分轨可多行。若发现底表缺论文或标题需修正，另附 accepted-corrections.csv，列为 venue,year,title,doi,official_id,paper_url,acceptance_url,track,note。 |
| title-reconciliation.csv | venue,year,tier,observed_title,official_title,doi,official_id,evidence_url,resolution,reason。含下方候选的可核验处理结论、仍未解决条目和新发现的身份冲突。 |
| abstracts.csv | venue,year,title,doi,official_id,abstract,abstract_url,abstract_status。对核实的新增或更正荣誉论文提供原始公开摘要或摘要入口。查无公开文本时留空并记录状态，保持论文身份可核验。 |

## 本地接收底表快照及官方入口

四档数字顺序为 Award / Oral / Spotlight / Highlight。数字指本地已经匹配的证据条数，横线表示本轮未登记该档位，需根据会议口径判断。入口只是起点，完整名单和总数需要重新对账。

| 届次 | 本地接收底表 | 本地已核档位数量 | 接收底表或官方入口 |
| --- | ---: | --- | --- |
| CVPR 2021 | 1661 | 0 / 0 / — / — | <https://openaccess.thecvf.com/CVPR2021?day=all> |
| CVPR 2022 | 2077 | 0 / 0 / — / — | <https://openaccess.thecvf.com/CVPR2022?day=all> |
| CVPR 2023 | 2368 | 5 / 0 / — / 223 | <https://cvpr.thecvf.com/virtual/2023/calendar?filter_events=Oral> |
| CVPR 2024 | 2723 | 0 / 90 / — / 324 | <https://cvpr.thecvf.com/virtual/2024/calendar?filter_events=Oral> · <https://openaccess.thecvf.com/CVPR2024?day=all> |
| CVPR 2025 | 2880 | 7 / 95 / — / 388 | <https://cvpr.thecvf.com/virtual/2025/calendar?filter_events=Oral> · <https://openaccess.thecvf.com/CVPR2025?day=all> |
| CVPR 2026 | 5070 | 0 / 141 / — / 575 | <https://openaccess.thecvf.com/CVPR2026?day=all> · <https://cvpr.thecvf.com/virtual/2026/calendar?filter_events=Oral> |
| ICCV 2021 | 1612 | 0 / 0 / — / — | <https://openaccess.thecvf.com/ICCV2021?day=all> |
| ICCV 2023 | 2161 | 0 / 152 / — / — | <https://openaccess.thecvf.com/ICCV2023?day=all> |
| ICCV 2025 | 2749 | 0 / 64 / — / 263 | <https://iccv.thecvf.com/virtual/2025/calendar?filter_events=Oral> · <https://iccv.thecvf.com/virtual/2025/calendar?filter_events=Oral&amp;filter_rooms=> |
| ECCV 2022 | 1645 | 0 / 0 / 0 / 0 | 按当届官方入口核实 |
| ECCV 2024 | 2388 | 15 / 200 / 0 / 0 | <https://eccv.ecva.net/virtual/2024/papers.html> |
| ECCV 2026 | 2834 | 3 / 28 / 134 / 0 | <https://eccv.ecva.net/virtual/2026/papers.html> |
| NeurIPS 2021 | 2508 | 8 / 55 / 260 / — | <https://proceedings.neurips.cc/paper_files/paper/2021> |
| NeurIPS 2022 | 2834 | 15 / 0 / 0 / — | <https://proceedings.neurips.cc/paper_files/paper/2022> |
| NeurIPS 2023 | 3587 | 6 / 75 / 0 / — | <https://neurips.cc/virtual/2023/papers.html> |
| NeurIPS 2024 | 4562 | 5 / 72 / 382 / — | <https://neurips.cc/virtual/2024/papers.html> · <https://proceedings.neurips.cc/paper_files/paper/2024> |
| NeurIPS 2025 | 5858 | 7 / 87 / 741 / — | <https://neurips.cc/virtual/2025/papers.html> · <https://neurips.cc/virtual/2025/loc/mexico-city/papers.html> |
| NeurIPS 2026 | 9726 | 9 / 108 / 278 / — | <https://neurips.cc/virtual/2026/loc/sydney/papers.html> |
| ICLR 2021 | 861 | 0 / 53 / 113 / — | <https://iclr.cc/virtual/2021/papers.html> |
| ICLR 2022 | 1095 | 10 / 54 / 174 / — | 按当届官方入口核实 |
| ICLR 2023 | 1585 | 9 / 91 / 280 / — | <https://iclr.cc/virtual/2023/papers.html> |
| ICLR 2024 | 2296 | 16 / 86 / 0 / — | <https://iclr.cc/virtual/2024/papers.html> |
| ICLR 2025 | 3834 | 5 / 209 / 0 / — | <https://iclr.cc/virtual/2025/papers.html> |
| ICLR 2026 | 5487 | 0 / 223 / 0 / — | <https://iclr.cc/virtual/2026/papers.html> |
| ICML 2021 | 1189 | 5 / 165 / 1013 / — | <https://icml.cc/virtual/2021/papers.html> · <https://proceedings.mlr.press/v139/> |
| ICML 2022 | 1236 | 15 / 117 / 1112 / — | <https://icml.cc/virtual/2022/papers.html> · <https://proceedings.mlr.press/v162/> |
| ICML 2023 | 1868 | 4 / 155 / 0 / — | <https://proceedings.mlr.press/v202/> · <https://icml.cc/virtual/2023/papers.html?filter=titles> |
| ICML 2024 | 2639 | 10 / 144 / 0 / — | <https://proceedings.mlr.press/v235/> · <https://icml.cc/virtual/2024/papers.html> |
| ICML 2025 | 3359 | 6 / 119 / 0 / — | <https://icml.cc/virtual/2025/papers.html> · <https://proceedings.mlr.press/v267/> |
| ICML 2026 | 6673 | 7 / 168 / 574 / — | <https://icml.cc/virtual/2026/papers.html> |
| AAAI 2021 | 1695 | 11 / 0 / — / — | <https://ojs.aaai.org/index.php/AAAI/issue/view/389> · <https://ojs.aaai.org/index.php/AAAI/issue/view/399> |
| AAAI 2022 | 1370 | 12 / 0 / — / — | <https://ojs.aaai.org/index.php/AAAI/issue/view/514> · <https://ojs.aaai.org/index.php/AAAI/issue/view/509> |
| AAAI 2023 | 2023 | 14 / 0 / — / — | <https://ojs.aaai.org/index.php/AAAI/issue/view/557> · <https://ojs.aaai.org/index.php/AAAI/issue/view/556> |
| AAAI 2024 | 2864 | 6 / 0 / — / — | <https://ojs.aaai.org/index.php/AAAI/issue/view/578> · <https://ojs.aaai.org/index.php/AAAI/issue/view/593> |
| AAAI 2025 | 3487 | 4 / 0 / — / — | <https://ojs.aaai.org/index.php/AAAI/issue/view/639> · <https://ojs.aaai.org/index.php/AAAI/issue/view/640> |
| AAAI 2026 | 4141 | 8 / 0 / — / — | <https://ojs.aaai.org/index.php/AAAI/issue/view/726> · <https://ojs.aaai.org/index.php/AAAI/issue/view/722> |
| IJCAI 2021 | 722 | 3 / 0 / — / — | 按当届官方入口核实 |
| IJCAI 2022 | 863 | 3 / 0 / — / — | <https://www.ijcai.org/proceedings/2022/> |
| IJCAI 2023 | 851 | 0 / 0 / — / — | <https://www.ijcai.org/proceedings/2023/> |
| IJCAI 2024 | 1048 | 0 / 0 / — / — | <https://www.ijcai.org/proceedings/2024/> |
| IJCAI 2025 | 1279 | 0 / 0 / — / — | <https://www.ijcai.org/proceedings/2025/> |
| IJCAI 2026 | 974 | 0 / 0 / — / — | <https://www.ijcai.org/proceedings/2026/> · <https://2026.ijcai.org/accepted-papers/> |
| ACM-MM 2021 | 678 | 0 / 0 / — / — | <https://api.crossref.org/works/10.1145/3474085> |
| ACM-MM 2022 | 829 | 0 / 0 / — / — | <https://api.crossref.org/works/10.1145/3503161> |
| ACM-MM 2023 | 1005 | 3 / 0 / — / — | <https://api.crossref.org/works/10.1145/3581783.3611724> · <https://www.acmmm2023.org/list-of-accepted-papers-to-the-main-track/> |
| ACM-MM 2024 | 1260 | 0 / 0 / — / — | <https://api.crossref.org/works/10.1145/3664647> |
| ACM-MM 2025 | 1657 | 16 / 0 / — / — | <https://acmmm2025.org/accepted-regular-papers/> · <https://api.crossref.org/works/10.1145/3746027> |
| ACM-MM 2026 | 1915 | 0 / 0 / — / — | <https://api.crossref.org/works/10.1145/3767308> |
| MICCAI 2021 | 196 | 1 / 0 / — / — | <https://link.springer.com/book/10.1007/978-3-030-87202-1?page=4> · <https://link.springer.com/book/10.1007/978-3-030-87231-1> |
| MICCAI 2022 | 575 | 5 / 0 / — / — | <https://link.springer.com/book/10.1007/978-3-031-16437-8?page=2> · <https://link.springer.com/book/10.1007/978-3-031-16449-1?page=3> |
| MICCAI 2023 | 733 | 5 / 0 / — / — | <https://link.springer.com/book/10.1007/978-3-031-43999-5?page=4> · <https://link.springer.com/book/10.1007/978-3-031-43907-0> |
| MICCAI 2024 | 856 | 8 / 0 / — / — | <https://papers.miccai.org/miccai-2024/> |
| MICCAI 2025 | 1027 | 7 / 0 / — / — | <https://papers.miccai.org/miccai-2025/> |
| MICCAI 2026 | 1165 | 7 / 0 / — / — | <https://papers.miccai.org/miccai-2026/> |

## 优先补证的档位

本表标注本地遇到的阻塞和已知线索。请打开实际名单、页码或节目场次后判断完整性。

| 届次 | 档位 | 本地状态 | 优先核对的官方证据或候选入口 |
| --- | --- | --- | --- |
| CVPR 2021 | Award | 原入口本地请求失败 | <https://cvpr.thecvf.com/virtual/2021/awards_detail> |
| CVPR 2021 | Oral | 原入口本地请求失败 | <https://cvpr.thecvf.com/virtual/2021/events/oral> · <https://cvpr.thecvf.com/virtual/2021/calendar?filter_events=Oral> · <https://cvpr.thecvf.com/Conferences/2021> |
| CVPR 2022 | Award | 原入口本地请求失败 | <https://cvpr.thecvf.com/virtual/2022/awards_detail> |
| CVPR 2022 | Oral | 原入口本地请求失败 | <https://cvpr.thecvf.com/virtual/2022/events/oral> · <https://cvpr.thecvf.com/virtual/2022/calendar?filter_events=Oral> · <https://cvpr.thecvf.com/Conferences/2022> |
| CVPR 2023 | Oral | 入口可读，尚无可核实名录 | <https://cvpr.thecvf.com/virtual/2023/events/oral> · <https://cvpr.thecvf.com/virtual/2023/calendar?filter_events=Oral> · <https://cvpr.thecvf.com/Conferences/2023> |
| CVPR 2024 | Award | 入口可读，尚无可核实名录 | <https://cvpr.thecvf.com/virtual/2024/awards_detail> |
| CVPR 2026 | Award | 入口可读，尚无可核实名录 | <https://cvpr.thecvf.com/virtual/2026/awards_detail> · <https://cvpr.thecvf.com/virtual/2026/events/oral> · <https://cvpr.thecvf.com/virtual/2026/calendar?filter_events=Oral> |
| ICCV 2021 | Award | 原入口本地请求失败 | <https://iccv.thecvf.com/virtual/2021/awards_detail> |
| ICCV 2021 | Oral | 原入口本地请求失败 | <https://iccv.thecvf.com/virtual/2021/events/oral> · <https://iccv.thecvf.com/virtual/2021/calendar?filter_events=Oral> · <https://iccv.thecvf.com/Conferences/2021> |
| ICCV 2023 | Award | 原入口本地请求失败 | <https://iccv.thecvf.com/virtual/2023/awards_detail> |
| ICCV 2025 | Award | 入口可读，尚无可核实名录 | <https://iccv.thecvf.com/virtual/2025/awards_detail> · <https://iccv.thecvf.com/virtual/2025/reception/2975> |
| ECCV 2022 | Award | 原入口本地请求失败 | <https://eccv.ecva.net/virtual/2022/awards_detail> |
| ECCV 2022 | Oral | 入口可读，尚无可核实名录 | <https://eccv.ecva.net/virtual/2022/events/oral> · <https://eccv.ecva.net/Conferences/2022> · <https://eccv2022.ecva.net/> |
| NeurIPS 2022 | Oral | 入口可读，尚无可核实名录 | <https://neurips.cc/virtual/2022/events/oral> |
| NeurIPS 2022 | Spotlight | 暂未定位具体入口 | 查找当届官方名单 |
| NeurIPS 2023 | Spotlight | 暂未定位具体入口 | 查找当届官方名单 |
| NeurIPS 2025 | Spotlight | 官方名单存在，有待匹配项；2 条待匹配 | <https://neurips.cc/virtual/2025/loc/mexico-city/events/spotlights-2025> · <https://neurips.cc/virtual/2025/loc/san-diego/events/spotlights-2025> · <https://neurips.cc/virtual/2025/poster/115727> |
| NeurIPS 2026 | Oral | 已有官方匹配，仍对账总数；待核范围 atlanta | <https://neurips.cc/virtual/2026/events/oral> · <https://neurips.cc/virtual/2026/loc/paris/events/oral> · <https://neurips.cc/virtual/2026/loc/sydney/events/oral> |
| NeurIPS 2026 | Spotlight | 已有官方匹配，仍对账总数；待核范围 atlanta | <https://neurips.cc/virtual/2026/loc/paris/events/spotlights-2026> · <https://neurips.cc/virtual/2026/loc/sydney/events/spotlights-2026> |
| ICLR 2021 | Award | 入口可读，尚无可核实名录 | <https://iclr.cc/virtual/2021/awards_detail> |
| ICLR 2022 | Oral | 官方名单存在，有待匹配项；1 条待匹配 | <https://iclr.cc/virtual/2022/events/oral> |
| ICLR 2024 | Spotlight | 有待核线索 | <https://iclr.cc/virtual/2024/events/spotlight-posters> |
| ICLR 2025 | Award | 官方名单存在，有待匹配项；1 条待匹配 | <https://blog.iclr.cc/2025/04/22/announcing-the-outstanding-paper-awards-at-iclr-2025/> · <https://iclr.cc/virtual/2025/awards_detail> · <https://iclr.cc/virtual/2025/poster/31327> |
| ICLR 2025 | Oral | 官方名单存在，有待匹配项；3 条待匹配 | <https://iclr.cc/virtual/2025/events/oral> |
| ICLR 2025 | Spotlight | 暂未定位具体入口 | 查找当届官方名单 |
| ICLR 2026 | Award | 入口可读，尚无可核实名录 | <https://iclr.cc/virtual/2026/awards_detail> · <https://blog.iclr.cc/2026/04/23/announcing-the-iclr-2026-outstanding-papers/> |
| ICLR 2026 | Spotlight | 有待核线索 | <https://iclr.cc/virtual/2026/poster/10008609> |
| ICML 2023 | Spotlight | 暂未定位具体入口 | 查找当届官方名单 |
| ICML 2024 | Spotlight | 有待核线索 | <https://icml.cc/virtual/2024/events/2024SpotlightPosters> |
| ICML 2025 | Spotlight | 有待核线索 | <https://icml.cc/virtual/2025/events/2025SpotlightPosters> |
| AAAI 2021 | Award | 官方名单存在，有待匹配项；1 条待匹配 | <https://aaai.org/about-aaai/aaai-awards/aaai-conference-paper-awards-and-recognition/> |
| AAAI 2024 | Award | 官方名单存在，有待匹配项；1 条待匹配 | <https://aaai.org/about-aaai/aaai-awards/aaai-conference-paper-awards-and-recognition/> · <https://aaai.org/about-aaai/aaai-awards/> · <https://aaai.org/about-aaai/aaai-awards/aaai-isef-awards/> |
| AAAI 2025 | Award | 官方名单存在，有待匹配项；2 条待匹配 | <https://aaai.org/about-aaai/aaai-awards/aaai-conference-paper-awards-and-recognition/> · <https://aaai.org/about-aaai/aaai-awards/> · <https://aaai.org/about-aaai/aaai-awards/aaai-isef-awards/> |
| IJCAI 2021 | Award | 官方名单存在，有待匹配项；1 条待匹配 | <https://ijcai-21.org/distinguished-papers/index.html> · <https://ijcai.org/awards/> · <https://ijcai-21.org/program-scbp/index.html> |
| IJCAI 2023 | Award | 入口可读，尚无可核实名录 | <https://ijcai.org/awards/> |
| IJCAI 2024 | Award | 入口可读，尚无可核实名录 | <https://ijcai.org/awards/> |
| IJCAI 2025 | Award | 入口可读，尚无可核实名录 | <https://ijcai.org/awards/> · <https://2025.ijcai.org/montreal-sister-conferences-track-accepted-papers/> · <https://2025.ijcai.org/guangzhou-sister-conferences-track-accepted-papers/> |
| IJCAI 2026 | Award | 入口可读，尚无可核实名录 | <https://ijcai.org/awards/> · <https://2026.ijcai.org/awards/> · <https://2026.ijcai.org/call-for-nominations-ijcai-2026-awards/> |
| ACM-MM 2021 | Award | 暂未定位具体入口 | 查找当届官方名单 |
| ACM-MM 2021 | Oral | 入口可读，尚无可核实名录 | <https://2021.acmmm.org/> · <https://www.acmmm2021.org/> |
| ACM-MM 2022 | Award | 暂未定位具体入口 | 查找当届官方名单 |
| ACM-MM 2022 | Oral | 原入口本地请求失败 | <https://2022.acmmm.org/> · <https://www.acmmm2022.org/> |
| ACM-MM 2023 | Oral | 入口可读，尚无可核实名录 | <https://www.acmmm2023.org/> · <https://2023.acmmm.org/> |
| ACM-MM 2024 | Award | 暂未定位具体入口 | 查找当届官方名单 |
| ACM-MM 2024 | Oral | 入口可读，尚无可核实名录 | <https://2024.acmmm.org/> · <https://www.acmmm2024.org/> |
| ACM-MM 2025 | Award | 官方名单存在，有待匹配项；1 条待匹配 | <https://acmmm2025.org/awards/> |
| ACM-MM 2025 | Oral | 入口可读，尚无可核实名录 | <https://acmmm2025.org/> |
| ACM-MM 2026 | Award | 暂未定位具体入口 | 查找当届官方名单 |
| ACM-MM 2026 | Oral | 入口可读，尚无可核实名录 | <https://2026.acmmm.org/> · <https://www.acmmm2026.org/> |
| MICCAI 2021 | Award | 官方名单存在，有待匹配项；4 条待匹配 | <https://miccai.org/conference-awards/best-paper-award-and-young-scientist-award/> · <https://miccai2021.org/en/AWARDS.html> |
| MICCAI 2021 | Oral | 入口可读，尚无可核实名录 | <https://miccai2021.org/en/> · <https://miccai2021.org/en/DETAILED-PROGRAM.html> |
| MICCAI 2022 | Oral | 入口可读，尚无可核实名录 | <https://conferences.miccai.org/2022/en/> · <https://conferences.miccai.org/2022/en/DETAILED-PROGRAM.html> |
| MICCAI 2023 | Award | 官方名单存在，有待匹配项；3 条待匹配 | <https://miccai.org/conference-awards/best-paper-award-and-young-scientist-award/> · <https://conferences.miccai.org/2023/en/AWARDS.html> · <https://conferences.miccai.org/2023/en/NIH-AWARDS.html> |
| MICCAI 2023 | Oral | 入口可读，尚无可核实名录 | <https://conferences.miccai.org/2023/en/> · <https://conferences.miccai.org/2023/en/DETAILED-PROGRAM.html> |
| MICCAI 2024 | Oral | 原入口本地请求失败 | <https://conferences.miccai.org/2024/en/> · <https://conferences.miccai.org/2024/en/DETAILED-PROGRAM.html> |
| MICCAI 2025 | Award | 官方名单存在，有待匹配项；1 条待匹配 | <https://conferences.miccai.org/2025/en/BEST-PAPER-AWARDS.html> · <https://miccai.org/conference-awards/best-paper-award-and-young-scientist-award/> · <https://conferences.miccai.org/2025/en/AWARDS.html> |
| MICCAI 2025 | Oral | 原入口本地请求失败 | <https://conferences.miccai.org/2025/en/> · <https://conferences.miccai.org/2025/en/DETAILED-PROGRAM.html> |
| MICCAI 2026 | Award | 官方名单存在，有待匹配项；2 条待匹配 | <https://miccai.org/conference-awards/best-paper-award-and-young-scientist-award/> · <https://conferences.miccai.org/2026/en/AWARDS.html> · <https://conferences.miccai.org/2026/en/MICCAI-2026-OUTSTANDING-AREA-CHAIRS-AWARDS.html> |
| MICCAI 2026 | Oral | 入口可读，尚无可核实名录 | <https://conferences.miccai.org/2026/en/> · <https://conferences.miccai.org/2026/en/DETAILED-PROGRAM.html> |

### 官方日程文件线索

使用日程的具体场次或页码作为证据，确认哪些是主会论文报告。
- 官方页面 <https://conferences.miccai.org/2026/en/PROGRAM.html> 指向 <https://conferences.miccai.org/2026/files/downloads/MICCAI2026-Main-Conference-Oral-and-Poster-Program.pdf>。
- 官方页面 <https://conferences.miccai.org/2022/en/DETAILED-PROGRAM.html> 指向 <https://conferences.miccai.org/2022/files/downloads/MICCAI2022-Detailed-Program-new.pdf>。
- 官方页面 <https://conferences.miccai.org/2023/en/> 指向 <https://conferences.miccai.org/2023/files/downloads/MICCAI2023-Main-Conference-Oral-and-Poster-Program.pdf>。
- 官方页面 <https://www.acmmm2023.org/program/> 指向 <https://www.acmmm2023.org/wp-content/uploads/2023/10/ACM-MULTIMEDIA23-Teaser_M1-M2_OCT_30_2023.pdf>。
- 官方页面 <https://www.acmmm2023.org/program/> 指向 <https://www.acmmm2023.org/wp-content/uploads/2023/10/ACM-MULTIMEDIA23-Teaser_T1-T2_OCT_31_2023.pdf>。
- 官方页面 <https://www.acmmm2023.org/program/> 指向 <https://www.acmmm2023.org/wp-content/uploads/2023/10/ACM-MULTIMEDIA23-Teaser_W1-W2_NOV_1_2023.pdf>。
- 官方页面 <https://www.acmmm2023.org/program/> 指向 <https://www.acmmm2023.org/wp-content/uploads/2023/10/program_DSymp.pdf>。
- 官方页面 <https://conferences.miccai.org/2024/en/PROGRAM.html> 指向 <https://conferences.miccai.org/2024/files/downloads/MICCAI2024-Detailed-Oral-and-Poster-Program.pdf>。
- 官方页面 <https://eccv2022.ecva.net/program/> 指向 <https://eccv2022.ecva.net/files/2022/10/ECCV22-Awards.pdf>。

## 尚未对齐的候选标题

这是需要核对的候选记录。重复候选可合并核对，但各个官方档位要分别确认。

| 届次 | 候选档位 | 待核标题 | 官方线索 |
| --- | --- | --- | --- |
| ICLR 2025 | oral | Classic but Everlasting: Traditional Gradient-Based Algorithms Converges Fast Even in Time-Varying Multi-Player Games | <https://iclr.cc/virtual/2025/events/oral> · <https://iclr.cc/virtual/2025/oral/31756> |
| ICLR 2025 | oral | SymmetricDiffusers: Learning Discrete Diffusion Models over Finite Symmetric Groups | <https://iclr.cc/virtual/2025/events/oral> · <https://iclr.cc/virtual/2025/oral/31893> |
| ICLR 2025 | oral | AlphaEdit: Null-Space Constrained Model Editing for Language Models | <https://iclr.cc/virtual/2025/events/oral> · <https://iclr.cc/virtual/2025/oral/31875> |
| ACM-MM 2025 | award | Open-Vocabulary 3D Afordance Understanding via Functional Text Enhancement and Multilevel Representation Alignment | <https://acmmm2025.org/awards/> |
| ICLR 2022 | oral | Natural Language Descriptions of Deep Features | <https://iclr.cc/virtual/2022/events/oral> · <https://iclr.cc/virtual/2022/oral/5989> |
| IJCAI 2021 | award | Actively Learning Concepts and Conjunctive Queries under ELdr-Ontologies | <https://ijcai-21.org/distinguished-papers/index.html> |
| MICCAI 2025 | award | Multifrequency Neural Network-Based Wave Inversion | <https://conferences.miccai.org/2025/en/BEST-PAPER-AWARDS.html> |
| AAAI 2025 | award | Multi-Modal Hand-to-Mouth Gesture Recognition in Activity-Oriented RGB-Thermal Footage | <https://aaai.org/about-aaai/aaai-awards/aaai-conference-paper-awards-and-recognition/> |
| AAAI 2025 | award | Understanding Unique Behavioral Patterns through Multimodal Analysis of Eye-Hand Coordination in Autistic Children | <https://aaai.org/about-aaai/aaai-awards/aaai-conference-paper-awards-and-recognition/> |
| AAAI 2024 | award | Is My Prediction Arbitrary? The Confounding Effects of Variance in Fair Classification Benchmarks | <https://aaai.org/about-aaai/aaai-awards/aaai-conference-paper-awards-and-recognition/> |
| AAAI 2021 | award | IQ – Incremental Learning for Solving QSAT | <https://aaai.org/about-aaai/aaai-awards/aaai-conference-paper-awards-and-recognition/> |
| MICCAI 2025 | award | Multifrequency Neural Network-Based Wave Inversion | <https://miccai.org/conference-awards/best-paper-award-and-young-scientist-award/> |
| MICCAI 2023 | award | MI-SegNet: Mutual Information-Based US Segmentation for Unseen Domains Generalization | <https://miccai.org/conference-awards/best-paper-award-and-young-scientist-award/> |
| MICCAI 2023 | award | Ark: Accruing and Reusing Knowledge for Superior and Robust Performance | <https://miccai.org/conference-awards/best-paper-award-and-young-scientist-award/> |
| MICCAI 2026 | award | CardiacPULSE<i style= | <https://miccai.org/conference-awards/best-paper-award-and-young-scientist-award/> |
| MICCAI 2026 | award | >: Frequency-Aware Self-Supervised Cardiac Phase Detection in Echocardiography | <https://miccai.org/conference-awards/best-paper-award-and-young-scientist-award/> |
| MICCAI 2023 | award | Semantic Segmentation of Surgical Hyperspectral Images under Geometrical Domain Shifts | <https://miccai.org/conference-awards/best-paper-award-and-young-scientist-award/> |
| MICCAI 2021 | award | Detecting when pre-trained nnU-Net models fail silently for Covid-19 lung lesion segmentation. | <https://miccai.org/conference-awards/best-paper-award-and-young-scientist-award/> |
| MICCAI 2021 | award | Recursive Light Propagation Network for 3-D Virtual Refocusing. | <https://miccai.org/conference-awards/best-paper-award-and-young-scientist-award/> |
| MICCAI 2021 | award | Synthesis of Brain Activation Maps from Free-form Text Query. | <https://miccai.org/conference-awards/best-paper-award-and-young-scientist-award/> |
| MICCAI 2021 | award | -arm positioning for spinal standard projections in different intra-operative settings. | <https://miccai.org/conference-awards/best-paper-award-and-young-scientist-award/> |
| ICLR 2025 | award | AlphaEdit: Null-Space Constrained Model Editing for Language Models. | <https://blog.iclr.cc/2025/04/22/announcing-the-outstanding-paper-awards-at-iclr-2025/> · <https://openreview.net/forum?id=HvSytvg3Jh> |
| NeurIPS 2025 | spotlight | LaViDa: A Large Diffusion Language Model for Multimodal Understanding | <https://neurips.cc/virtual/2025/loc/san-diego/events/spotlights-2025> · <https://neurips.cc/virtual/2025/poster/119782> |
| NeurIPS 2025 | spotlight | Variational Transdimensional Inference | <https://neurips.cc/virtual/2025/loc/san-diego/events/spotlights-2025> · <https://neurips.cc/virtual/2025/poster/118604> |

请在结束时报告实际完成的届次、档位、各成品行数和仍未闭合的缺口。保留缺口及试过的官方出处，交给研究团队决定。
