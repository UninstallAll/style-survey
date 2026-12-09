# 阶段一检查点报告：论文清单

`data/corpus_all.csv` 共 6321 条，收录 1251 篇，TYPE_UNSURE 21 篇，排除 5049 篇。

## 各会议各年份数量

| venue | year | TYPE_UNSURE | excluded | included | 合计 |
|---|---|---|---|---|---|
| CHI | 2024 | 0 | 988 | 69 | 1057 |
| CHI | 2025 | 0 | 1169 | 79 | 1248 |
| CHI | 2026 | 0 | 1593 | 109 | 1702 |
| CHI PLAY | 2024 | 0 | 0 | 64 | 64 |
| CHI PLAY | 2025 | 0 | 0 | 39 | 39 |
| CHI PLAY | 2026 | 0 | 0 | 81 | 81 |
| DiGRA | 2024 | 0 | 0 | 37 | 37 |
| DiGRA | 2025 | 0 | 0 | 73 | 73 |
| DiGRA | 2026 | 0 | 0 | 69 | 69 |
| FDG | 2024 | 5 | 28 | 44 | 77 |
| FDG | 2025 | 10 | 19 | 48 | 77 |
| FDG | 2026 | 6 | 51 | 66 | 123 |
| IEEE ToG | 2024 | 0 | 14 | 75 | 89 |
| IEEE ToG | 2025 | 0 | 12 | 71 | 83 |
| IEEE ToG | 2026 | 0 | 10 | 70 | 80 |
| ISEA | 2024 | 0 | 218 | 107 | 325 |
| ISEA | 2025 | 0 | 114 | 131 | 245 |
| UIST | 2024 | 0 | 253 | 7 | 260 |
| UIST | 2025 | 0 | 119 | 5 | 124 |
| UIST | 2026 | 0 | 461 | 7 | 468 |
| 合计 |  | 21 | 5049 | 1251 | 6321 |

## 收录论文的摘要与开放链接覆盖

| venue | 收录 | 摘要 MISSING | 有开放链接 |
|---|---|---|---|
| CHI | 257 | 8 | 226 |
| CHI PLAY | 184 | 1 | 168 |
| DiGRA | 179 | 17 | 0 |
| FDG | 158 | 12 | 148 |
| IEEE ToG | 216 | 7 | 98 |
| ISEA | 238 | 43 | 238 |
| UIST | 19 | 0 | 17 |

## TYPE_UNSURE 明细（需人工判定）

| venue | exclude_reason | 篇数 |
|---|---|---|
| FDG | 6 页，介于短文和长文之间 | 7 |
| FDG | 7 页，介于短文和长文之间 | 14 |

## CHI / UIST 游戏相关筛选

| venue | no | yes | 合计 |
|---|---|---|---|
| CHI | 3750 | 257 | 4007 |
| UIST | 454 | 19 | 473 |
| 合计 | 4204 | 276 | 4480 |

## 数据来源与替代

| 会议 | 来源 | 长文判定 |
|---|---|---|
| CHI | OpenAlex `S4363607743` | 全部 ≥ 7 页，无短文类别，全部收录 |
| FDG | OpenAlex `S7407087621` | ≥ 8 页收录，≤ 5 页排除，6–7 页 TYPE_UNSURE |
| CHI PLAY | Crossref PACMHCI（ISSN 2573-0142）卷期 → OpenAlex 补摘要 | 期刊论文全部收录；Companion（会议源 `S4306417687`）不纳入 |
| UIST | OpenAlex `S7407087746` | ≥ 10 页收录，≤ 6 页排除（adjunct），7–9 页 TYPE_UNSURE |
| IEEE ToG | OpenAlex `S4210224842` | 类型为 article / review 的收录，paratext、editorial、letter 排除 |
| DiGRA | dl.digra.org OAI-PMH（`set=dl:PAP`） | 只收主会 "Proceedings of DiGRA {年}"；摘要集、区域分会（Nordic、Chinese、Central Asia、GachaCon、Gam(bl)ing）排除 |
| ISEA | ISEA Symposium Archives 的论文集 PDF 目录 | 目录分类为 Full Papers 的收录，其余排除 |

- 计划里的 DBLP 被 Anubis 反爬验证页拦截（dblp.org、dblp.uni-trier.de、dblp.dagstuhl.de 都一样），没有绕过，改用 OpenAlex 和 Crossref。
- DiGRA 在 OpenAlex 中没有 2024–2026 的记录。OAI 翻页时触发过一次 403，停下冷却后把间隔放宽到 10 秒，第二次完整抓完，没有再出现 403。
- ISEA 2024 年和 2025 年的长文 / 短文分类直接取自论文集目录（2024 年读 PDF 书签，2025 年按坐标对齐排版目录）。少数书签顺序错乱的条目页数置空。摘要是从每篇首页的 "Abstract" 段截取的，截不到的标为 MISSING。

## 已知不完整与待人工核对

- **CHI PLAY 期号是推断的**：2024 年是 vol 8 issue "CHI PLAY"；2025 年 vol 9 issue 6、2026 年 vol 10 issue 7 是按"游戏相关标题占比"推断的。OpenAlex 和 Crossref 的篇数一致，但 2025 年只有 39 篇，可能偏少，需要对照 ACM DL 目录页确认。
- **UIST 2025 可能不完整**：OpenAlex 里只有 124 条，长文 76 篇，明显少于 2024 年和 2026 年。
- **ISEA 2026 缺失**：档案站的 2026 页面还没有发布论文集，标为 MISSING，本轮不纳入。
- **获奖标注未完成**：`award` 列目前为空。计划要求"只从页面读取"，会在抽样之后只对入选论文逐篇核对，不批量爬取。
- **CHI / UIST 游戏相关筛选未完成**：`game_related` 列目前为空，需要 DeepSeek Flash 的 API key 和准确的模型名。
- **DiGRA 的 `oa_url` 为空**：OAI 记录里没有给出 PDF 下载链接，到阶段三再从文章页逐篇获取。
