"""阶段三：下载入选论文的开放全文。

    .venv/bin/python scripts/stage3_fetch.py

ACM DL 试过一次返回 403，这个域名不再请求。IEEE Xplore 不下载。
arXiv 按 robots.txt 间隔 15 秒。已下载的 PDF 会跳过。
"""

from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

import pymupdf
import requests

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, polite_get  # noqa: E402

SELECTED = ROOT / "data" / "corpus_selected.csv"
PDF_DIR = ROOT / "data" / "pdf" / "selected"
MANIFEST = ROOT / "data" / "raw" / "fulltext_manifest.csv"
RAW = ROOT / "data" / "raw"
BLOCKED_HOSTS = {"dl.acm.org", "ieeexplore.ieee.org"}
FIELDS = ["paper_id", "venue", "status", "path", "source_url", "note"]


def safe_name(paper_id: str) -> str:
    return re.sub(r"[^A-Za-z0-9_.-]", "_", paper_id) + ".pdf"


def load_openalex() -> dict:
    works = {}
    for path in RAW.glob("openalex_*.json"):
        if "progress" in path.name:
            continue
        for work in json.loads(path.read_text(encoding="utf-8")):
            works[work["id"].rsplit("/", 1)[-1]] = work
    return works


def candidates(row: dict, work: dict | None) -> list[str]:
    urls = []
    if row.get("arxiv_id"):
        urls.append(f"https://arxiv.org/pdf/{row['arxiv_id']}")
    locations = []
    if work:
        locations.append(work.get("best_oa_location") or {})
        locations.extend(work.get("locations") or [])
    for location in locations:
        for key in ("pdf_url", "landing_page_url"):
            if location.get(key):
                urls.append(location[key])
    if row.get("oa_url"):
        urls.append(row["oa_url"])
    cleaned = []
    for url in urls:
        match = re.search(r"arxiv\.org/(?:abs|pdf|html)/(\d{4}\.\d{4,5})", url)
        if match:
            url = f"https://arxiv.org/pdf/{match.group(1)}"
        host = urlparse(url).netloc
        if host in BLOCKED_HOSTS or not host:
            continue
        if host in ("doi.org", "dx.doi.org") and any(part in url for part in ("/10.1145/", "/10.1109/")):
            continue
        if url not in cleaned:
            cleaned.append(url)
    return cleaned


def looks_pdf(response) -> bool:
    content = response.content
    return response.status_code == 200 and content[:4] == b"%PDF" and len(content) > 1000


def download(url: str, dest: Path) -> tuple[str, str]:
    try:
        response = polite_get(url, retries=2, timeout=(10, 25))
    except requests.RequestException as error:
        return "error", f"{url} ({error.__class__.__name__})"
    try:
        return _save_response(response, dest, url)
    finally:
        response.close()


def _save_response(response, dest: Path, url: str) -> tuple[str, str]:
    final = urlparse(response.url).netloc
    if final in BLOCKED_HOSTS:
        return "blocked", response.url
    if response.status_code == 403:
        return "http_403", response.url
    if looks_pdf(response):
        dest.write_bytes(response.content)
        return "downloaded", response.url
    if "html" in response.headers.get("content-type", "") and response.status_code == 200:
        links = re.findall(r'href="([^"]+\.pdf[^"]*)"', response.text, re.I)
        for link in links[:2]:
            if link.startswith("/"):
                link = f"{urlparse(url).scheme}://{urlparse(url).netloc}{link}"
            if urlparse(link).netloc in BLOCKED_HOSTS:
                continue
            try:
                follow = polite_get(link, retries=2, timeout=(10, 25))
            except requests.RequestException as error:
                return "error", f"{link} ({error.__class__.__name__})"
            try:
                if looks_pdf(follow):
                    dest.write_bytes(follow.content)
                    return "downloaded", follow.url
            finally:
                follow.close()
    return "not_pdf", response.url


def slice_isea(rows: list[dict], done: dict) -> None:
    docs = {}
    tocs = {}
    for row in rows:
        if row["venue"] != "ISEA" or row["paper_id"] in done:
            continue
        year_text, index_text = row["paper_id"].split(":")
        year = int(year_text.removeprefix("isea"))
        entry = tocs.setdefault(year, json.loads((RAW / f"isea_toc_{year}.json").read_text(encoding="utf-8")))[int(index_text) - 1]
        dest = PDF_DIR / safe_name(row["paper_id"])
        if not (0 < entry["pages"] <= 40):
            done[row["paper_id"]] = record(row, "NO_OA_FULLTEXT", "", "", "论文集目录的页码范围不可用")
            continue
        docs.setdefault(year, pymupdf.open(ROOT / "data" / "pdf" / "isea" / f"ISEA{year}_Proceedings.pdf"))
        out = pymupdf.open()
        out.insert_pdf(docs[year], from_page=entry["pdf_start"] - 1, to_page=entry["pdf_end"] - 1)
        out.save(dest)
        done[row["paper_id"]] = record(row, "downloaded", str(dest.relative_to(ROOT)), entry and row["oa_url"], f"从 ISEA {year} 论文集切出第 {entry['pdf_start']}–{entry['pdf_end']} 页")
        print(f"ISEA {row['paper_id']}", flush=True)


