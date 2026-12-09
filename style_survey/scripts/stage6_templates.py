"""阶段六：按类型统计写法，写模板草稿和范文。

    .venv/bin/python scripts/stage6_templates.py

只用通过一致性检验的维度。比例和中位数都从标注表现算。
未验证的维度不进规则。被拒稿不在 data/self/，获奖列是空的，这两项对比不做。
"""

from __future__ import annotations

import csv
import json
import re
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CONFIG, ROOT  # noqa: E402

CONSENSUS = CONFIG["consensus"]["consensus_min"]
COMMON = CONFIG["consensus"]["common_min"]
MIN_N = CONFIG["sampling"]["min_group_size"]
TYPES = ["EQL", "EQN", "SYS", "TEC", "DES", "THE"]
TYPE_NAME = {
    "EQL": "实证定性", "EQN": "实证定量", "SYS": "系统或工具",
    "TEC": "技术或算法", "DES": "设计或作品", "THE": "理论或概念",
}
MOVES_ABS = ["背景", "问题或缺口", "目标", "方法", "结果", "贡献或意义"]
MOVES_INTRO = ["建立领域", "指出缺口", "研究目标", "研究问题", "方法概述", "贡献", "论文结构"]
MOVES_DISC = ["结果总结", "与文献对话", "理论意义", "设计启示", "向游戏之外推广", "局限", "未来工作", "其他"]
SKELETON = [
    "introduction", "background_or_related_work", "method", "system_or_design",
    "results_or_findings", "framework", "discussion", "implications", "limitations",
    "future_work", "conclusion",
]
SKELETON_NAME = {
    "introduction": "引言", "background_or_related_work": "相关工作或背景", "method": "方法",
    "system_or_design": "系统或设计", "results_or_findings": "结果或发现", "framework": "框架",
    "discussion": "讨论", "implications": "启示", "limitations": "局限",
    "future_work": "未来工作", "conclusion": "结论",
}
UNVALIDATED = ["related_organization", "related_gap", "closest_work", "method_report", "results_report", "game_intro"]


def clip(text: str) -> str:
    return " ".join(str(text).split()[:30])


def quartiles(values: list[float]) -> tuple[int, float, float, float] | None:
    clean = sorted(value for value in values if value is not None)
    if len(clean) < MIN_N:
        return None
    q1, _, q3 = statistics.quantiles(clean, n=4, method="inclusive")
    return len(clean), statistics.median(clean), q1, q3


def num(value) -> float | None:
    if value is None or value == "" or value == "MISSING":
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def shares_of(text: str) -> dict[str, float]:
    found = {}
    for part in text.split(";"):
        part = part.strip()
        if ":" not in part or "/" not in part:
            continue
        name, frac = part.split(":", 1)
        count, total = frac.split("/", 1)
        if int(total):
            found[name.strip()] = int(count) / int(total)
    return found


def top_standards(sequence: str) -> list[str]:
    found = []
    for piece in sequence.split(">"):
        match = re.search(r"\[(.+?)\]", piece)
        if not match:
            continue
        name = match.group(1)
        if name in {"abstract", "other"}:
            continue
        if not found or found[-1] != name:
            found.append(name)
    return found


def abbr_ratio(text: str) -> float | None:
    items = [part for part in text.split(";") if ":" in part]
    if not items:
        return None
    expanded = sum(1 for part in items if part.strip().endswith(":expanded"))
    return expanded / len(items)


def collapse(items: list[str]) -> str:
    out = []
    for item in items:
        if item and (not out or out[-1] != item):
            out.append(item)
    return " → ".join(out)


