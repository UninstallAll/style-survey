"""阶段二：给收录论文分类型，再按会议 × 类型抽样。

    .venv/bin/python scripts/stage2_sample.py

分类结果缓存在 data/raw/paper_type.jsonl，中断后重跑会跳过已完成的。
抽样只用有开放全文的论文：DiGRA 的全文在其数字图书馆，链接留到阶段三再取。
"""

from __future__ import annotations

import csv
import json
import random
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CONFIG, ROOT  # noqa: E402
from llm import CostAlert, complete  # noqa: E402
from stage1_report import table  # noqa: E402

CORPUS = ROOT / "data" / "corpus_all.csv"
CACHE = ROOT / "data" / "raw" / "paper_type.jsonl"
OUT = ROOT / "data" / "corpus_selected.csv"
PROMPT = (ROOT / "prompts" / "paper_type.md").read_text(encoding="utf-8")
TYPES = ["EQL", "EQN", "SYS", "TEC", "DES", "THE"]
WORKERS = 12


def has_fulltext(row: dict) -> bool:
    return bool(row.get("oa_url")) or row["venue"] == "DiGRA"


def classify(row: dict) -> dict:
    abstract = row["abstract"] if row["abstract"] != "MISSING" else "MISSING"
    user = f"Venue: {row['venue']}\nTitle: {row['title']}\nAbstract: {abstract[:2000]}"
    for _ in range(2):
        result = complete("paper_type", row["paper_id"], PROMPT, user)
        main = result.get("type_main")
        sub = result.get("type_sub") or []
        if main in TYPES and isinstance(sub, list) and all(item in TYPES and item != main for item in sub) and result.get("reason"):
            return {"paper_id": row["paper_id"], "type_main": main, "type_sub": sub, "reason": str(result["reason"]).strip()}
    raise RuntimeError(f"{row['paper_id']} 的类型返回无法解析")


def main() -> None:
    with CORPUS.open(encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    targets = [row for row in rows if row["status"] == "included"]
    done = {}
    if CACHE.exists():
        for line in CACHE.read_text(encoding="utf-8").splitlines():
            if line.strip():
                item = json.loads(line)
                done[item["paper_id"]] = item
    pending = [row for row in targets if row["paper_id"] not in done]
    print(f"待分类 {len(pending)} / {len(targets)}", flush=True)

    finished = 0
    try:
        def attempt(row: dict) -> dict:
            try:
                return classify(row)
            except Exception as error:  # noqa: BLE001
                return {"paper_id": row["paper_id"], "type_main": "MISSING", "type_sub": [], "reason": f"分类失败：{error}"[:300]}

        with CACHE.open("a", encoding="utf-8") as cache, ThreadPoolExecutor(WORKERS) as pool:
            for item in pool.map(attempt, pending):
                cache.write(json.dumps(item, ensure_ascii=False) + "\n")
                cache.flush()
                done[item["paper_id"]] = item
                finished += 1
                if finished % 100 == 0:
                    print(f"{finished} / {len(pending)}", flush=True)
    except CostAlert as error:
        print(error, flush=True)

    classified = []
    for row in targets:
        item = done.get(row["paper_id"])
        if not item or item["type_main"] not in TYPES:
            continue
        classified.append(row | {
            "type_main": item["type_main"],
            "type_sub": ";".join(item["type_sub"]),
            "type_reason": item["reason"],
            "has_fulltext": "yes" if has_fulltext(row) else "no",
            "selected": "no",
        })

    rng = random.Random(CONFIG["seed"])
    groups: dict[tuple, list] = {}
    for row in classified:
        if row["has_fulltext"] == "yes":
            groups.setdefault((row["venue"], row["type_main"]), []).append(row)
    short = []
    for key in sorted(groups):
        group = groups[key]
        if len(group) < CONFIG["sampling"]["min_group_size"]:
            short.append((key, len(group)))
        awards = [row for row in group if row.get("award")]
        rest = [row for row in group if not row.get("award")]
        rng.shuffle(rest)
        for row in awards + rest[: CONFIG["sampling"]["max_per_venue_type"] - len(awards)]:
            row["selected"] = "yes"

    fields = list(classified[0].keys()) if classified else []
    with OUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(classified)

    frame = pd.DataFrame(classified)
    parts = ["# 阶段二检查点报告：类型分类与抽样",
             f"收录论文 {len(targets)} 篇，已分类 {len(classified)} 篇，入选 {int((frame.selected == 'yes').sum()) if len(frame) else 0} 篇。"
             "入选规则：有开放全文的论文中，每个会议 × 主类型最多 10 篇，随机种子 20261125。获奖列目前为空，所以没有论文因获奖被强制纳入。"]
    if len(frame):
        for label, subset in [("全部已分类", frame), ("有开放全文", frame[frame.has_fulltext == "yes"]), ("入选", frame[frame.selected == "yes"])]:
            counts = pd.crosstab(subset.venue, subset.type_main).reindex(columns=TYPES, fill_value=0)
            parts.append(f"## {label}\n\n" + table(counts))
        if short:
            lines = ["## 样本不足（少于 3 篇，后续只描述、不作为模板规则的依据）", "", "| 会议 | 类型 | 篇数 |", "|---|---|---|"]
            lines += [f"| {venue} | {type_} | {count} |" for (venue, type_), count in short]
            parts.append("\n".join(lines))
        examples = ["## 每类随机 5 篇（供抽查分类质量）"]
        for type_ in TYPES:
            pool = frame[frame.type_main == type_].sample(frac=1, random_state=CONFIG["seed"]) if (frame.type_main == type_).any() else frame.head(0)
            examples.append(f"### {type_}")
            for row in pool.head(5).itertuples(index=False):
                examples.append(f"- {row.venue} {row.year}《{row.title}》：{row.type_reason}")
        parts.append("\n".join(examples))
    unsure = [row for row in rows if row["status"] == "TYPE_UNSURE"]
    parts.append(f"## 尚未分类\n\nTYPE_UNSURE 还有 {len(unsure)} 篇（页数介于短文和长文之间），等人工决定是否收录后再分类。")
    report = ROOT / "reports" / "stage2_report.md"
    report.write_text("\n\n".join(parts) + "\n", encoding="utf-8")
    print(f"{len(classified)} classified -> {OUT.relative_to(ROOT)}", flush=True)


if __name__ == "__main__":
    main()
