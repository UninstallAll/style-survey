"""阶段五：人工核对和模型标注的一致性。

    .venv/bin/python scripts/stage5_agreement.py

人工结果取 Y / N 表：Y 表示同意模型，N 时用修正表里的 corrected_value，
N/A 表示这一格没法判断，不计入。合并结果写 review/human_final.csv。

人工值固定不变，第 1 轮和第 2 轮的模型输出都和它比。分类字段算 Cohen's κ，
计数字段算 ICC(2,1)，多选字段把每个选项拆成有或没有再算 κ。
"""

from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
import pandas as pd
import yaml
from sklearn.metrics import cohen_kappa_score

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CONFIG, ROOT  # noqa: E402

LABEL_DIR = ROOT.parent / "打标结果"
YN = LABEL_DIR / "human_labels_YN.csv"
CORRECTIONS = LABEL_DIR / "human_labels_N_corrections.csv"
OUT_CSV = ROOT / "review" / "human_final.csv"
REPORT = ROOT / "reports" / "agreement.md"
CODEBOOK = yaml.safe_load((ROOT / "codebook.yaml").read_text(encoding="utf-8"))
CACHES = {
    1: ROOT / "data" / "raw" / "pilot_llm.jsonl",
    2: ROOT / "data" / "raw" / "pilot_llm_r2.jsonl",
    3: ROOT / "data" / "raw" / "pilot_llm_r3.jsonl",
}
ITEM_NAMES = {name for names in CODEBOOK["method_items"].values() for name in names} | {
    name for names in CODEBOOK["results_items"].values() for name in names
}
THRESHOLD = CONFIG["agreement"]["kappa_min"]
FINAL_ROUND = {"contribution_audience": 1, "named_framework": 1, "limitations_impact": 1}

SINGLE = {"title_form", "abstract_numbers", "rq_form", "related_organization", "related_gap", "closest_work"}
ITEMS = {"method_report", "results_report"}
UNITS = {"abstract_moves", "intro_moves", "intro_claims", "discussion_moves", "contributions", "design_implications", "game_terms"}
AUDIENCES = ["游戏研究者", "HCI研究者", "开发者或设计师", "玩家", "艺术家"]
COUNT_FIELDS = {
    "limitations_impact": ["count", "with_impact", "with_response"],
    "claim_strength": ["strong", "medium", "cautious"],
    "game_cases": ["count"],
}
CATEGORY_FIELDS = {
    "named_framework": ["present", "defined", "diagram", "compared", "boundary"],
    "game_cases": ["kind"],
}


def load_human() -> pd.DataFrame:
    yn = pd.read_csv(YN, dtype=str, keep_default_na=False, encoding="utf-8-sig")
    fixes = pd.read_csv(CORRECTIONS, dtype=str, keep_default_na=False, encoding="utf-8-sig")
    fixes["index"] = fixes["row"].astype(int) - 2
    for column in ("paper_id", "dimension", "unit_id"):
        if not (yn.loc[fixes["index"], column].values == fixes[column].values).all():
            raise SystemExit(f"修正表的行号和 Y/N 表对不上：{column}")
    yn["verdict"] = yn["human_value"]
    yn["human_final"] = yn["llm_value"].where(yn["verdict"] == "Y", "")
    yn.loc[fixes["index"], "human_final"] = fixes["corrected_value"].values
    yn.loc[yn["verdict"] == "N/A", "human_final"] = ""
    return yn


def load_cache(round_number: int) -> dict:
    path = CACHES[round_number]
    if not path.exists():
        return {}
    cache = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            item = json.loads(line)
            cache[(item["paper_id"], item["dimension"])] = item["result"]
    return cache


def parse(text: str) -> dict:
    try:
        value = json.loads(text)
    except (json.JSONDecodeError, TypeError):
        return {}
    return value if isinstance(value, dict) else {}