def paper_features(row: dict, labels: dict) -> dict:
    share = shares_of(row.get("section_share", ""))
    sequence = top_standards(row.get("section_sequence", ""))
    features = {
        "paper_id": row["paper_id"],
        "venue": row["venue"],
        "year": row["year"],
        "type_main": row["type_main"],
        "title": " ".join(row.get("title", "").split()),
        "words": num(row.get("words")),
        "sentence_length_median": num(row.get("sentence_length_median")),
        "figures": num(row.get("figures")),
        "tables": num(row.get("tables")),
        "formulas": num(row.get("formulas")),
        "references": num(row.get("references")),
        "recent_reference_ratio": num(row.get("recent_reference_ratio")),
        "intro_citation_count": num(row.get("intro_citation_count")),
        "intro_first_500_citations": num(row.get("intro_first_500_citations")),
        "ludography": row.get("ludography") or None,
        "abbreviation_expanded_ratio": abbr_ratio(row.get("abbreviations", "")),
        "section_order": sequence,
        "intro_paragraph_citations": row.get("intro_paragraph_citations", ""),
    }
    for name in SKELETON:
        features[f"has_{name}"] = "有" if name in sequence else "没有"
        features[f"share_{name}"] = share.get(name)
    title = labels.get("title_form") or {}
    features["title_form"] = title.get("value") if isinstance(title.get("value"), str) else None
    abstract = labels.get("abstract_moves") or {}
    moves = [item.get("move") for item in abstract.get("sentences") or [] if item.get("move")]
    features["abstract_order"] = collapse(moves) or None
    for move in MOVES_ABS:
        features[f"abs_{move}"] = "有" if move in moves else ("没有" if moves else None)
    features["abstract_numbers"] = (labels.get("abstract_numbers") or {}).get("value")
    intro = labels.get("intro_moves") or {}
    intro_moves = [item.get("move") for item in intro.get("paragraphs") or [] if item.get("move")]
    features["intro_order"] = collapse(intro_moves) or None
    for move in MOVES_INTRO:
        features[f"intro_{move}"] = "有" if move in intro_moves else ("没有" if intro_moves else None)
    claims = (labels.get("intro_claims") or {}).get("sentences") or []
    claim_rows = [item for item in claims if "claim" in item]
    claimed = [item for item in claim_rows if item.get("claim") is True]
    features["intro_claim_cited_ratio"] = (
        sum(1 for item in claimed if item.get("cited") is True) / len(claimed) if claimed else None
    )
    features["rq_form"] = (labels.get("rq_form") or {}).get("value")
    contrib = labels.get("contributions") or {}
    features["contribution_count"] = num(contrib.get("count")) if contrib.get("items") or contrib.get("count") is not None else None
    audience = (labels.get("contribution_audience") or {}).get("values") or []
    if isinstance(audience, list) and (labels.get("contribution_audience") or {}).get("values") is not None:
        named = [name for name in audience if name != "没有写明"]
        features["audience_named"] = "有" if named else "没有"
        for name in ["游戏研究者", "HCI研究者", "开发者或设计师", "玩家", "艺术家"]:
            features[f"audience_{name}"] = "有" if name in audience else "没有"
    discussion = labels.get("discussion_moves") or {}
    disc_moves = [item.get("move") for item in discussion.get("paragraphs") or [] if item.get("move")]
    for move in MOVES_DISC:
        features[f"disc_{move}"] = "有" if move in disc_moves else ("没有" if disc_moves else None)
    framework = labels.get("named_framework") or {}
    if framework.get("present") in {"有", "没有"}:
        features["framework_present"] = framework["present"]
        if framework["present"] == "有":
            for key in ("defined", "compared", "boundary"):
                features[f"framework_{key}"] = framework.get(key) if framework.get(key) in {"有", "没有"} else None
    implications = labels.get("design_implications") or {}
    features["design_count"] = num(implications.get("count"))
    specs = [num(item.get("specificity")) for item in implications.get("items") or []]
    specs = [value for value in specs if value is not None]
    features["design_specificity_median"] = statistics.median(specs) if specs else None
    features["design_present"] = None if features["design_count"] is None else ("有" if features["design_count"] > 0 else "没有")
    game = labels.get("game_cases") or {}
    features["game_kind"] = game.get("kind") if game.get("kind") not in {None, "", "missing"} else None
    features["game_count"] = num(game.get("count"))
    terms = (labels.get("game_terms") or {}).get("terms") or []
    hows = [item.get("how") for item in terms if item.get("how")]
    features["game_term_explained_ratio"] = (
        sum(1 for how in hows if how != "不解释") / len(hows) if hows else None
    )
    strength = labels.get("claim_strength") or {}
    if all(num(strength.get(key)) is not None for key in ("strong", "medium", "cautious")):
        features["claim_cautious"] = num(strength["cautious"])
        ranked = {"强": num(strength["strong"]), "中等": num(strength["medium"]), "保守": num(strength["cautious"])}
        features["claim_mode"] = max(ranked, key=ranked.get)
    limits = labels.get("limitations_impact") or {}
    features["limitation_count"] = num(limits.get("count"))
    features["limitation_present"] = None if features["limitation_count"] is None else ("有" if features["limitation_count"] > 0 else "没有")
    features["_labels"] = labels
    return features


