"""把字体乱码、正文抽不出来的 PDF 做 OCR，再用 GROBID 重解析。

    .venv/bin/python scripts/stage3_ocr.py

已确认下错文件的几篇不处理。OCR 结果放在 data/raw/ocr/，不覆盖原 PDF。
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stage3_grobid as grobid  # noqa: E402
import stage5_full as full  # noqa: E402

PDFS = grobid.ROOT / "data" / "pdf" / "selected"
OCR_DIR = grobid.ROOT / "data" / "raw" / "ocr"
OCRMYPDF = Path.home() / "homebrew" / "bin" / "ocrmypdf"


def main() -> None:
    OCR_DIR.mkdir(parents=True, exist_ok=True)
    ready = __import__("requests").get(f"{grobid.SERVICE}/api/isalive", timeout=10)
    if ready.status_code != 200:
        raise SystemExit("GROBID 未就绪")
    targets = []
    for section_path in sorted(grobid.SECTION_DIR.glob("*.json")):
        doc = json.loads(section_path.read_text(encoding="utf-8"))
        paper_id = doc["paper_id"]
        if paper_id in full.WRONG or full.prose_ok(full.doc_text(doc)):
            continue
        pdf = PDFS / f"{paper_id.replace(':', '_')}.pdf"
        if pdf.exists():
            targets.append((paper_id, pdf, section_path, doc.get("venue", "")))
    print(f"ocr targets {len(targets)}", flush=True)
    for index, (paper_id, path, section_path, venue) in enumerate(targets, 1):
        ocr_pdf = OCR_DIR / path.name
        try:
            if not ocr_pdf.exists():
                subprocess.run(
                    [str(OCRMYPDF), "--force-ocr", "-l", "eng", "--jobs", "2", str(path), str(ocr_pdf)],
                    check=True,
                )
            xml = grobid.process(ocr_pdf)
            sections = grobid.tei_sections(xml)
            text = full.doc_text({"sections": sections})
            if not sections or not full.prose_ok(text):
                print(f"{index}/{len(targets)} still bad {paper_id} words {len(text.split())}", flush=True)
                continue
            tei_path = grobid.TEI_DIR / f"{path.stem}.tei.xml"
            tei_path.write_bytes(xml)
            payload = {
                "paper_id": paper_id,
                "venue": venue,
                "parser": "grobid-ocr",
                "parser_note": "原 PDF 字体编码抽不出正文，ocrmypdf 识别后再用 GROBID 0.8.2 解析。",
                "sections": sections,
            }
            section_path.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
            print(f"{index}/{len(targets)} ok {paper_id} words {len(text.split())}", flush=True)
        except Exception as error:  # noqa: BLE001
            print(f"{index}/{len(targets)} FAIL {paper_id}: {error.__class__.__name__} {error}", flush=True)


if __name__ == "__main__":
    main()