def number(value) -> float | None:
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def icc_2_1(a: list[float], b: list[float]) -> float:
    """两位评分者的 ICC(2,1)，绝对一致。"""
    data = np.array([a, b], dtype=float).T
    n, k = data.shape
    if n < 3:
        return float("nan")
    grand = data.mean()
    ss_rows = k * ((data.mean(axis=1) - grand) ** 2).sum()
    ss_cols = n * ((data.mean(axis=0) - grand) ** 2).sum()
    ss_total = ((data - grand) ** 2).sum()
    ms_rows = ss_rows / (n - 1)
    ms_cols = ss_cols / (k - 1)
    ms_error = (ss_total - ss_rows - ss_cols) / ((n - 1) * (k - 1))
    denominator = ms_rows + (k - 1) * ms_error + k * (ms_cols - ms_error) / n
    return float((ms_rows - ms_error) / denominator) if denominator else float("nan")


def kappa(a: list[str], b: list[str]) -> float:
    if len(set(a) | set(b)) < 2:
        return float("nan")
    return float(cohen_kappa_score(a, b))


def item_value(result: dict, name: str) -> str | None:
    for item in result.get("items") or []:
        if str(item.get("name", "")).strip() == name:
            return str(item.get("value", ""))
    return None


def pairs_for(dimension: str, human: pd.DataFrame, cache: dict, round_number: int) -> list[dict]:
    """返回若干个比较项，每项是 {field, kind, model, human}。"""
    rows = human[
        (human["dimension"] == dimension)
        & human["verdict"].isin(["Y", "N"])
        & ~human["human_final"].str.strip().str.lower().isin(["", "missing"])
    ]
    out = []

    def add(field: str, kind: str, model, gold) -> None:
        out.append({"field": field, "kind": kind, "model": model, "human": gold})

    if dimension in UNITS:
        if round_number != 1:
            return []
        for row in rows.itertuples():
            add(dimension, "category", row.llm_value, row.human_final)
        return out
    if dimension in ITEMS:
        for row in rows.itertuples():
            result = cache.get((row.paper_id, dimension))
            if result is None or row.unit_id not in ITEM_NAMES:
                continue
            value = item_value(result, row.unit_id)
            add(dimension, "category", value if value is not None else "missing", row.human_final)
        return out
    for paper_id, group in rows.groupby("paper_id"):
        result = cache.get((paper_id, dimension))
        if result is None:
            continue
        gold = group["human_final"].iloc[0]
        if dimension in SINGLE:
            value = result.get("value", "missing")
            add(dimension, "category", value if isinstance(value, str) else json.dumps(value, ensure_ascii=False), gold)
        elif dimension == "contribution_audience":
            model = set(result.get("values") or []) if isinstance(result.get("values"), list) else set()
            truth = set(gold.split("、")) if gold not in {"missing", ""} else set()
            for audience in AUDIENCES:
                add(f"{dimension}:{audience}", "binary", audience in model, audience in truth)
        else:
            gold_fields = parse(gold)
            if not gold_fields and gold.strip().lower() == "missing":
                continue
            for field in CATEGORY_FIELDS.get(dimension, []):
                if field in gold_fields and str(gold_fields[field]).lower() not in {"", "missing"}:
                    add(f"{dimension}:{field}", "category", str(result.get(field, "missing")), str(gold_fields[field]))
            for field in COUNT_FIELDS.get(dimension, []):
                model, truth = number(result.get(field)), number(gold_fields.get(field))
                if model is not None and truth is not None:
                    add(f"{dimension}:{field}", "count", model, truth)
    return out


def summarize(items: list[dict]) -> dict[str, dict]:
    grouped = defaultdict(list)
    for item in items:
        name = item["field"].split(":")[0] if item["kind"] == "binary" else item["field"]
        grouped[(name, item["kind"])].append(item)
    out = {}
    for (name, kind), group in grouped.items():
        model = [item["model"] for item in group]
        gold = [item["human"] for item in group]
        if kind == "count":
            score = icc_2_1(model, gold)
            agree = float(np.mean([abs(a - b) < 1e-9 for a, b in zip(model, gold)]))
            metric = "ICC"
        else:
            model = [str(value) for value in model]
            gold = [str(value) for value in gold]
            score = kappa(model, gold)
            agree = float(np.mean([a == b for a, b in zip(model, gold)]))
            metric = "κ"
        out[name] = {"n": len(group), "agree": agree, "score": score, "metric": metric}
    return out