def load_papers() -> list[dict]:
    selected = {row["paper_id"]: row for row in csv.DictReader((ROOT / "data" / "corpus_selected.csv").open(encoding="utf-8"))}
    metrics = {row["paper_id"]: row for row in csv.DictReader((ROOT / "data" / "metrics_script.csv").open(encoding="utf-8"))}
    papers = []
    for path in sorted((ROOT / "annotations" / "full").glob("*.json")):
        document = json.loads(path.read_text(encoding="utf-8"))
        paper_id = document["paper_id"]
        meta = selected.get(paper_id, {})
        metric = metrics.get(paper_id, {})
        row = {
            "paper_id": paper_id,
            "venue": metric.get("venue") or meta.get("venue", ""),
            "year": metric.get("year") or meta.get("year", ""),
            "type_main": document.get("type_main") or meta.get("type_main", ""),
            "title": meta.get("title", ""),
            **{key: metric.get(key, "") for key in metric},
        }
        papers.append(paper_features(row, document["labels"]))
    return papers


def write_metrics(papers: list[dict]) -> None:
    skip = {"_labels", "section_order"}
    fields = [key for key in papers[0] if key not in skip]
    path = ROOT / "data" / "metrics.csv"
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        for paper in papers:
            row = {key: paper.get(key, "") for key in fields}
            row["section_order"] = " > ".join(paper["section_order"])
            if "section_order" not in fields:
                pass
            writer.writerow({key: ("" if row[key] is None else row[key]) for key in fields})
    # 章节顺序另存，避免和数值列搅在一起
    order_path = ROOT / "data" / "section_orders.csv"
    with order_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["paper_id", "type_main", "venue", "section_order"])
        writer.writeheader()
        for paper in papers:
            writer.writerow({
                "paper_id": paper["paper_id"], "type_main": paper["type_main"], "venue": paper["venue"],
                "section_order": " > ".join(paper["section_order"]),
            })


def values(papers: list[dict], key: str) -> list:
    return [paper.get(key) for paper in papers]


def cat_rules(papers: list[dict], key: str, label: str) -> list[dict]:
    present = [value for value in values(papers, key) if value not in {None, "", "missing"}]
    if len(present) < MIN_N:
        return []
    counts = Counter(present)
    rules = []
    for choice, count in counts.most_common():
        ratio = count / len(present)
        if ratio < COMMON:
            continue
        rules.append({
            "key": key, "label": label, "choice": str(choice), "n": len(present),
            "count": count, "ratio": ratio,
            "level": "共识" if round(ratio, 2) >= CONSENSUS else "常见",
        })
    return rules


def fmt_ratio(rule: dict) -> str:
    return f"{rule['ratio']:.0%}（{rule['count']}/{rule['n']}）"


def fmt_q(stats: tuple[int, float, float, float] | None, digits: int = 0) -> str:
    if not stats:
        return ""
    n, mid, q1, q3 = stats
    spec = f"{{:.{digits}f}}"
    return f"中位数 {spec.format(mid)}，四分位 {spec.format(q1)}–{spec.format(q3)}（n={n}）"


