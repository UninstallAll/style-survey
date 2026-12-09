"""CHI 和 UIST 的游戏相关筛选。

    .venv/bin/python scripts/stage1_gamefilter.py [--limit N]

结果逐条写进 data/raw/game_filter.jsonl，中断后重跑会跳过已完成的。
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT  # noqa: E402
from llm import CostAlert, complete  # noqa: E402

CORPUS = ROOT / "data" / "corpus_all.csv"
CACHE = ROOT / "data" / "raw" / "game_filter.jsonl"
PROMPT = (ROOT / "prompts" / "game_related.md").read_text(encoding="utf-8")
WORKERS = 12


def judge(row: dict) -> dict:
    abstract = row["abstract"] if row["abstract"] != "MISSING" else "MISSING"
    user = f"Title: {row['title']}\nAbstract: {abstract[:2000]}"
    for _ in range(2):
        result = complete("game_related", row["paper_id"], PROMPT, user)
        if isinstance(result.get("related"), bool) and result.get("reason"):
            return {"paper_id": row["paper_id"], "related": result["related"], "reason": str(result["reason"]).strip()}
    raise RuntimeError(f"{row['paper_id']} 的返回无法解析")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=0)
    args = parser.parse_args()

    with CORPUS.open(encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
        fields = list(rows[0].keys()) if rows else []
    targets = [row for row in rows if row["venue"] in ("CHI", "UIST") and row["status"] in ("included", "TYPE_UNSURE")]
    done = {}
    if CACHE.exists():
        for line in CACHE.read_text(encoding="utf-8").splitlines():
            if line.strip():
                item = json.loads(line)
                done[item["paper_id"]] = item
    pending = [row for row in targets if row["paper_id"] not in done]
    if args.limit:
        pending = pending[: args.limit]
    print(f"待判断 {len(pending)} / {len(targets)}", flush=True)

    CACHE.parent.mkdir(parents=True, exist_ok=True)
    finished = 0
    try:
        with CACHE.open("a", encoding="utf-8") as cache, ThreadPoolExecutor(WORKERS) as pool:
            for item in pool.map(judge, pending):
                cache.write(json.dumps(item, ensure_ascii=False) + "\n")
                cache.flush()
                done[item["paper_id"]] = item
                finished += 1
                if finished % 100 == 0:
                    print(f"{finished} / {len(pending)}", flush=True)
    except CostAlert as error:
        print(error, flush=True)

    if args.limit:
        print(f"试运行完成 {finished} 篇，未回写 corpus", flush=True)
        return
    for row in rows:
        item = done.get(row["paper_id"])
        if not item:
            continue
        row["game_related"] = "yes" if item["related"] else "no"
        row["game_reason"] = item["reason"]
        if not item["related"]:
            previous = row["status"]
            row["status"] = "excluded"
            row["exclude_reason"] = "非游戏相关" if previous == "included" else f"{row['exclude_reason']}；非游戏相关"
    with CORPUS.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    kept = sum(1 for row in rows if row["venue"] in ("CHI", "UIST") and row["game_related"] == "yes")
    print(f"回写完成，CHI/UIST 判为相关 {kept} 篇", flush=True)


if __name__ == "__main__":
    main()
