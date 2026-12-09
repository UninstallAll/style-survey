"""全量标注：对抽样里拿得到、而且正文可读的论文跑编码本里的模型维度。

    .venv/bin/python scripts/stage5_full.py

结果缓存在 data/raw/full_llm.jsonl，中断后重跑会接着做。
盲标还没做的维度也会跑，但记为未验证，后面写模板时不用。
"""

from __future__ import annotations

import csv
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stage4_pilot as pilot  # noqa: E402
from llm import CostAlert, spent  # noqa: E402

pilot.TASK_PREFIX = "full"
CACHE = pilot.ROOT / "data" / "raw" / "full_llm.jsonl"
OUT_CSV = pilot.ROOT / "data" / "annotations_llm.csv"
OUT_DIR = pilot.ROOT / "annotations" / "full"
REPORT = pilot.ROOT / "reports" / "stage5_full.md"
# 下载到的不是论文正文
WRONG = {"W4390496021", "W4410236259", "W7130730656"}
# 和第 1 到 3 轮的人工（实为另一个模型）对照里达到阈值的维度。
# named_framework 的示意图、limitations_impact 的影响和应对没过，维度整体仍用第 1 轮提示词。
VALIDATED = {
    "title_form", "abstract_moves", "abstract_numbers", "intro_moves", "intro_claims", "rq_form",
    "contributions", "contribution_audience", "discussion_moves", "named_framework", "design_implications",
    "game_cases", "game_terms", "claim_strength", "limitations_impact",
}


def prose_ok(text: str) -> bool:
    if re.search(r"[\x00-\x08]", text):
        return False
    words = text.split()
    english = sum(1 for word in words if re.search(r"[A-Za-z]{2,}", word))
    # 公式多的论文英文词比例会低，所以同时看绝对数量
    return english >= 800 and english / max(len(words), 1) >= 0.15


def doc_text(doc: dict) -> str:
    return " ".join(" ".join(section["paragraphs"]) for section in doc["sections"])


def load_cache() -> dict:
    cache = {}
    if not CACHE.exists():
        return cache
    for line in CACHE.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        item = json.loads(line)
        result = item.get("result") or {}
        if result.get("error") and result.get("error") != "无法解析":
            continue
        cache[(item["paper_id"], item["dimension"])] = item
    return cache


def papers() -> tuple[list[dict], list[str]]:
    selected = {
        row["paper_id"]: row
        for row in csv.DictReader((pilot.ROOT / "data" / "corpus_selected.csv").open(encoding="utf-8"))
        if row["selected"] == "yes"
    }
    usable, skipped = [], []
    for paper_id, row in sorted(selected.items()):
        path = pilot.SECTIONS / f"{paper_id.replace(':', '_')}.json"
        if paper_id in WRONG:
            skipped.append(f"{paper_id}\t下载到的不是正文")
            continue
        if not path.exists():
            skipped.append(f"{paper_id}\t没有解析结果")
            continue
        doc = pilot.load_doc(paper_id)
        if not prose_ok(doc_text(doc)):
            skipped.append(f"{paper_id}\t正文不可读")
            continue
        if row.get("type_main") not in pilot.CODEBOOK["method_items"]:
            skipped.append(f"{paper_id}\t没有论文类型")
            continue
        usable.append(row)
    return usable, skipped


def write_outputs(rows: list[dict], cache: dict, skipped: list[str]) -> None:
    labels = []
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for row in rows:
        per_paper = {}
        for spec in pilot.CODEBOOK["llm"]:
            item = cache.get((row["paper_id"], spec["id"]))
            if not item:
                continue
            per_paper[spec["id"]] = item["result"]
            for entry in pilot.flatten(row, spec["id"], item["result"]):
                entry["validated"] = "yes" if spec["id"] in VALIDATED else "no"
                labels.append(entry)
        (OUT_DIR / f"{row['paper_id'].replace(':', '_')}.json").write_text(
            json.dumps({"paper_id": row["paper_id"], "type_main": row["type_main"], "labels": per_paper}, ensure_ascii=False),
            encoding="utf-8",
        )
    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    with OUT_CSV.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["paper_id", "venue", "type_main", "dimension", "unit_id", "unit_text", "llm_value", "llm_evidence", "human_value", "validated"])
        writer.writeheader()
        writer.writerows(labels)
    done = {(item["paper_id"], item["dimension"]) for item in cache.values()}
    covered = sum(1 for row in rows if all((row["paper_id"], spec["id"]) in done for spec in pilot.CODEBOOK["llm"]))
    REPORT.write_text("\n".join([
        "# 全量标注",
        "",
        f"可读全文 {len(rows)} 篇，其中 {covered} 篇的模型维度已经齐。扁平表在 `{OUT_CSV.relative_to(pilot.ROOT)}`，每篇一份在 `annotations/full/`。",
        f"累计费用 {spent():.2f} 美元。",
        "",
        "达到一致阈值、可以进入模板的维度：" + "、".join(sorted(VALIDATED)) + "。",
        "未验证、只留着不写进模板规则的维度：" + "、".join(spec["id"] for spec in pilot.CODEBOOK["llm"] if spec["id"] not in VALIDATED) + "。",
        "`named_framework` 的示意图、`limitations_impact` 的影响和应对这两项没过阈值，这两个维度先整体保留。",
        "盲标表仍在 `review/blind/`。那 8 个字段有了人工判断之后再决定去留。",
        "",
        f"没有全文、所以没标的入选论文：{sum(1 for line in skipped if line.endswith('没有解析结果'))} 篇。",
        "全文不可用、所以没标的：",
        "",
        *[f"- {line.replace(chr(9), '：')}" for line in skipped if not line.endswith("没有解析结果")],
        "",
    ]), encoding="utf-8")
    print(f"papers {len(rows)}, complete {covered}, rows {len(labels)} -> {OUT_CSV.relative_to(pilot.ROOT)}", flush=True)


def main() -> None:
    rows, skipped = papers()
    cache = load_cache()
    pending = []
    for row in rows:
        doc = pilot.load_doc(row["paper_id"])
        for dimension, user in pilot.jobs_for(row, doc):
            if (row["paper_id"], dimension) not in cache:
                pending.append((row, doc, dimension, user))
    print(f"usable {len(rows)}, pending {len(pending)}, spent {spent():.2f}", flush=True)
    done = 0
    try:
        CACHE.parent.mkdir(parents=True, exist_ok=True)
        with CACHE.open("a", encoding="utf-8") as handle, ThreadPoolExecutor(pilot.WORKERS) as pool:
            for item in pool.map(pilot.label_one, pending):
                result = item.get("result") or {}
                if result.get("error") and result.get("error") != "无法解析":
                    print(f"retry later {item['paper_id']} {item['dimension']} {result['error']}", flush=True)
                    continue
                handle.write(json.dumps(item, ensure_ascii=False) + "\n")
                handle.flush()
                cache[(item["paper_id"], item["dimension"])] = item
                done += 1
                if done % 50 == 0:
                    print(f"{done}/{len(pending)} spent {spent():.2f}", flush=True)
    except CostAlert as error:
        print(error, flush=True)
    write_outputs(rows, cache, skipped)


if __name__ == "__main__":
    main()
