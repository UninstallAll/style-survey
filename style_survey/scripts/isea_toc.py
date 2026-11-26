"""从 ISEA 论文集 PDF 解析目录：分类、标题、作者、起止页、首页摘要。

2024 版有 PDF 书签；2025 版只有排版目录，按纵坐标把页码、标题、作者三栏对齐。
输出 data/raw/isea_toc_{year}.json。
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import pymupdf

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT  # noqa: E402

PDF_DIR = ROOT / "data" / "pdf" / "isea"
RAW = ROOT / "data" / "raw"


def clean(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def first_page_abstract(doc: pymupdf.Document, index: int) -> str:
    text = "\n".join(doc[i].get_text() for i in range(index, min(index + 2, doc.page_count)))
    match = re.search(r"\bAbstract\b[\s.:—-]*(.+?)(?=\n\s*(?:Keywords?|Key ?words|Introduction|1\.?\s+Introduction)\b)", text, re.S | re.I)
    return clean(match.group(1)) if match else ""


def toc_2024() -> list[dict]:
    doc = pymupdf.open(PDF_DIR / "ISEA2024_Proceedings.pdf")
    toc = doc.get_toc()
    entries, section = [], ""
    for i, (level, title, page) in enumerate(toc):
        if level == 1:
            section = title
            continue
        next_page = next((p for _, _, p in toc[i + 1 :] if p > page), doc.page_count + 1)
        name, _, authors = title.partition(". By ")
        if not authors:
            name, _, authors = title.rpartition(". ")
        entries.append({
            "section": section, "title": clean(name), "authors": clean(authors).rstrip("."),
            "pdf_start": page, "pdf_end": next_page - 1, "pages": next_page - page,
            "abstract": first_page_abstract(doc, page - 1),
        })
    return entries


def toc_2025() -> list[dict]:
    doc = pymupdf.open(PDF_DIR / "ISEA2025_Proceedings.pdf")
    rows, section, started = [], "", False
    for index in range(4, 40):
        blocks = [b for b in doc[index].get_text("blocks") if 45 < b[1] < 760 and clean(b[4]) and "•" not in b[4]]
        numbers = [b for b in blocks if b[0] < 130 and re.fullmatch(r"\d+", clean(b[4]))]
        if not numbers:
            if started:
                break
            continue
        started = True
        number_x = sorted(b[0] for b in numbers)[len(numbers) // 2]
        page_rows = []
        headers = []
        for block in numbers:
            page_rows.append({"printed_start": int(clean(block[4])), "y": block[1], "title": [], "authors": []})
        for block in blocks:
            text = clean(block[4])
            if block in numbers or text == "Table of Contents":
                continue
            if block[0] < number_x + 15:
                headers.append((block[1], text))
                continue
            owners = [r for r in page_rows if r["y"] <= block[1] + 4]
            owner = max(owners, key=lambda r: r["y"]) if owners else (rows[-1] if rows else None)
            if owner is not None:
                owner["authors" if block[0] > number_x + 250 else "title"].append((block[1], text))
        for row in sorted(page_rows, key=lambda r: r["y"]):
            above = [h for h in headers if h[0] < row["y"]]
            if above:
                section = max(above)[1]
                headers = [h for h in headers if h[0] >= row["y"]]
            row["section"] = section
            rows.append(row)
    for row in rows:
        row["title"] = [text for _, text in sorted(row["title"])]
        row["authors"] = [text for _, text in sorted(row["authors"])]
    offset = 2
    entries = []
    for i, row in enumerate(rows):
        start = row["printed_start"] + offset
        end = (rows[i + 1]["printed_start"] + offset - 1) if i + 1 < len(rows) else doc.page_count
        entries.append({
            "section": row["section"], "title": clean(" ".join(row["title"])), "authors": clean(" ".join(row["authors"])),
            "pdf_start": start, "pdf_end": end, "pages": end - start + 1,
            "abstract": first_page_abstract(doc, start - 1),
        })
    return entries


def main() -> None:
    for year, parse in [(2024, toc_2024), (2025, toc_2025)]:
        entries = parse()
        (RAW / f"isea_toc_{year}.json").write_text(json.dumps(entries, ensure_ascii=False, indent=1), encoding="utf-8")
        sections: dict[str, int] = {}
        for entry in entries:
            sections[entry["section"]] = sections.get(entry["section"], 0) + 1
        print(year, len(entries), sections, "abstracts", sum(bool(e["abstract"]) for e in entries))


if __name__ == "__main__":
    main()