def digra_pdf_url(source_url: str) -> str:
    article = polite_get(source_url).text
    galleys = re.findall(r'href="(https://dl\.digra\.org/index\.php/dl/article/view/\d+/\d+)"', article)
    if not galleys:
        return ""
    galley = polite_get(galleys[0]).text
    downloads = re.findall(r'href="(https://dl\.digra\.org/index\.php/dl/article/download/[^"]+)"', galley)
    return downloads[0] if downloads else ""


def record(row: dict, status: str, path: str, source_url: str, note: str) -> dict:
    return {"paper_id": row["paper_id"], "venue": row["venue"], "status": status, "path": path, "source_url": source_url, "note": note}


def write_manifest(done: dict, order: list[str]) -> None:
    with MANIFEST.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        for paper_id in order:
            if paper_id in done:
                writer.writerow(done[paper_id])


def main() -> None:
    PDF_DIR.mkdir(parents=True, exist_ok=True)
    with SELECTED.open(encoding="utf-8") as handle:
        rows = [row for row in csv.DictReader(handle) if row["selected"] == "yes"]
    done = {}
    if MANIFEST.exists():
        for item in csv.DictReader(MANIFEST.open(encoding="utf-8")):
            if item["status"] == "downloaded" and (ROOT / item["path"]).exists():
                done[item["paper_id"]] = item
    order = [row["paper_id"] for row in rows]
    works = load_openalex()
    slice_isea(rows, done)
    write_manifest(done, order)

    for index, row in enumerate(rows, 1):
        if row["paper_id"] in done:
            continue
        dest = PDF_DIR / safe_name(row["paper_id"])
        if dest.exists() and dest.read_bytes()[:4] == b"%PDF":
            done[row["paper_id"]] = record(row, "downloaded", str(dest.relative_to(ROOT)), "", "已有文件")
            continue
        if row["venue"] == "DiGRA":
            try:
                urls = [digra_pdf_url(row["source_url"])]
            except requests.RequestException as error:
                urls = []
                done[row["paper_id"]] = record(row, "FAILED", "", row["source_url"], error.__class__.__name__)
                write_manifest(done, order)
                print(f"{index}/{len(rows)} DiGRA FAILED {row['paper_id']}", flush=True)
                continue
        else:
            urls = candidates(row, works.get(row["paper_id"]))
        urls = [url for url in urls if url][:4]
        status, source, note = "NO_OA_FULLTEXT", "", "没有可用的开放全文链接。ACM DL 返回过 403，不再请求；IEEE Xplore 不下载"
        for url in urls:
            outcome, final = download(url, dest)
            if outcome == "downloaded":
                status, source, note = "downloaded", final, ""
                break
            if outcome == "http_403":
                status, source, note = "FAILED", final, f"403，已停止该链接：{final}"
                break
            note = f"链接未返回 PDF：{final}"
            source = final
        done[row["paper_id"]] = record(row, status, str(dest.relative_to(ROOT)) if status == "downloaded" else "", source, note)
        write_manifest(done, order)
        print(f"{index}/{len(rows)} {row['venue']} {status} {row['paper_id']}", flush=True)

    counts: dict[tuple, int] = {}
    for item in done.values():
        counts[(item["venue"], item["status"])] = counts.get((item["venue"], item["status"]), 0) + 1
    lines = ["# 阶段三进度：开放全文", "", f"入选 {len(rows)} 篇，已下载 {sum(1 for item in done.values() if item['status'] == 'downloaded')} 篇。", "",
             "| 会议 | 状态 | 篇数 |", "|---|---|---|"]
    for (venue, status), count in sorted(counts.items()):
        lines.append(f"| {venue} | {status} | {count} |")
    lines += ["", "ACM DL 的 PDF 地址试过一次，返回 403，之后没有再请求。只指向 ACM 或 IEEE Xplore 的论文标为 NO_OA_FULLTEXT。",
              "GROBID 还没跑：本机没有 Docker，也没有可用的 Java。PDF 下载完成后，装上 Docker Desktop 再解析成 TEI。"]
    (ROOT / "reports" / "stage3_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("report written", flush=True)


if __name__ == "__main__":
    main()