def fmt(value: float) -> str:
    return "" if value != value else f"{value:.2f}"


def main() -> None:
    human = load_human()
    human.to_csv(OUT_CSV, index=False, encoding="utf-8-sig")
    dimensions = [spec["id"] for spec in CODEBOOK["llm"] if spec["id"] != "game_intro"]
    results = {}
    for round_number in CACHES:
        cache = load_cache(round_number)
        items = []
        for dimension in dimensions:
            items.extend(pairs_for(dimension, human, cache, round_number))
        results[round_number] = summarize(items)
    rounds = sorted(results)
    names = sorted(set().union(*(results[number] for number in rounds)))
    counts = human["verdict"].value_counts()
    header = " | ".join(f"第 {number} 轮" for number in rounds)
    lines = [
        "# 一致性检验",
        "",
        f"人工结果来自 `{YN.name}`（Y {counts.get('Y', 0)}、N {counts.get('N', 0)}、N/A {counts.get('N/A', 0)}）"
        f"和 `{CORRECTIONS.name}`。合并结果在 `review/human_final.csv`。N/A 和人工值为 missing 的格子不计入。",
        f"分类字段用 Cohen's κ，计数字段用 ICC(2,1)，多选的读者字段按每个选项的有或没有合并算 κ。阈值 {THRESHOLD}。",
        "人工值固定不变，每一轮只重跑上一轮没过的维度。逐句、逐段的维度只跑过第 1 轮。",
        "每格写 κ 或 ICC，括号里是一致率和条数。结论看最终采用的那一轮。",
        "",
        f"| 字段 | 指标 | {header} | 采用 | 结论 |",
        "|---|---|" + "---|" * len(rounds) + "---|---|",
    ]
    table = []
    for name in names:
        dimension = name.split(":")[0]
        chosen = FINAL_ROUND.get(dimension) or max(number for number in rounds if name in results[number])
        final = results[chosen][name]
        score = final["score"]
        status = "无法计算" if score != score else ("通过" if score >= THRESHOLD else "未通过")
        table.append((name, final, chosen, status))
        cells = []
        for number in rounds:
            entry = results[number].get(name)
            cells.append(f"{fmt(entry['score'])}（{fmt(entry['agree'])}，{entry['n']}）" if entry else "")
        lines.append(f"| {name} | {final['metric']} | " + " | ".join(cells) + f" | 第 {chosen} 轮 | {status} |")
    lines += [
        "",
        "`contribution_audience`、`named_framework`、`limitations_impact` 改过之后变差，采用第 1 轮的提示词和结果。",
        "",
        "重要：这两份表主要由另一个 AI 按提示词标注，人工只做了抽查。所以表里的数值是 DeepSeek Flash 和另一个模型之间的一致程度，"
        "不是人工验证。没通过的字段另做人工盲标，见 `review/blind/`。",
        "",
        "注意：核对者是在看过第 1 轮模型答案之后打 Y 或 N 的，标准会向第 1 轮靠拢，第 1 轮的数值可能偏高，",
        "后两轮和第 1 轮的比较也因此不完全公平。挑选采用哪一轮是在同一批 36 篇上做的，数值也会偏乐观。",
        "`game_intro` 不在表里：人工核对用的是第一版表格，当时这个维度全部是 missing，人工都标了 N/A。",
        "`ludography` 改由脚本判断（见 `codebook.yaml`），不再走模型。",
        "",
    ]
    REPORT.write_text("\n".join(lines), encoding="utf-8")
    for name, final, chosen, status in table:
        trail = " ".join(f"r{number}={fmt(results[number][name]['score']) if name in results[number] else '-':>5s}" for number in rounds)
        print(f"{name:34s} {final['metric']:4s} {trail} use=r{chosen} agree={fmt(final['agree'])} n={final['n']} {status}")


if __name__ == "__main__":
    main()
