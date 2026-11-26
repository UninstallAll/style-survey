"""阶段一：建论文清单。

    .venv/bin/python scripts/stage1_corpus.py

原始响应缓存在 data/raw/，重跑时直接读缓存。输出 data/corpus_all.csv。
"""

from __future__ import annotations

import csv
import html
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CONFIG, ROOT, openalex_works, polite_get  # noqa: E402

RAW = ROOT / "data" / "raw"
OUT = ROOT / "data" / "corpus_all.csv"
YEARS = "-".join(str(y) for y in (min(CONFIG["years"]), max(CONFIG["years"])))
SELECT = "id,doi,title,publication_year,authorships,abstract_inverted_index,biblio,type,open_access,best_oa_location,locations,ids"
COLUMNS = [
    "paper_id", "venue", "year", "title", "authors", "doi", "arxiv_id", "abstract", "paper_type_raw",
    "pages", "status", "exclude_reason", "award", "oa_url", "source_url", "chi_session",
    "game_related", "game_reason",
]

# 页数阈值：>= full 为长文，<= short 为短文 / 附录类，中间为 TYPE_UNSURE
PAGE_RULES = {
    "CHI": (6, 4),
    "FDG": (8, 5),
    "UIST": (10, 6),
}
CHI_PLAY_ISSUES = {("8", "CHI PLAY"), ("9", "6"), ("10", "7")}
DIGRA_ISSUES = {2024: 55, 2025: 61, 2026: 68}


def cached(name: str, fetch):
    path = RAW / f"{name}.json"
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    data = fetch()
    path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    return data


def abstract_text(index: dict | None) -> str:
    if not index:
        return ""
    words = sorted((pos, word) for word, positions in index.items() for pos in positions)
    return " ".join(word for _, word in words)


def arxiv_id(work: dict) -> str:
    for location in work.get("locations") or []:
        url = location.get("landing_page_url") or ""
        match = re.search(r"arxiv\.org/(?:abs|pdf)/([0-9]{4}\.[0-9]{4,5})", url)
        if match:
            return match.group(1)
    return ""


def page_count(biblio: dict) -> int | None:
    try:
        return int(biblio["last_page"]) - int(biblio["first_page"]) + 1
    except (KeyError, TypeError, ValueError):
        return None


def from_openalex(work: dict, venue: str) -> dict:
    oa = work.get("best_oa_location") or {}
    return {
        "paper_id": work["id"].rsplit("/", 1)[-1],
        "venue": venue,
        "year": work.get("publication_year"),
        "title": (work.get("title") or "").strip(),
        "authors": "; ".join(a["author"]["display_name"] for a in work.get("authorships") or []),
        "doi": (work.get("doi") or "").replace("https://doi.org/", ""),
        "arxiv_id": arxiv_id(work),
        "abstract": abstract_text(work.get("abstract_inverted_index")),
        "paper_type_raw": work.get("type") or "",
        "pages": page_count(work.get("biblio") or {}),
        "award": "",
        "oa_url": oa.get("pdf_url") or (work.get("open_access") or {}).get("oa_url") or "",
        "source_url": work["id"],
        "chi_session": "",
        "game_related": "",
        "game_reason": "",
    }


def apply_page_rule(row: dict) -> None:
    full, short = PAGE_RULES[row["venue"]]
    pages = row["pages"]
    if pages is None:
        row["status"], row["exclude_reason"] = "TYPE_UNSURE", "缺页码"
    elif pages >= full:
        row["status"], row["exclude_reason"] = "included", ""
    elif pages <= short:
        row["status"], row["exclude_reason"] = "excluded", f"{pages} 页，判为短文 / 附录类"
    else:
        row["status"], row["exclude_reason"] = "TYPE_UNSURE", f"{pages} 页，介于短文和长文之间"


def openalex_venue(venue: str, source: str) -> list[dict]:
    works = cached(f"openalex_{venue}", lambda: openalex_works(f"primary_location.source.id:{source},publication_year:{YEARS}", SELECT))
    return [from_openalex(work, venue) for work in works]


