"""用本地 GROBID 把已下载的 PDF 解析成 TEI，并重写 data/sections。

    .venv/bin/python scripts/stage3_grobid.py

GROBID 服务要先在本机 8070 端口跑着。解析失败的论文保留原来的字体切分。
"""

from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

import requests
from lxml import etree

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT  # noqa: E402
from stage3_parse import heading_level, standard_section  # noqa: E402

MANIFEST = ROOT / "data" / "raw" / "fulltext_manifest.csv"
TEI_DIR = ROOT / "data" / "tei"
SECTION_DIR = ROOT / "data" / "sections"
SERVICE = "http://127.0.0.1:8070"
NS = {"t": "http://www.tei-c.org/ns/1.0"}


def text_of(node) -> str:
    return " ".join("".join(node.itertext()).split())


def div_to_sections(div, level: int) -> list[dict]:
    head = div.find("t:head", NS)
    title = text_of(head) if head is not None else ""
    paragraphs = [text_of(p) for p in div.findall("t:p", NS) if text_of(p)]
    number = head.get("n", "") if head is not None else ""
    sections = []
    if title or paragraphs:
        sections.append({
            "title": title,
            "number": number,
            "level": heading_level(title) if title else level,
            "standard": standard_section(title) if title else "other",
            "paragraphs": paragraphs,
        })
    for child in div.findall("t:div", NS):
        sections.extend(div_to_sections(child, level + 1))
    return sections


def assign_hierarchy(sections: list[dict]) -> list[dict]:
    """GROBID 把各级标题都放成平级 div。

    有编号时按编号深度定级；没有编号但全文有全大写标题时，全大写为一级、其余为二级。
    二级及以下且自身没有标准段的，继承所属一级标题的标准段，自身标签记在 own_standard。
    有标准段但没有正文的标题（例如只当容器的 Related Work）也作为后续小节的上级。
    """
    titled = [section for section in sections if section["title"] and section["standard"] != "abstract"]
    numbered = sum(1 for section in titled if section.get("number"))
    caps = sum(1 for section in titled if section["title"].isupper())
    for section in titled:
        if numbered >= max(2, len(titled) // 3):
            number = section.get("number", "").strip(".")
            section["level"] = number.count(".") + 1 if number else 1
        elif caps >= 2:
            section["level"] = 1 if section["title"].isupper() else 2
        else:
            section["level"] = 1
    for section in sections:
        section["own_standard"] = section["standard"]
    if not any(section["standard"] == "introduction" for section in sections):
        for section in sections:
            if section["standard"] == "abstract":
                continue
            if not section["title"] and len(section["paragraphs"]) >= 2:
                section["standard"] = "introduction"
                section["inferred"] = "开头无标题的多段正文，按引言处理"
            break
    parent = "other"
    for section in sections:
        if section["standard"] == "abstract":
            continue
        container = section["standard"] != "other" and not section["paragraphs"]
        if section["title"] and (section.get("level", 1) == 1 or container):
            parent = section["standard"]
        elif section["standard"] == "other":
            section["standard"] = parent
    return sections


def tei_sections(xml: bytes) -> list[dict]:
    root = etree.fromstring(xml)
    sections = []
    abstract = root.find(".//t:profileDesc/t:abstract", NS)
    if abstract is not None and text_of(abstract):
        sections.append({
            "title": "Abstract",
            "level": 1,
            "standard": "abstract",
            "paragraphs": [text_of(abstract)],
        })
    body = root.find(".//t:text/t:body", NS)
    if body is not None:
        for div in body.findall("t:div", NS):
            sections.extend(div_to_sections(div, 1))
    return assign_hierarchy(sections)


def process(path: Path) -> bytes:
    with path.open("rb") as handle:
        response = requests.post(
            f"{SERVICE}/api/processFulltextDocument",
            files={"input": handle},
            data={"consolidateHeader": "0", "includeRawAffiliations": "0"},
            timeout=240,
        )
    response.raise_for_status()
    if b"<TEI" not in response.content[:500]:
        raise RuntimeError(response.text[:200])
    return response.content


def main() -> None:
    TEI_DIR.mkdir(parents=True, exist_ok=True)
    SECTION_DIR.mkdir(parents=True, exist_ok=True)
    ready = requests.get(f"{SERVICE}/api/isalive", timeout=10)
    if ready.status_code != 200:
        raise SystemExit(f"GROBID 未就绪：{ready.status_code}")
    rows = [row for row in csv.DictReader(MANIFEST.open(encoding="utf-8")) if row["status"] == "downloaded"]
    ok, failed = 0, []
    covered: Counter[str] = Counter()
    for index, row in enumerate(rows, 1):
        paper_id = row["paper_id"]
        tei_path = TEI_DIR / f"{paper_id.replace(':', '_')}.tei.xml"
        try:
            xml = tei_path.read_bytes() if tei_path.exists() and b"<TEI" in tei_path.read_bytes()[:500] else process(ROOT / row["path"])
            if not tei_path.exists():
                tei_path.write_bytes(xml)
            sections = tei_sections(xml)
            if not sections:
                raise RuntimeError("TEI 里没有章节")
            for section in sections:
                if section["title"]:
                    covered[section["standard"]] += 1
            payload = {
                "paper_id": paper_id,
                "venue": row["venue"],
                "parser": "grobid",
                "parser_note": "本地 Docker 里的 GROBID 0.8.2。",
                "sections": sections,
            }
            (SECTION_DIR / f"{paper_id.replace(':', '_')}.json").write_text(
                json.dumps(payload, ensure_ascii=False), encoding="utf-8"
            )
            ok += 1
            print(f"{index}/{len(rows)} ok {paper_id} ({len(sections)} sections)", flush=True)
        except Exception as error:  # noqa: BLE001
            failed.append((paper_id, str(error)[:160]))
            print(f"{index}/{len(rows)} FAIL {paper_id}: {error.__class__.__name__}", flush=True)
    print(f"grobid {ok}, kept font split {len(failed)}", flush=True)
    report = ROOT / "reports" / "stage3_report.md"
    text = report.read_text(encoding="utf-8") if report.exists() else ""
    marker = "\n## GROBID\n"
    names = ["abstract", "introduction", "background_or_related_work", "method", "system_or_design", "results_or_findings", "framework", "discussion", "implications", "limitations", "future_work", "conclusion", "other"]
    lines = [
        marker.strip(),
        "",
        f"Docker Desktop 已安装，GROBID 0.8.2 在本机 8070 端口。成功解析 {ok} 篇，失败 {len(failed)} 篇（失败的仍保留字体切分）。TEI 在 `data/tei/`。",
        "",
        "| 标准段 | 命中的章节数 |",
        "|---|---|",
        *[f"| {name} | {covered[name]} |" for name in names],
        "",
    ]
    if marker in text:
        text = text.split(marker)[0].rstrip() + "\n"
    report.write_text(text.rstrip() + "\n\n" + "\n".join(lines), encoding="utf-8")
    if failed:
        (ROOT / "data" / "raw" / "grobid_failed.txt").write_text(
            "\n".join(f"{paper_id}\t{note}" for paper_id, note in failed) + "\n", encoding="utf-8"
        )


if __name__ == "__main__":
    main()