def numeric_line(papers: list[dict], key: str, label: str, digits: int = 0) -> str:
    stats = quartiles([num(value) if not isinstance(value, float) else value for value in values(papers, key)])
    # values are already float or None
    stats = quartiles([value if isinstance(value, (int, float)) else None for value in values(papers, key)])
    text = fmt_q(stats, digits)
    return f"- {label}：{text}" if text else ""


def venue_notes(papers: list[dict], keys: list[tuple[str, str]]) -> list[str]:
    notes = []
    by_venue = defaultdict(list)
    for paper in papers:
        by_venue[paper["venue"]].append(paper)
    usable = {venue: group for venue, group in by_venue.items() if len(group) >= MIN_N}
    if len(usable) < 2:
        return ["这一类型里，样本达到 3 篇的会议不足两个，不做会议对比。"]
    for key, label in keys:
        rates = {}
        for venue, group in usable.items():
            present = [paper.get(key) for paper in group if paper.get(key) not in {None, "", "missing"}]
            if len(present) < MIN_N:
                continue
            rates[venue] = Counter(present)
        if len(rates) < 2:
            continue
        # 比较各会议的最高比例之差，只报告差距至少 30 个百分点的取值
        choices = {choice for counts in rates.values() for choice in counts}
        for choice in choices:
            pair = {}
            for venue, counts in rates.items():
                total = sum(counts.values())
                pair[venue] = counts[choice] / total
            high = max(pair, key=pair.get)
            low = min(pair, key=pair.get)
            if pair[high] - pair[low] < 0.30:
                continue
            notes.append(
                f"{label}取「{choice}」：{high} {pair[high]:.0%}，{low} {pair[low]:.0%}（两边都至少 3 篇，差 {pair[high] - pair[low]:.0%}）。"
            )
    return notes or ["达到 3 篇的会议之间，没有哪一项写法相差到 30 个百分点。"]


def composition(papers: list[dict]) -> str:
    counts = Counter(paper["venue"] for paper in papers)
    return "、".join(f"{venue} {count}" for venue, count in counts.most_common())


def dominant(papers: list[dict]) -> str:
    counts = Counter(paper["venue"] for paper in papers)
    venue, count = counts.most_common(1)[0]
    if count / len(papers) >= 0.5:
        return f"{venue} 占了这一类的 {count}/{len(papers)}，下面的比例受这个会影响比较大。"
    return ""


CATEGORIES = [
    ("title_form", "标题形式"),
    ("abstract_numbers", "摘要里有具体数字"),
    ("rq_form", "研究问题形式"),
    ("framework_present", "提出命名的框架或概念"),
    ("framework_defined", "框架有定义（只在提出了框架的论文里）"),
    ("framework_compared", "框架和已有工作对比"),
    ("framework_boundary", "框架写了边界"),
    ("game_kind", "游戏材料的类型"),
    ("ludography", "单独的游戏引用列表"),
    ("design_present", "有设计启示"),
    ("limitation_present", "写了局限"),
    ("claim_mode", "论断强度里比例最高的一档"),
    ("audience_named", "贡献点名了读者"),
    ("audience_游戏研究者", "贡献点名游戏研究者"),
    ("audience_HCI研究者", "贡献点名 HCI 研究者"),
    ("audience_开发者或设计师", "贡献点名开发者或设计师"),
    ("audience_玩家", "贡献点名玩家"),
    ("disc_向游戏之外推广", "讨论里有向游戏之外推广"),
    ("disc_局限", "讨论里有局限段"),
    ("disc_设计启示", "讨论里有设计启示段"),
    ("disc_与文献对话", "讨论里有与文献对话"),
    ("intro_指出缺口", "引言里指出缺口"),
    ("intro_研究目标", "引言里写研究目标"),
    ("intro_贡献", "引言里写贡献"),
    ("intro_论文结构", "引言里有论文结构段"),
    ("abs_背景", "摘要里有背景"),
    ("abs_问题或缺口", "摘要里有问题或缺口"),
    ("abs_目标", "摘要里有目标"),
    ("abs_方法", "摘要里有方法"),
    ("abs_结果", "摘要里有结果"),
    ("abs_贡献或意义", "摘要里有贡献或意义"),
]
for _name in SKELETON:
    CATEGORIES.append((f"has_{_name}", f"有独立的{SKELETON_NAME[_name]}章节"))