def chi_play() -> list[dict]:
    def fetch_crossref():
        items, cursor = [], "*"
        while cursor:
            body = polite_get(
                "https://api.crossref.org/journals/2573-0142/works",
                {
                    "filter": f"from-pub-date:{min(CONFIG['years'])}-01-01,until-pub-date:{max(CONFIG['years'])}-12-31",
                    "rows": 1000, "cursor": cursor, "select": "DOI,title,issue,volume,issued",
                    "mailto": CONFIG["openalex"]["mailto"],
                },
            ).json()["message"]
            items += body["items"]
            cursor = body.get("next-cursor") if body["items"] else None
        return items

    crossref = cached("crossref_pacmhci", fetch_crossref)
    dois = [item["DOI"].lower() for item in crossref if (item.get("volume"), item.get("issue")) in CHI_PLAY_ISSUES]

    def fetch_openalex():
        works = []
        for start in range(0, len(dois), 50):
            chunk = "|".join(f"https://doi.org/{doi}" for doi in dois[start : start + 50])
            works += openalex_works(f"doi:{chunk}", SELECT)
        return works

    works = {(w.get("doi") or "").lower().replace("https://doi.org/", ""): w for w in cached("openalex_CHI_PLAY", fetch_openalex)}
    rows = []
    for item in crossref:
        if (item.get("volume"), item.get("issue")) not in CHI_PLAY_ISSUES:
            continue
        doi = item["DOI"].lower()
        if doi in works:
            row = from_openalex(works[doi], "CHI PLAY")
        else:
            row = {key: "" for key in COLUMNS} | {
                "paper_id": f"doi:{doi}", "venue": "CHI PLAY", "year": item["issued"]["date-parts"][0][0],
                "title": (item.get("title") or [""])[0], "doi": doi, "abstract": "", "pages": None,
                "source_url": f"https://api.crossref.org/works/{doi}",
            }
        row["paper_type_raw"] = f"PACMHCI vol {item.get('volume')} issue {item.get('issue')}"
        row["status"], row["exclude_reason"] = "included", ""
        rows.append(row)
    return rows


def digra() -> list[dict]:
    ns = {"oai": "http://www.openarchives.org/OAI/2.0/", "dc": "http://purl.org/dc/elements/1.1/"}

    progress = RAW / "digra_oai_progress.json"

    def fetch():
        state = json.loads(progress.read_text(encoding="utf-8")) if progress.exists() else {"records": [], "token": None, "pages": 0}
        records, token = state["records"], state["token"]
        if state["pages"] and not token:
            return records
        while True:
            params = {"verb": "ListRecords", "resumptionToken": token} if token else {
                "verb": "ListRecords", "metadataPrefix": "oai_dc", "set": "dl:PAP", "from": f"{min(CONFIG['years']) - 1}-01-01",
            }
            response = polite_get("https://dl.digra.org/index.php/dl/oai", params)
            try:
                root = ET.fromstring(response.text)
            except ET.ParseError as error:
                raise RuntimeError(f"DiGRA OAI {response.status_code} {params}: {response.text[:300]}") from error
            for record in root.iter(f"{{{ns['oai']}}}record"):
                meta = record.find(".//oai:metadata", ns)
                if meta is None:
                    continue
                field = lambda name: [e.text or "" for e in meta.iter(f"{{{ns['dc']}}}{name}")]  # noqa: E731
                records.append({name: field(name) for name in ["title", "creator", "description", "date", "identifier", "source", "type", "relation"]})
            node = root.find(".//oai:resumptionToken", ns)
            token = node.text if node is not None and node.text else None
            state = {"records": records, "token": token, "pages": state["pages"] + 1}
            progress.write_text(json.dumps(state, ensure_ascii=False), encoding="utf-8")
            print(f"DiGRA OAI page {state['pages']}: {len(records)} records", flush=True)
            if not token:
                return records

    rows = []
    for record in cached("digra_oai_papers", fetch):
        source = " ".join(record["source"])
        year = next((y for y in DIGRA_ISSUES if re.search(rf"\bProceedings of DiGRA {y}\b", source) and "Abstract" not in source), None)
        if not year:
            continue
        url = next((i for i in record["identifier"] if "/article/view/" in i), record["identifier"][0] if record["identifier"] else "")
        rows.append({key: "" for key in COLUMNS} | {
            "paper_id": "digra:" + url.rstrip("/").rsplit("/", 1)[-1],
            "venue": "DiGRA", "year": year,
            "title": html.unescape(record["title"][0]).strip() if record["title"] else "",
            "authors": "; ".join(record["creator"]),
            "doi": next((i.replace("https://doi.org/", "") for i in record["identifier"] if "doi.org" in i or i.startswith("10.")), ""),
            "abstract": html.unescape(re.sub("<[^>]+>", " ", record["description"][0])).strip() if record["description"] else "",
            "paper_type_raw": source, "pages": None, "status": "included", "exclude_reason": "",
            "oa_url": next((r for r in record["relation"] if "/article/download/" in r), ""),
            "source_url": url,
        })
    return rows


