"""计算编码本里的脚本维度，覆盖所有已解析论文。

    .venv/bin/python scripts/stage4_metrics.py
"""

from __future__ import annotations

import csv
import json
import re
import statistics
import sys
from pathlib import Path

import pymupdf
from lxml import etree

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT  # noqa: E402

NS = {"t": "http://www.tei-c.org/ns/1.0"}
SECTIONS = ROOT / "data" / "sections"
TEI = ROOT / "data" / "tei"
OUT = ROOT / "data" / "metrics_script.csv"
ABBR = re.compile(r"\b[A-Z]{2,6}\b")
PDFS = ROOT / "data" / "pdf" / "selected"
LUDOGRAPHY = re.compile(r"^\s*(ludography|games? cited|game references|ludology references)\s*$", re.I | re.M)
SKIP_ABBR = {"PDF", "ACM", "IEEE", "CHI", "AI", "VR", "AR", "RQ", "US", "UK", "EU", "II", "III", "IV", "VI"}


def words(text: str) -> list[str]:
    return re.findall(r"[A-Za-z0-9']+", text)


def sentences(text: str) -> list[str]:
    return [part.strip() for part in re.split(r"(?<=[.!?])\s+", text.strip()) if part.strip()]


def ludography(pdf: Path) -> str:
    if not pdf.exists():
        return "MISSING"
    with pymupdf.open(pdf) as document:
        text = "\n".join(page.get_text() for page in document)
    return "有" if LUDOGRAPHY.search(text) else "没有"


def load_sections(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def section_blocks(doc: dict) -> list[tuple[str, str, str]]:
    blocks = []
    for section in doc["sections"]:
        text = " ".join(section["paragraphs"])
        title = (section.get("title") or "") if section.get("level", 1) == 1 else ""
        blocks.append((section.get("standard") or "other", title, text))
    return blocks


def tei_counts(path: Path, year: int) -> dict:
    if not path.exists():
        return {"figures": "MISSING", "tables": "MISSING", "formulas": "MISSING", "pseudocode": "MISSING",
                "references": "MISSING", "recent_reference_ratio": "MISSING", "intro_citation_count": "MISSING",
                "intro_first_500_citations": "MISSING"}
    root = etree.parse(str(path))
    figures = root.xpath("//t:figure", namespaces=NS)
    tables = root.xpath("//t:table", namespaces=NS)
    formulas = root.xpath("//t:formula", namespaces=NS)
    pseudo = 0
    for figure in figures:
        blob = " ".join(figure.xpath(".//text()"))
        if re.search(r"algorithm|pseudocode|pseudo-code", blob, re.I):
            pseudo += 1
    refs = root.xpath("//t:listBibl//t:biblStruct", namespaces=NS)
    recent = 0
    dated = 0
    for ref in refs:
        years = re.findall(r"\b(19|20)\d{2}\b", " ".join(ref.xpath(".//text()")))
        if not years:
            continue
        dated += 1
        if int(years[-1]) >= year - 3:
            recent += 1
    intro_nodes = []
    for div in root.xpath("//t:body//t:div", namespaces=NS):
        head = " ".join(div.xpath("./t:head//text()", namespaces=NS)).lower()
        if "introduction" in head:
            intro_nodes.append(div)
            break
    intro_text = " ".join(" ".join(node.xpath(".//text()")) for node in intro_nodes)
    intro_refs = sum(len(node.xpath(".//t:ref[@type='bibr']", namespaces=NS)) for node in intro_nodes)
    bracket = len(re.findall(r"\[\d+", " ".join(words(intro_text)[:500])))
    return {
        "figures": len(figures),
        "tables": len(tables),
        "formulas": len(formulas),
        "pseudocode": pseudo,
        "references": len(refs),
        "recent_reference_ratio": round(recent / dated, 3) if dated else "MISSING",
        "intro_citation_count": intro_refs,
        "intro_first_500_citations": bracket,
    }


def abbreviation_rows(text: str) -> str:
    seen = {}
    tokens = text.split()
    for index, token in enumerate(tokens):
        match = ABBR.search(token.strip("()[].,;:"))
        if not match:
            continue
        abbr = match.group(0)
        if abbr in SKIP_ABBR or abbr in seen:
            continue
        window = " ".join(tokens[max(0, index - 12):index])
        initials = "".join(word[0] for word in re.findall(r"[A-Za-z]+", window) if word[0].isupper())
        seen[abbr] = abbr.lower() in initials.lower() or abbr in window
    if not seen:
        return ""
    return "; ".join(f"{name}:{'expanded' if ok else 'bare'}" for name, ok in list(seen.items())[:30])


def main() -> None:
    selected = {row["paper_id"]: row for row in csv.DictReader((ROOT / "data" / "corpus_selected.csv").open(encoding="utf-8"))}
    rows = []
    for path in sorted(SECTIONS.glob("*.json")):
        doc = load_sections(path)
        paper_id = doc["paper_id"]
        meta = selected.get(paper_id, {})
        year = int(meta.get("year") or 2026)
        blocks = section_blocks(doc)
        full = " ".join(text for _, _, text in blocks)
        token_count = len(words(full))
        shares = {}
        sequence = []
        for standard, title, text in blocks:
            if title:
                sequence.append(f"{title} [{standard}]")
            shares[standard] = shares.get(standard, 0) + len(words(text))
        share_text = "; ".join(f"{name}:{count}/{token_count}" for name, count in shares.items() if token_count)
        sent = sentences(full)
        lengths = [len(words(sentence)) for sentence in sent if words(sentence)]
        counts = tei_counts(TEI / f"{path.stem}.tei.xml", year)
        intro = " ".join(text for standard, _, text in blocks if standard == "introduction")
        intro_paragraphs = []
        for section in doc["sections"]:
            if section.get("standard") == "introduction":
                intro_paragraphs.extend(section["paragraphs"])
        para_cites = []
        for paragraph in intro_paragraphs:
            para_cites.append(str(len(re.findall(r"\[\d+|\(\s*[A-Z][A-Za-z-]+,?\s+\d{4}", paragraph))))
        rows.append({
            "paper_id": paper_id,
            "venue": meta.get("venue", doc.get("venue", "")),
            "year": year,
            "type_main": meta.get("type_main", ""),
            "words": token_count,
            "section_sequence": " > ".join(sequence),
            "section_share": share_text,
            "intro_paragraph_citations": ",".join(para_cites),
            "intro_words": len(words(intro)),
            "abbreviations": abbreviation_rows(full),
            "sentence_length_mean": round(statistics.mean(lengths), 2) if lengths else "",
            "sentence_length_median": round(statistics.median(lengths), 2) if lengths else "",
            "ludography": ludography(PDFS / f"{path.stem}.pdf"),
            **counts,
        })
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    print(f"{len(rows)} -> {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