def rules_for(papers: list[dict]) -> list[dict]:
    found = []
    for key, label in CATEGORIES:
        found.extend(cat_rules(papers, key, label))
    return found


def skeleton_table(papers: list[dict]) -> list[str]:
    lines = ["| 标准段 | 有独立章节 | 篇幅占全文 |", "|---|---|---|"]
    for name in SKELETON:
        present = [paper.get(f"has_{name}") for paper in papers if paper.get(f"has_{name}")]
        has = sum(1 for value in present if value == "有")
        stats = quartiles([paper.get(f"share_{name}") for paper in papers if paper.get(f"has_{name}") == "有"])
        share = fmt_q(stats, 2) if stats else "有独立章节的不足 3 篇"
        lines.append(f"| {SKELETON_NAME[name]} | {has}/{len(present) or len(papers)} | {share} |")
    return lines


def pick_exemplars(papers: list[dict], rules: list[dict]) -> list[dict]:
    consensus = [rule for rule in rules if rule["level"] == "共识"]
    def score(paper: dict) -> int:
        return sum(1 for rule in consensus if paper.get(rule["key"]) == rule["choice"])
    ranked = sorted(papers, key=score, reverse=True)
    chosen, seen = [], set()
    for paper in ranked:
        if paper["venue"] in seen:
            continue
        chosen.append(paper)
        seen.add(paper["venue"])
        if len(chosen) == 3:
            return chosen
    for paper in ranked:
        if paper not in chosen:
            chosen.append(paper)
        if len(chosen) == 3:
            break
    return chosen


def exemplar_text(paper: dict) -> list[str]:
    labels = paper["_labels"]
    lines = [
        f"### {paper['venue']} {paper['year']} · {paper['title']}",
        "",
        f"摘要语步：{paper.get('abstract_order') or '没有抽出摘要句子'}。",
        f"引言语步：{paper.get('intro_order') or '没有抽出引言段落'}。引言各段引用数：{paper.get('intro_paragraph_citations') or '没有'}。",
        f"游戏材料：{paper.get('game_kind') or '没有判断'}，{paper.get('game_count') if paper.get('game_count') is not None else '没有'} 款。游戏引用列表：{paper.get('ludography') or '没有判断'}。",
    ]
    evidence = ""
    for key in ("named_framework", "design_implications", "rq_form"):
        blob = labels.get(key) or {}
        evidence = blob.get("evidence") or ""
        if not evidence and blob.get("items"):
            evidence = (blob["items"][0] or {}).get("evidence") or ""
        if evidence:
            break
    if evidence:
        lines.append(f"原文片段：{clip(evidence)}")
    lines.append("结果段的逐句功能没有写进范文。结果写法没有通过一致性检验，不能给每句指派功能。")
    lines.append("")
    return lines


def checklist(rules: list[dict]) -> list[str]:
    lines = []
    for rule in rules:
        if rule["level"] != "共识":
            continue
        if rule["choice"] in {"没有", "缺失"}:
            continue
        lines.append(f"- [ ] {rule['label']}：{rule['choice']}（{fmt_ratio(rule)}）")
    return lines or ["- 这一类没有达到 70% 的正面写法。"]