def norm_title(title: str) -> str:
    return re.sub(r"[^a-z0-9]", "", title.lower().replace("ﬁ", "fi").replace("ﬂ", "fl"))[:60]


ISEA_PDF = {
    2024: "https://www.isea-symposium-archives.org/wp-content/uploads/2026/05/ISEA2024_Proceedings_Rev2.0May2026.pdf",
    2025: "https://www.isea-symposium-archives.org/wp-content/uploads/2025/10/ISEA2025-Proceedings.pdf",
}


def isea() -> list[dict]:
    """ISEA 以论文集目录为准；目录要先跑 scripts/isea_toc.py 生成。2026 论文集尚未发布。"""
    openalex = {norm_title(row["title"]): row for row in openalex_venue("ISEA", CONFIG["venues"]["ISEA"]["openalex_source"])}
    rows = []
    for year, url in ISEA_PDF.items():
        for n, entry in enumerate(json.loads((RAW / f"isea_toc_{year}.json").read_text(encoding="utf-8")), 1):
            match = openalex.get(norm_title(entry["title"])) if entry["title"] else None
            full = entry["section"] == "Full Papers"
            rows.append({key: "" for key in COLUMNS} | {
                "paper_id": f"isea{year}:{n:03d}",
                "venue": "ISEA", "year": year, "title": entry["title"] or "MISSING", "authors": entry["authors"],
                "doi": match["doi"] if match else "",
                "abstract": entry["abstract"] or (match["abstract"] if match else ""),
                "paper_type_raw": entry["section"],
                "pages": entry["pages"] if 0 < entry["pages"] <= 40 else None,
                "status": "included" if full else "excluded",
                "exclude_reason": "" if full else f"论文集分类为 {entry['section']}",
                "oa_url": f"{url}#page={entry['pdf_start']}",
                "source_url": match["source_url"] if match else url,
            })
    return rows


def tog() -> list[dict]:
    rows = openalex_venue("IEEE ToG", CONFIG["venues"]["IEEE ToG"]["openalex_source"])
    for row in rows:
        if row["paper_type_raw"] in ("article", "review"):
            row["status"], row["exclude_reason"] = "included", ""
        else:
            row["status"], row["exclude_reason"] = "excluded", f"OpenAlex 类型为 {row['paper_type_raw']}，不是论文"
    return rows


def main() -> None:
    RAW.mkdir(parents=True, exist_ok=True)
    rows: list[dict] = []
    for venue in ["CHI", "UIST"]:
        part = openalex_venue(venue, CONFIG["venues"][venue]["openalex_source"])
        for row in part:
            apply_page_rule(row)
        rows += part
    fdg = openalex_venue("FDG", CONFIG["venues"]["FDG"]["openalex_source"][0])
    for row in fdg:
        apply_page_rule(row)
    rows += fdg
    rows += chi_play()
    rows += tog()
    rows += digra()
    rows += isea()

    seen = set()
    with OUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=COLUMNS)
        writer.writeheader()
        for row in rows:
            if row["paper_id"] in seen:
                continue
            seen.add(row["paper_id"])
            if not row["abstract"]:
                row["abstract"] = "MISSING"
            writer.writerow({key: row.get(key, "") if row.get(key) is not None else "" for key in COLUMNS})
    print(f"{len(seen)} rows -> {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
