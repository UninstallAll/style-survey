"""由 data/corpus_all.csv 生成 reports/stage1_report.md。报告里的数字全部由本脚本计算。"""

from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT  # noqa: E402

NOTES = """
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
"""


def table(frame: pd.DataFrame) -> str:
    frame = frame.reset_index()
    header = "| " + " | ".join(str(c) for c in frame.columns) + " |"
    rule = "|" + "---|" * len(frame.columns)
    body = ["| " + " | ".join(str(v) for v in row) + " |" for row in frame.itertuples(index=False)]
    return "\n".join([header, rule, *body])


def main() -> None:
    corpus = pd.read_csv(ROOT / "data" / "corpus_all.csv")
    counts = pd.crosstab([corpus.venue, corpus.year], corpus.status, margins=True, margins_name="合计")
    included = corpus[corpus.status == "included"]
    coverage = pd.DataFrame({
        "收录": included.groupby("venue").size(),
        "摘要 MISSING": included[included.abstract == "MISSING"].groupby("venue").size(),
        "有开放链接": included[included.oa_url.notna()].groupby("venue").size(),
    }).fillna(0).astype(int)
    unsure = corpus[corpus.status == "TYPE_UNSURE"].groupby(["venue", "exclude_reason"]).size().rename("篇数")
    judged = corpus[corpus.game_related.isin(["yes", "no"])]
    game = pd.crosstab(judged.venue, judged.game_related, margins=True, margins_name="合计") if len(judged) else None

    report = "\n\n".join([
        "# 阶段一检查点报告：论文清单",
        f"`data/corpus_all.csv` 共 {len(corpus)} 条，收录 {len(included)} 篇，"
        f"TYPE_UNSURE {int((corpus.status == 'TYPE_UNSURE').sum())} 篇，排除 {int((corpus.status == 'excluded').sum())} 篇。",
        "## 各会议各年份数量\n\n" + table(counts),
        "## 收录论文的摘要与开放链接覆盖\n\n" + table(coverage),
        "## TYPE_UNSURE 明细（需人工判定）\n\n" + table(unsure.to_frame()),
        "## CHI / UIST 游戏相关筛选\n\n" + (table(game) if game is not None else "尚未运行。"),
        NOTES.strip(),
    ])
    out = ROOT / "reports" / "stage1_report.md"
    out.write_text(report + "\n", encoding="utf-8")
    print(f"-> {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