def template(type_name: str, papers: list[dict], rules: list[dict], venue_lines: list[str]) -> str:
    consensus = [rule for rule in rules if rule["level"] == "共识"]
    common = [rule for rule in rules if rule["level"] == "常见"]
    lines = [
        f"# {type_name} · {TYPE_NAME[type_name]}",
        "",
        f"样本 {len(papers)} 篇：{composition(papers)}。",
        dominant(papers),
        "每条规则后面的比例来自这批评注，不是全体投稿。一致性检验比的是两个模型，不是人工盲标，所以这里写的是中稿开放全文里两个模型都认的写法。",
        "",
        "## 章节骨架",
        "",
        "篇幅是中位数和四分位，不是必须卡死的字数。",
        "",
        *skeleton_table(papers),
        "",
        "## 共识写法和常见写法",
        "",
        "共识是这一写法达到 70%，常见是 40% 到 70%。低于 40% 的不写。",
        "",
    ]
    if consensus:
        lines.append("**共识**")
        lines.append("")
        for rule in consensus:
            lines.append(f"- {rule['label']}：{rule['choice']}，{fmt_ratio(rule)}。")
        lines.append("")
    if common:
        lines.append("**常见**")
        lines.append("")
        for rule in common:
            lines.append(f"- {rule['label']}：{rule['choice']}，{fmt_ratio(rule)}。")
        lines.append("")
    lines += ["## 数量", ""]
    for key, label, digits in [
        ("words", "全文词数", 0),
        ("references", "参考文献条数", 0),
        ("recent_reference_ratio", "近三年参考文献比例", 2),
        ("figures", "图的数量", 0),
        ("tables", "表的数量", 0),
        ("sentence_length_median", "句子长度中位数（词）", 0),
        ("intro_citation_count", "引言里的引用数", 0),
        ("contribution_count", "贡献条数", 0),
        ("design_count", "设计启示条数", 0),
        ("limitation_count", "局限条数", 0),
        ("intro_claim_cited_ratio", "引言论断句里带引用的比例", 2),
        ("claim_cautious", "保守论断的比例", 2),
        ("game_term_explained_ratio", "游戏术语里有解释的比例", 2),
        ("abbreviation_expanded_ratio", "缩写首次出现时给出全称的比例", 2),
    ]:
        line = numeric_line(papers, key, label, digits)
        if line:
            lines.append(line)
    lines += ["", "## 会议差异", ""]
    lines.extend(f"- {line}" for line in venue_lines)
    lines += ["", "## 自查清单", "", "只列达到 70% 的写法。", "", *checklist(rules)]
    lines += [
        "",
        "## 待讨论",
        "",
        "方法报告、结果报告、相关工作的组织方式和缺口、最接近的已有工作、游戏介绍方式，这几项没有通过一致性检验，不写成规则。",
        "命名框架有没有示意图、局限有没有写对结论的影响和应对，也没有通过，不写成规则。",
        "获奖标记是空的，没有做获奖和普通中稿的对比。被拒稿还没放进 `data/self/`，没有做百分位对照。",
        "",
    ]
    return "\n".join(line for line in lines if line is not None)


def boxplots(papers: list[dict]) -> None:
    out = ROOT / "figures"
    out.mkdir(parents=True, exist_ok=True)
    fields = [
        ("words", "Words"),
        ("references", "References"),
        ("sentence_length_median", "Median sentence length"),
        ("intro_citation_count", "Introduction citations"),
        ("design_count", "Design implications"),
        ("limitation_count", "Limitations"),
    ]
    for key, label in fields:
        data, names = [], []
        for type_name in TYPES:
            group = [paper[key] for paper in papers if paper["type_main"] == type_name and isinstance(paper.get(key), (int, float))]
            if len(group) < MIN_N:
                continue
            data.append(group)
            names.append(type_name)
        if not data:
            continue
        figure, axis = plt.subplots(figsize=(7, 4))
        axis.boxplot(data, tick_labels=names, showfliers=False)
        axis.set_title(label)
        axis.set_ylabel(label)
        figure.tight_layout()
        figure.savefig(out / f"{key}.png", dpi=120)
        plt.close(figure)


