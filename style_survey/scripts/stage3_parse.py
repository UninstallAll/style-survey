"""把已下载的 PDF 切成章节。GROBID 需要 Docker，这里用字体和加粗做临时切分。

    .venv/bin/python scripts/stage3_parse.py

输出 data/sections/{paper_id}.json，并更新 reports/stage3_report.md 的解析部分。
"""

from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

import pymupdf
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT  # noqa: E402

MANIFEST = ROOT / "data" / "raw" / "fulltext_manifest.csv"
OUT_DIR = ROOT / "data" / "sections"
MAP = yaml.safe_load((ROOT / "section_map.yaml").read_text(encoding="utf-8"))["sections"]
PATTERNS = sorted(
    ((name, phrase) for name, phrases in MAP.items() for phrase in phrases),
    key=lambda item: len(item[1]),
    reverse=True,
)
HEADING_WORDS = 16


def standard_section(title: str) -> str:
    cleaned = re.sub(r"^[\d.]+", "", title).strip().lower()
    for name, phrase in PATTERNS:
        if re.search(rf"\b{re.escape(phrase)}s?\b", cleaned):
            return name
    return "other"


def heading_level(title: str) -> int:
    match = re.match(r"^(\d+(?:\.\d+)*)", title.strip())
    if not match:
        return 1
    return match.group(1).count(".") + 1


def page_lines(page: pymupdf.Page) -> list[dict]:
    width = page.rect.width
    items = []
    for block in page.get_text("dict")["blocks"]:
        if block.get("type") != 0:
            continue
        for line in block["lines"]:
            text = "".join(span["text"] for span in line["spans"]).strip()
            if not text:
                continue
            items.append({
                "text": text,
                "size": max(span["size"] for span in line["spans"]),
                "bold": any(span["flags"] & 16 for span in line["spans"]),
                "x": line["bbox"][0],
                "y": line["bbox"][1],
                "wide": line["bbox"][2] - line["bbox"][0] > width * 0.55,
            })
    two_column = sum(item["x"] > width * 0.45 for item in items) > len(items) * 0.25
    if two_column:
        items.sort(key=lambda item: (0 if item["wide"] or item["x"] < width * 0.45 else 1, item["y"]))
    else:
        items.sort(key=lambda item: (item["y"], item["x"]))
    return items


def is_heading(item: dict, body: float) -> bool:
    text = item["text"]
    if not item["bold"] or item["size"] < body + 0.8:
        return False
    if text[:1].islower() or text.endswith((".", ",", ";")):
        return False
    if len(text.split()) > HEADING_WORDS or len(text) > 140:
        return False
    if re.match(r"^(figure|table|algorithm)\b", text, re.I):
        return False
    return True


def extract(path: Path) -> list[dict]:
    doc = pymupdf.open(path)
    lines = [line for page in doc for line in page_lines(page)]
    if not lines:
        return []
    body = Counter(round(line["size"]) for line in lines).most_common(1)[0][0]
    sections: list[dict] = []
    current = {"title": "", "level": 0, "standard": "other", "paragraphs": []}
    buffer: list[str] = []

    def flush() -> None:
        text = re.sub(r"\s+", " ", " ".join(buffer)).strip()
        buffer.clear()
        if text:
            current["paragraphs"].append(text)

    for line in lines:
        if is_heading(line, body):
            flush()
            title = re.sub(r"\s+", " ", line["text"]).strip()
            previous_is_number = bool(re.fullmatch(r"[\d.\s]+", current["title"]))
            if current["title"] and not current["paragraphs"] and (previous_is_number or not title[:1].isdigit()):
                current["title"] = f"{current['title']} {title}".strip()
                current["level"] = heading_level(current["title"])
                current["standard"] = standard_section(current["title"])
                continue
            if current["title"] or current["paragraphs"]:
                sections.append(current)
            current = {"title": title, "level": heading_level(title), "standard": standard_section(title), "paragraphs": []}
        else:
            buffer.append(line["text"])
    flush()
    if current["title"] or current["paragraphs"]:
        sections.append(current)
    # 把单独的章节号并到下一行标题上
    merged: list[dict] = []
    for section in sections:
        if re.fullmatch(r"[\d.]+", section["title"]) and merged and not section["paragraphs"]:
            continue
        if merged and re.fullmatch(r"[\d.]+", merged[-1]["title"]) and not merged[-1]["paragraphs"]:
            number = merged.pop()["title"]
            section["title"] = f"{number} {section['title']}"
            section["level"] = heading_level(section["title"])
            section["standard"] = standard_section(section["title"])
        merged.append(section)
    return merged


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    rows = [row for row in csv.DictReader(MANIFEST.open(encoding="utf-8")) if row["status"] == "downloaded"]
    covered: Counter[str] = Counter()
    empty = 0
    for row in rows:
        sections = extract(ROOT / row["path"])
        if not any(section["paragraphs"] for section in sections):
            empty += 1
        for section in sections:
            if section["title"]:
                covered[section["standard"]] += 1
        payload = {
            "paper_id": row["paper_id"],
            "venue": row["venue"],
            "parser": "pymupdf-font",
            "parser_note": "本机没有 Docker，未使用 GROBID。章节按加粗和字号切分，引用位置和图表结构没有单独抽出。",
            "sections": sections,
        }
        (OUT_DIR / f"{row['paper_id'].replace(':', '_')}.json").write_text(
            json.dumps(payload, ensure_ascii=False), encoding="utf-8"
        )
    report = ROOT / "reports" / "stage3_report.md"
    text = report.read_text(encoding="utf-8") if report.exists() else ""
    marker = "\n## 章节切分\n"
    addition = [
        marker.strip(),
        "",
        "再次请求 ACM DL 的 PDF，仍返回 403（Cloudflare），没有继续下载，也没有绕过。这一轮用已下载的全文继续。",
        "",
        f"已切分 {len(rows)} 篇，输出在 `data/sections/`。切分方式是 pymupdf 的字体和加粗，不是 GROBID。有 {empty} 篇没有抽出正文。",
        "",
        "| 标准段 | 命中的章节数 |",
        "|---|---|",
        *[f"| {name} | {covered[name]} |" for name in [*MAP, "other"]],
        "",
        "装上 Docker 之后用 GROBID 重跑，替换这些文件。",
        "",
    ]
    if marker in text:
        text = text.split(marker)[0].rstrip() + "\n"
    report.write_text(text.rstrip() + "\n\n" + "\n".join(addition), encoding="utf-8")
    print(f"parsed {len(rows)}, empty {empty}")
    print(dict(covered))


if __name__ == "__main__":
    main()
