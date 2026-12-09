# 阶段三进度：开放全文

入选 298 篇，已下载 168 篇。

| 会议 | 状态 | 篇数 |
|---|---|---|
| CHI | FAILED | 3 |
| CHI | NO_OA_FULLTEXT | 29 |
| CHI | downloaded | 13 |
| CHI PLAY | FAILED | 3 |
| CHI PLAY | NO_OA_FULLTEXT | 28 |
| CHI PLAY | downloaded | 13 |
| DiGRA | downloaded | 46 |
| FDG | FAILED | 5 |
| FDG | NO_OA_FULLTEXT | 38 |
| FDG | downloaded | 17 |
| IEEE ToG | FAILED | 4 |
| IEEE ToG | NO_OA_FULLTEXT | 14 |
| IEEE ToG | downloaded | 28 |
| ISEA | downloaded | 44 |
| UIST | NO_OA_FULLTEXT | 6 |
| UIST | downloaded | 7 |

ACM DL 的 PDF 地址试过一次，返回 403，之后没有再请求。只指向 ACM 或 IEEE Xplore 的论文标为 NO_OA_FULLTEXT。
Docker Desktop 已安装。下面两节分别是字体切分和随后的 GROBID 结果，以 GROBID 一节为准。

## 章节切分

再次请求 ACM DL 的 PDF，仍返回 403（Cloudflare），没有继续下载，也没有绕过。这一轮用已下载的全文继续。

已切分 168 篇，输出在 `data/sections/`。切分方式是 pymupdf 的字体和加粗，不是 GROBID。有 0 篇没有抽出正文。

| 标准段 | 命中的章节数 |
|---|---|
| abstract | 76 |
| introduction | 113 |
| background_or_related_work | 66 |
| method | 89 |
| system_or_design | 102 |
| results_or_findings | 130 |
| framework | 49 |
| discussion | 70 |
| implications | 12 |
| limitations | 30 |
| future_work | 32 |
| conclusion | 92 |
| other | 1617 |

装上 Docker 之后用 GROBID 重跑，替换这些文件。

## GROBID

Docker Desktop 已安装，GROBID 0.8.2 在本机 8070 端口。成功解析 162 篇，失败 6 篇（失败的仍保留字体切分）。TEI 在 `data/tei/`。

| 标准段 | 命中的章节数 |
|---|---|
| abstract | 155 |
| introduction | 230 |
| background_or_related_work | 275 |
| method | 297 |
| system_or_design | 212 |
| results_or_findings | 564 |
| framework | 97 |
| discussion | 201 |
| implications | 21 |
| limitations | 48 |
| future_work | 54 |
| conclusion | 141 |
| other | 1123 |