def style_report(papers: list[dict], by_type: dict[str, list[dict]], all_rules: dict[str, list[dict]]) -> str:
    counts = Counter((paper["venue"], paper["type_main"]) for paper in papers)
    lines = [
        "# 写法调查",
        "",
        f"进入统计的论文 {len(papers)} 篇，是入选并且正文可读的那些。累计费用见 `logs/llm_cost.csv`。",
        "",
        "## 数据概况",
        "",
        "| 会议 | " + " | ".join(TYPES) + " |",
        "|---|" + "---|" * len(TYPES),
    ]
    venues = sorted({paper["venue"] for paper in papers})
    for venue in venues:
        cells = [str(counts[(venue, type_name)]) for type_name in TYPES]
        lines.append(f"| {venue} | " + " | ".join(cells) + " |")
    lines += [
        "",
        "DiGRA 和 ISEA 的全文来自它们自己的公开论文集，篇数多。CHI、CHI PLAY、UIST 有一批开放链接实际没有下到正文，所以这几会在表里偏少。模板里的比例会被全文好拿的会议拉高。",
        "获奖列是空的。`data/self/` 里没有被拒稿。",
        "",
        "## 各维度",
        "",
        "下面每个表是该写法在这一类型里的最高比例。共识 ≥ 70%，常见 40%–70%。完整清单在 `templates/`。",
        "",
    ]
    for key, label in [
        ("title_form", "标题形式"), ("rq_form", "研究问题形式"), ("framework_present", "命名框架"),
        ("game_kind", "游戏材料"), ("abstract_numbers", "摘要数字"), ("limitation_present", "写了局限"),
        ("design_present", "设计启示"), ("claim_mode", "论断强度的主档"),
    ]:
        lines += [f"### {label}", "", "| 类型 | n | 最高的取值 | 比例 | 档 |", "|---|---|---|---|---|"]
        for type_name in TYPES:
            rules = [rule for rule in all_rules[type_name] if rule["key"] == key]
            if not rules:
                lines.append(f"| {type_name} | {len(by_type[type_name])} |  |  | 没有达到 40% |")
                continue
            top = rules[0]
            lines.append(f"| {type_name} | {top['n']} | {top['choice']} | {top['ratio']:.0%} | {top['level']} |")
        lines.append("")
    lines += [
        "数量只报中位数。全文词数、参考文献、句子长度、引言引用、设计启示条数、局限条数的箱线图在 `figures/`，图里没有画离群点。",
        "",
        "## 会议差异",
        "",
        "只比较同一类型里至少有 3 篇的会议，而且只写下相差至少 30 个百分点的取值。细节在各类型模板的「会议差异」一节。",
        "",
        "## 获奖对比",
        "",
        "没有获奖标记，这一节空着。",
        "",
        "## 对照稿",
        "",
        "被拒稿不在 `data/self/`，没有百分位。",
        "",
        "## CHI 子集",
        "",
        "配置里的对应关系只包括通过检验的指标：引言论断句的引用比例归到正确性；设计启示、讨论里向游戏之外推广归到重要性；缩写给全称、游戏术语有解释归到清晰度。新颖性要靠「最接近的已有工作」，结果段结构要靠结果报告，这两项没通过检验，不放进来。",
        "",
    ]
    chi_venues = ["CHI", "CHI PLAY", "FDG"]
    lines.append("| 会议 | 篇数 | 论断句带引用的中位数 | 有设计启示 | 讨论推广到游戏之外 | 缩写给全称的中位数 | 术语有解释的中位数 |")
    lines.append("|---|---|---|---|---|---|---|")
    for venue in chi_venues:
        group = [paper for paper in papers if paper["venue"] == venue]
        cited = quartiles([paper.get("intro_claim_cited_ratio") for paper in group])
        design = [paper.get("design_present") for paper in group if paper.get("design_present")]
        beyond = [paper.get("disc_向游戏之外推广") for paper in group if paper.get("disc_向游戏之外推广")]
        abbr = quartiles([paper.get("abbreviation_expanded_ratio") for paper in group])
        terms = quartiles([paper.get("game_term_explained_ratio") for paper in group])
        design_rate = f"{sum(1 for value in design if value == '有')}/{len(design)}" if design else ""
        beyond_rate = f"{sum(1 for value in beyond if value == '有')}/{len(beyond)}" if beyond else ""
        lines.append(
            f"| {venue} | {len(group)} | {fmt_q(cited, 2)} | {design_rate} | {beyond_rate} | {fmt_q(abbr, 2)} | {fmt_q(terms, 2)} |"
        )
    lines += [
        "",
        "这三行是三个会各自的全部类型混在一起，只作描述。格子里很多类型不足 3 篇，不能拆成类型规则。",
        "",
        "## 局限",
        "",
        "样本全是已经发表的开放全文，看不到被拒的稿子，所以只能描述中稿长什么样，不能说这样写就会中。",
        "一致性阈值是用另一个模型的标注校准的，人工盲标还没做。模板里的规则是两个模型的一致部分。",
        "开放全文在会议之间不均衡。ACM 上的论文有一批没有下到正文，DiGRA 和 ISEA 占比高。",
        "方法、结果、相关工作这几块本来是模板的核心，但没通过一致性检验，这版模板里空着。",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    papers = load_papers()
    write_metrics(papers)
    by_type = {type_name: [paper for paper in papers if paper["type_main"] == type_name] for type_name in TYPES}
    all_rules = {type_name: rules_for(group) for type_name, group in by_type.items()}
    template_dir = ROOT / "templates"
    exemplar_dir = ROOT / "reports" / "exemplars"
    template_dir.mkdir(parents=True, exist_ok=True)
    exemplar_dir.mkdir(parents=True, exist_ok=True)
    compare_keys = [(key, label) for key, label in CATEGORIES if key in {
        "title_form", "rq_form", "framework_present", "game_kind", "abstract_numbers",
        "design_present", "limitation_present", "has_background_or_related_work", "has_method", "has_results_or_findings",
    }]
    for type_name, group in by_type.items():
        rules = all_rules[type_name]
        text = template(type_name, group, rules, venue_notes(group, compare_keys))
        (template_dir / f"{type_name}.md").write_text(text, encoding="utf-8")
        exemplars = pick_exemplars(group, rules)
        body = [f"# {type_name} · {TYPE_NAME[type_name]} 范文", "", "优先选符合这一类共识写法较多、并且会议不重复的论文。原文每处不超过 30 个词。", ""]
        for paper in exemplars:
            body.extend(exemplar_text(paper))
        (exemplar_dir / f"{type_name}.md").write_text("\n".join(body), encoding="utf-8")
    # 六种类型都达到共识的写法
    common_lines = ["# 六种类型都达到共识的写法", "", f"共识阈值 {CONSENSUS:.0%}。某一写法要在六种类型里都达到这个比例才写在这里。", ""]
    index = defaultdict(dict)
    for type_name, rules in all_rules.items():
        for rule in rules:
            if rule["level"] == "共识":
                index[(rule["key"], rule["choice"])][type_name] = rule
    shared = []
    for (key, choice), group in index.items():
        if set(group) == set(TYPES):
            shared.append((key, choice, group))
    if not shared:
        common_lines.append("没有一条写法在六种类型里都达到 70%。各类型自己的共识写在对应模板里。")
    for key, choice, group in shared:
        label = group[TYPES[0]]["label"]
        detail = "；".join(f"{type_name} {fmt_ratio(group[type_name])}" for type_name in TYPES)
        common_lines.append(f"- {label}：{choice}。{detail}。")
    common_lines += ["", "低于这个标准的，包括只在部分类型里成立的，不收进通用模板。", ""]
    (template_dir / "common.md").write_text("\n".join(common_lines), encoding="utf-8")
    boxplots(papers)
    report = style_report(papers, by_type, all_rules)
    (ROOT / "reports" / "style_survey.md").write_text(report, encoding="utf-8")
    print(f"papers {len(papers)}")
    for type_name in TYPES:
        consensus = sum(1 for rule in all_rules[type_name] if rule["level"] == "共识")
        print(type_name, len(by_type[type_name]), "consensus", consensus)


if __name__ == "__main__":
    main()
