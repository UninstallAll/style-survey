"""阶段四：抽验证集，并用 DeepSeek Flash 标编码本里的模型维度。

    .venv/bin/python scripts/stage4_pilot.py

已完成的标注缓存在 data/raw/pilot_llm.jsonl。结束后写
review/pilot_review.md 和 review/human_labels.csv。
"""

from __future__ import annotations

import csv
import json
import random
import re
import sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import yaml
from lxml import etree

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CONFIG, ROOT  # noqa: E402
from llm import CostAlert, complete  # noqa: E402

CODEBOOK = yaml.safe_load((ROOT / "codebook.yaml").read_text(encoding="utf-8"))
SECTIONS = ROOT / "data" / "sections"
CACHE = ROOT / "data" / "raw" / "pilot_llm.jsonl"
PILOT = ROOT / "data" / "pilot_set.csv"
REVIEW = ROOT / "review" / "pilot_review.md"
LABELS = ROOT / "review" / "human_labels.csv"
WORKERS = 6
TASK_PREFIX = "pilot"
SYSTEM = (
    "你是论文写法标注员。只根据给定文本判断，不要用对这篇论文的记忆补充。"
    "文本为 MISSING 时，取值写 missing，证据留空。证据必须是原文里连续的片段，不超过 30 个英文词。"
    "只输出 JSON。"
)


def sentences(text: str) -> list[str]:
    return [part.strip() for part in re.split(r"(?<=[.!?])\s+", text.strip()) if len(part.split()) > 3]


def clip(text: str) -> str:
    return " ".join(str(text).split()[:30])


def load_doc(paper_id: str) -> dict:
    return json.loads((SECTIONS / f"{paper_id.replace(':', '_')}.json").read_text(encoding="utf-8"))


TITLE_HINTS = {
    "background_or_related_work": ("related work", "background", "prior work", "literature", "motivation"),
    "abstract": ("abstract",),
    "introduction": ("introduction",),
    "results_or_findings": ("result", "evaluation", "finding"),
    "discussion": ("discussion",),
    "limitations": ("limitation",),
    "future_work": ("future work",),
    "conclusion": ("conclusion",),
    "implications": ("implication",),
    "method": ("method", "methodology"),
    "system_or_design": ("implementation",),
    "framework": ("framework",),
}


def section_text(section: dict) -> str:
    body = " ".join(section["paragraphs"])
    title = section.get("title") or section.get("standard") or ""
    return f"## {title}\n{body}" if body.strip() else ""


def gather(doc: dict, standard: set[str] | None, limit: int = 7000) -> str:
    chunks = []
    if standard is None:
        for section in doc["sections"]:
            if section.get("title"):
                body = " ".join(section["paragraphs"])[:500]
                chunks.append(f"## {section['title']}\n{body}")
    else:
        for section in doc["sections"]:
            if section.get("standard") in standard:
                text = section_text(section)
                if text:
                    chunks.append(text)
        if not chunks:
            hints = [hint for name in standard for hint in TITLE_HINTS.get(name, ())]
            for section in doc["sections"]:
                title = (section.get("title") or "").lower()
                if any(hint in title for hint in hints):
                    text = section_text(section)
                    if text:
                        chunks.append(text)
    text = "\n\n".join(chunks)
    if not text.strip():
        # DiGRA 的 extended abstract 往往没有分节，正文全在这一段里
        for section in doc["sections"]:
            if "extended abstract" in (section.get("title") or "").lower():
                text = section_text(section)
                break
    if not text.strip():
        return "MISSING"
    return text[:limit]


def paragraphs(doc: dict, standard: set[str], cap: int = 12) -> list[str]:
    found = []
    for section in doc["sections"]:
        if section.get("standard") in standard:
            found.extend(paragraph for paragraph in section["paragraphs"] if len(paragraph.split()) > 8)
    if not found:
        for section in doc["sections"]:
            if "extended abstract" in (section.get("title") or "").lower():
                found.extend(paragraph for paragraph in section["paragraphs"] if len(paragraph.split()) > 8)
                break
    return found[:cap]


def figure_captions(paper_id: str, limit: int = 2500) -> str:
    path = ROOT / "data" / "tei" / f"{paper_id.replace(':', '_')}.tei.xml"
    if not path.exists():
        return "MISSING"
    root = etree.parse(str(path))
    captions = []
    for figure in root.xpath("//t:figure", namespaces={"t": "http://www.tei-c.org/ns/1.0"}):
        text = " ".join(" ".join(figure.xpath("./t:head//text() | ./t:figDesc//text()", namespaces={"t": "http://www.tei-c.org/ns/1.0"})).split())
        if text:
            captions.append(text)
    return "\n".join(captions)[:limit] or "没有图注"


def related_input(doc: dict, row: dict) -> str:
    text = gather(doc, {"background_or_related_work"}, 9000)
    if text != "MISSING":
        return text
    intro = gather(doc, {"introduction"}, 6000)
    if intro == "MISSING":
        return "MISSING"
    return "（这篇论文没有独立的相关工作或背景章节，以下是引言。）\n" + intro


INPUTS = {
    "title": lambda doc, row: row["title"],
    "abstract": lambda doc, row: gather(doc, {"abstract"}, 4000),
    "introduction": lambda doc, row: gather(doc, {"introduction"}),
    "related": related_input,
    "method": lambda doc, row: gather(doc, {"method", "system_or_design", "framework"}),
    "method_full": lambda doc, row: gather(doc, {"method", "system_or_design", "framework", "results_or_findings"}, 14000),
    "results": lambda doc, row: gather(doc, {"results_or_findings"}),
    "results_full": lambda doc, row: gather(doc, {"results_or_findings", "discussion"}, 12000),
    "discussion": lambda doc, row: gather(doc, {"discussion", "implications", "limitations", "future_work", "conclusion"}),
    "all_body": lambda doc, row: gather(doc, None, 9000),
}

ROUND = 1
for _index, _arg in enumerate(sys.argv):
    if _arg == "--round":
        ROUND = int(sys.argv[_index + 1])
REVISED_BY_ROUND = {
    2: {"title_form", "rq_form", "related_organization", "related_gap", "closest_work", "contribution_audience",
        "method_report", "results_report", "game_cases", "limitations_impact", "named_framework"},
    3: {"title_form", "rq_form", "related_organization", "related_gap", "closest_work",
        "method_report", "results_report", "game_cases", "limitations_impact", "named_framework"},
}
REVISED = REVISED_BY_ROUND.get(ROUND, set())
if ROUND > 1:
    CACHE = ROOT / "data" / "raw" / f"pilot_llm_r{ROUND}.jsonl"


def choose_pilot(papers: list[dict]) -> list[dict]:
    if PILOT.exists():
        wanted = {row["paper_id"] for row in csv.DictReader(PILOT.open(encoding="utf-8"))}
        return [row for row in papers if row["paper_id"] in wanted]
    rng = random.Random(CONFIG["seed"])
    per_type = CONFIG["sampling"]["pilot_per_type"]
    grouped = defaultdict(list)
    for row in papers:
        grouped[row["type_main"]].append(row)
    picked = []
    for type_name in sorted(grouped):
        by_venue = defaultdict(list)
        for row in grouped[type_name]:
            by_venue[row["venue"]].append(row)
        venues = sorted(by_venue)
        rng.shuffle(venues)
        for venue in venues:
            rng.shuffle(by_venue[venue])
        while len([row for row in picked if row["type_main"] == type_name]) < per_type and any(by_venue.values()):
            for venue in venues:
                if by_venue[venue] and len([row for row in picked if row["type_main"] == type_name]) < per_type:
                    picked.append(by_venue[venue].pop())
    PILOT.parent.mkdir(parents=True, exist_ok=True)
    with PILOT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["paper_id", "venue", "year", "type_main", "title"])
        writer.writeheader()
        writer.writerows({key: row[key] for key in writer.fieldnames} for row in picked)
    return picked


def ask(dimension: str, paper_id: str, user: str, required: str) -> dict:
    for _ in range(2):
        result = complete(f"{TASK_PREFIX}:{dimension}", paper_id, SYSTEM, user, max_tokens=900)
        if isinstance(result, dict) and required in result:
            return result
    return {"error": "无法解析", required: "missing"}


def jobs_for(row: dict, doc: dict) -> list[tuple[str, str]]:
    """返回 (dimension, user_message)。"""
    type_name = row["type_main"]
    method_items = "、".join(CODEBOOK["method_items"][type_name])
    result_items = "、".join(CODEBOOK["results_items"][type_name])
    abstract = INPUTS["abstract"](doc, row)
    abstract_sents = sentences(abstract) if abstract != "MISSING" else []
    intro_paras = paragraphs(doc, {"introduction"})
    intro_sents = sentences(INPUTS["introduction"](doc, row))[:20]
    disc_paras = paragraphs(doc, {"discussion", "implications", "limitations", "future_work", "conclusion"})
    specs = []

    def add(dimension: str, body: str) -> None:
        specs.append((dimension, body))

    add("title_form", f"标题：{row['title']}\n判断形式，取值只能是：陈述句、问句、引语加副标题、系统名加副标题、名词短语。\n"
        "规则只看标题开头到第一个冒号或句点之前的主标题，依次判断：主标题本身就是一个专有名称（系统、工具、游戏、作品、表演、实验室的名字，包括新造词和带缩写的名称），取系统名加副标题；"
        "主标题是口语化的话、第一或第二人称的句子、或带引号的话，取引语加副标题；主标题是带谓语动词、表达一个结论的完整句子，取陈述句；以疑问词开头或以问号结尾，取问句；"
        "其余取名词短语，包括动名词短语和以 The 开头的普通名词短语，即使副标题里出现了系统名。"
        "\nJSON：{\"value\":\"\",\"evidence\":\"\"}")
    add("abstract_moves", "给每句标一个语步，取值只能是：背景、问题或缺口、目标、方法、结果、贡献或意义。\n"
        + ("\n".join(f"s{i}: {text}" for i, text in enumerate(abstract_sents, 1)) or "MISSING")
        + "\nJSON：{\"sentences\":[{\"id\":\"s1\",\"move\":\"\",\"evidence\":\"\"}]}")
    add("abstract_numbers", f"摘要是否出现具体数字。取值只能是有或没有。\n{abstract}\nJSON：{{\"value\":\"\",\"evidence\":\"\"}}")
    add("intro_moves", "给每段标一个主要语步，取值只能是：建立领域、指出缺口、研究目标、研究问题、方法概述、贡献、论文结构。\n"
        + ("\n".join(f"p{i}: {text[:700]}" for i, text in enumerate(intro_paras, 1)) or "MISSING")
        + "\nJSON：{\"paragraphs\":[{\"id\":\"p1\",\"move\":\"\",\"evidence\":\"\"}]}")
    add("intro_claims", "判断每句是不是需要证据才能成立的论断，以及这句里有没有引用标记。\n"
        + ("\n".join(f"s{i}: {text}" for i, text in enumerate(intro_sents, 1)) or "MISSING")
        + "\nJSON：{\"sentences\":[{\"id\":\"s1\",\"claim\":true,\"cited\":false,\"evidence\":\"\"}]}")
    rq_text = INPUTS["introduction"](doc, row)
    method_head = INPUTS["method"](doc, row)
    if method_head != "MISSING":
        rq_text = (rq_text if rq_text != "MISSING" else "") + "\n\n## 方法章节开头\n" + method_head[:2500]
    add("rq_form", "研究问题以什么形式出现。取值只能是：显式编号、目标陈述、假设、没有。\n"
        "规则：出现 RQ1、RQ2 或成列的研究问题（哪怕只有一个带编号或单独列出的问题），取显式编号；"
        "出现 H1 或明确的假设，取假设；只用 we aim to、this paper investigates、our goal is 这类句子说明要做什么，取目标陈述；都没有才取没有。\n"
        f"{rq_text}\nJSON：{{\"value\":\"\",\"where\":\"\",\"evidence\":\"\"}}")
    related = INPUTS["related"](doc, row)
    related_outline = related
    if related.startswith("（"):
        related_outline = f"{related}\n\n## 全文各章节开头\n{gather(doc, None, 6000)}"
    add("related_organization", "相关工作怎么组织。取值只能是：按主题、按方法、按时间、按学科、混合、没有相关工作。并给出小节数。\n"
        "规则：小节或段落按研究话题划分取按主题；按技术路线或研究方法划分取按方法；按年代推进取按时间；按学科来源划分取按学科；两种以上并重取混合。"
        "如果文本注明没有独立章节，看下面全文各章节里综述已有工作或理论的部分（例如背景、理论框架、概念梳理）按那部分判断；只有全文都不综述已有工作时，才取没有相关工作。\n"
        f"{related_outline}\nJSON：{{\"value\":\"\",\"subsection_count\":0,\"evidence\":\"\"}}")
    add("related_gap", "相关工作有没有点出与本文的关系或缺口。取值只能是有、没有、部分。\n"
        "规则：在小节结尾、章节末的总结段或引用之后，明确写出已有工作的不足、尚未研究的问题，或本文与它们的区别，取有；"
        "只在个别小节写、其余小节只罗列文献，取部分；全部只是罗列，取没有。\n"
        f"{related}\nJSON：{{\"value\":\"\",\"evidence\":\"\"}}")
    add("closest_work", "有没有点名某项具体的已有工作，并说明本文与它的区别。区别落在哪一项，取值只能是：问题、方法、对象、数据、结果、没有。\n"
        "规则：只要点名了一项具体工作（作者、系统名或引用编号）并说清本文和它哪里不同，就按区别所在取值："
        "研究的问题不同取问题，技术或研究方法不同取方法，研究的游戏、人群或场景不同取对象，数据来源或规模不同取数据，发现不同取结果。"
        "Unlike X [12], we ...、X focused on ..., whereas we ...、Building on X, we extend ... 这类把本文和一项被引用的工作直接对照的句子都算，出现在引言里也算；"
        "有多处时取最接近的那一项。只说已有研究普遍不足、没有点名具体工作，取没有。\n"
        f"{related}\n\n## 引言\n{INPUTS['introduction'](doc, row)[:5000]}\nJSON：{{\"value\":\"\",\"named\":\"\",\"evidence\":\"\"}}")
    add("contributions", f"找出贡献陈述。\n{INPUTS['introduction'](doc, row)}\nJSON：{{\"count\":0,\"location\":\"\",\"items\":[{{\"type\":\"\",\"verb\":\"\",\"evidence\":\"\"}}]}}")
    add("contribution_audience", f"贡献写给谁。取值可以多选：游戏研究者、HCI研究者、开发者或设计师、玩家、艺术家、没有写明。\n{INPUTS['introduction'](doc, row)}\nJSON：{{\"values\":[],\"evidence\":\"\"}}")
    definitions = CODEBOOK.get("item_definitions", {})
    method_rules = "\n".join(f"- {name}：{definitions.get(name, '')}" for name in CODEBOOK["method_items"][type_name])
    result_rules = "\n".join(f"- {name}：{definitions.get(name, '')}" for name in CODEBOOK["results_items"][type_name])
    add("method_report", f"论文类型是 {type_name}。逐项判断下列各项，每项取值只能是有、没有、部分，按给出的分界判断：\n{method_rules}\n"
        "在下面任何章节里写到就算，不限于方法章节。items 必须按上面的顺序、用一模一样的名称，一项一条。"
        "图只能从图注或正文对图的描述判断，例如 Figure 2 shows the architecture 算系统架构图有。\n"
        f"{INPUTS['method_full'](doc, row)}\n\n## 图注\n{figure_captions(row['paper_id'])}\nJSON：{{\"items\":[{{\"name\":\"\",\"value\":\"\",\"evidence\":\"\"}}]}}")
    results_text = INPUTS["results_full"](doc, row)
    if results_text == "MISSING":
        results_text = gather(doc, None, 12000)
    add("results_report", f"论文类型是 {type_name}。逐项判断下列各项，每项取值只能是有、没有、部分，按给出的分界判断，描述放进 evidence：\n{result_rules}\n"
        "在结果、发现、分析或讨论里任何位置做到就算；没有单独的结果章节时，看论文主体的论证部分。"
        "items 必须按上面的顺序、用一模一样的名称，一项一条。\n"
        f"{results_text}\nJSON：{{\"items\":[{{\"name\":\"\",\"value\":\"\",\"evidence\":\"\"}}]}}")
    add("discussion_moves", "给讨论的每段标一个主要语步，取值只能是：结果总结、与文献对话、理论意义、设计启示、向游戏之外推广、局限、未来工作、其他。\n"
        + ("\n".join(f"p{i}: {text[:700]}" for i, text in enumerate(disc_paras, 1)) or "MISSING")
        + "\nJSON：{\"paragraphs\":[{\"id\":\"p1\",\"move\":\"\",\"evidence\":\"\"}]}")
    add("named_framework", f"有没有提出被命名的框架、模型或概念。\n{INPUTS['discussion'](doc, row)}\nJSON：{{\"present\":\"有或没有\",\"name\":\"\",\"dimensions\":\"\",\"defined\":\"有或没有\",\"diagram\":\"有或没有\",\"compared\":\"有或没有\",\"boundary\":\"有或没有\",\"evidence\":\"\"}}")
    add("design_implications", f"列出设计启示。具体程度用 1、2 或 3。\n{INPUTS['discussion'](doc, row)}\nJSON：{{\"count\":0,\"items\":[{{\"specificity\":1,\"evidence\":\"\"}}]}}")
    add("game_cases", "研究对象或研究材料里的游戏是什么类型。kind 取值只能是：商业游戏、自制游戏、混合、泛指。\n"
        "规则：只算被当作研究材料、实验平台或分析对象的游戏；举例、对比时顺带提到的游戏，以及动作捕捉设备、引擎、软件都不算。"
        "研究材料是作者自己开发的游戏或游戏化原型取自制游戏；是已发行的游戏取商业游戏；两者都作为研究材料取混合；只谈游戏这一类东西取泛指。"
        "count 是作为研究材料的游戏数量，数据集里包含很多游戏时写数据集里的游戏数；titles 用分号列出点名的研究材料游戏。\n"
        f"{INPUTS['all_body'](doc, row)}\nJSON：{{\"kind\":\"\",\"count\":0,\"titles\":\"\",\"evidence\":\"\"}}")
    add("game_intro", f"如何向不玩这款游戏的读者介绍它。手段可以包括背景小节、截图、机制图、术语表、玩法示例。\n{INPUTS['all_body'](doc, row)}\nJSON：{{\"devices\":[],\"evidence\":\"\"}}")
    add("game_terms", f"列出游戏专有术语，以及首次出现时怎么解释：括注、整句定义、脚注、术语表或不解释。\n{INPUTS['all_body'](doc, row)}\nJSON：{{\"terms\":[{{\"term\":\"\",\"how\":\"\",\"evidence\":\"\"}}]}}")
    add("claim_strength", f"看结论和讨论里的论断句，估计强断言、中等、保守三类的比例，三项加起来为 1。\n{INPUTS['discussion'](doc, row)}\nJSON：{{\"strong\":0,\"medium\":0,\"cautious\":0,\"evidence\":\"\"}}")
    add("limitations_impact", f"局限有几条，每条有没有写对结论的影响和应对。\n{INPUTS['discussion'](doc, row)}\nJSON：{{\"count\":0,\"with_impact\":0,\"with_response\":0,\"evidence\":\"\"}}")
    return specs


def flatten(row: dict, dimension: str, result: dict) -> list[dict]:
    base = {"paper_id": row["paper_id"], "venue": row["venue"], "type_main": row["type_main"], "dimension": dimension}

    def one(unit: str, text: str, value, evidence="") -> dict:
        return base | {"unit_id": unit, "unit_text": clip(text), "llm_value": value if isinstance(value, str) else json.dumps(value, ensure_ascii=False), "llm_evidence": clip(evidence), "human_value": ""}

    if result.get("error"):
        return [one("", "", "missing", result["error"])]
    rows = []
    if "sentences" in result:
        for item in result["sentences"]:
            value = item.get("move") or f"claim={item.get('claim')};cited={item.get('cited')}"
            rows.append(one(str(item.get("id", "")), "", value, item.get("evidence", "")))
    elif "paragraphs" in result:
        for item in result["paragraphs"]:
            rows.append(one(str(item.get("id", "")), "", item.get("move", ""), item.get("evidence", "")))
    elif "items" in result:
        for index, item in enumerate(result["items"], 1):
            rows.append(one(item.get("name") or str(index), "", item.get("value") or item.get("type") or item.get("specificity", ""), item.get("evidence", "")))
        if not result["items"]:
            rows.append(one("count", "", str(result.get("count", 0)), ""))
    elif "terms" in result:
        for item in result["terms"]:
            rows.append(one(item.get("term", ""), "", item.get("how", ""), item.get("evidence", "")))
        if not result["terms"]:
            rows.append(one("", "", "没有列出", ""))
    elif "values" in result:
        rows.append(one("", "", "、".join(result.get("values") or []), result.get("evidence", "")))
    elif "devices" in result:
        devices = [str(item) for item in result.get("devices") or []]
        rows.append(one("", "", "、".join(devices) or "没有写明", result.get("evidence", "")))
    elif "kind" in result:
        kind = result.get("kind") or ""
        rows.append(one("", "", f"{kind}，{result.get('count', '')}款".strip("，"), result.get("evidence", "")))
    elif "strong" in result:
        rows.append(one("", "", f"强{result.get('strong')} 中{result.get('medium')} 保守{result.get('cautious')}", result.get("evidence", "")))
    elif "present" in result:
        text = "没有" if result.get("present") in {"没有", "missing", ""} else f"有：{result.get('name', '')}"
        rows.append(one("", "", text, result.get("evidence", "")))
    elif "with_impact" in result:
        rows.append(one("", "", f"{result.get('count', 0)}条，写了影响{result.get('with_impact', 0)}，写了应对{result.get('with_response', 0)}", result.get("evidence", "")))
    else:
        value = result.get("value", {key: result[key] for key in result if key != "evidence"})
        rows.append(one(result.get("where", ""), "", value, result.get("evidence", "")))
    return rows or [one("", "", "missing", "")]


def label_one(task: tuple[dict, dict, str, str]) -> dict:
    row, doc, dimension, user = task
    required = {
        "abstract_moves": "sentences", "intro_claims": "sentences",
        "intro_moves": "paragraphs", "discussion_moves": "paragraphs",
        "method_report": "items", "results_report": "items", "contributions": "items", "design_implications": "items",
        "game_terms": "terms", "contribution_audience": "values", "game_intro": "devices",
        "related_organization": "value",
    }.get(dimension, "evidence" if dimension in {"named_framework", "game_cases", "claim_strength", "limitations_impact"} else "value")
    try:
        if "\nMISSING\nJSON" in user:
            result = {"value": "missing", "evidence": ""}
        else:
            result = ask(dimension, row["paper_id"], user, required if required != "evidence" else "evidence")
    except Exception as error:  # noqa: BLE001
        result = {"error": error.__class__.__name__}
    return {"paper_id": row["paper_id"], "dimension": dimension, "result": result}


def rebuild(pilot: list[dict], cache: dict) -> None:
    labels = []
    lines = ["# 验证集标注", "", "在 `review/human_labels.csv` 的 `human_value` 列填写你的判断，取值和 `llm_value` 用同一套说法。脚本已经算过的数量不用填。", ""]
    for row in pilot:
        lines.append(f"## {row['type_main']} · {row['venue']} {row['year']} · {row['title']}")
        lines.append("")
        for spec in CODEBOOK["llm"]:
            item = cache.get((row["paper_id"], spec["id"]))
            if not item:
                continue
            flat = flatten(row, spec["id"], item["result"])
            labels.extend(flat)
            shown = "；".join(f"{entry['unit_id']} {entry['llm_value']}" for entry in flat[:8])
            evidence = next((entry["llm_evidence"] for entry in flat if entry["llm_evidence"]), "")
            lines.append(f"- **{spec['id']}**：{shown}")
            if evidence:
                lines.append(f"  证据：{evidence}")
        lines.append("")
    REVIEW.parent.mkdir(parents=True, exist_ok=True)
    REVIEW.write_text("\n".join(lines), encoding="utf-8")
    with LABELS.open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=["paper_id", "venue", "type_main", "dimension", "unit_id", "unit_text", "llm_value", "llm_evidence", "human_value"])
        writer.writeheader()
        writer.writerows(labels)
    report = ROOT / "reports" / "stage4_report.md"
    report.write_text("\n".join([
        "# 阶段四检查点：验证集",
        "",
        f"验证集 {len(pilot)} 篇，按类型各最多 {CONFIG['sampling']['pilot_per_type']} 篇，种子 {CONFIG['seed']}。",
        f"模型标注 {len(labels)} 条，写在 `{LABELS.relative_to(ROOT)}`。对照阅读用 `{REVIEW.relative_to(ROOT)}`。",
        "脚本维度在 `data/metrics_script.csv`，168 篇都已计算。",
        "",
        "请在 `human_value` 列填写判断。填完之后才能算和模型的一致程度。被拒稿还没放进 `data/self/`，这一步用不上。",
        "",
    ]), encoding="utf-8")
    print(f"labels {len(labels)} -> {LABELS.relative_to(ROOT)}", flush=True)


def main() -> None:
    selected = [row for row in csv.DictReader((ROOT / "data" / "corpus_selected.csv").open(encoding="utf-8")) if row["selected"] == "yes"]
    available = []
    for row in selected:
        path = SECTIONS / f"{row['paper_id'].replace(':', '_')}.json"
        if path.exists():
            available.append(row)
    pilot = choose_pilot(available)
    print(f"pilot {len(pilot)}", flush=True)
    cache = {}
    if CACHE.exists():
        for line in CACHE.read_text(encoding="utf-8").splitlines():
            if line.strip():
                item = json.loads(line)
                cache[(item["paper_id"], item["dimension"])] = item
    pending = []
    docs = {}
    for row in pilot:
        docs[row["paper_id"]] = load_doc(row["paper_id"])
        for dimension, user in jobs_for(row, docs[row["paper_id"]]):
            if ROUND > 1 and dimension not in REVISED:
                continue
            if (row["paper_id"], dimension) not in cache:
                pending.append((row, docs[row["paper_id"]], dimension, user))
    print(f"pending {len(pending)}", flush=True)
    done = 0
    try:
        CACHE.parent.mkdir(parents=True, exist_ok=True)
        with CACHE.open("a", encoding="utf-8") as handle, ThreadPoolExecutor(WORKERS) as pool:
            for item in pool.map(label_one, pending):
                handle.write(json.dumps(item, ensure_ascii=False) + "\n")
                handle.flush()
                cache[(item["paper_id"], item["dimension"])] = item
                done += 1
                if done % 25 == 0:
                    print(f"{done}/{len(pending)}", flush=True)
    except CostAlert as error:
        print(error, flush=True)
    if ROUND == 1:
        rebuild(pilot, cache)
        return
    out = ROOT / "review" / f"round{ROUND}_llm.csv"
    rows = [entry for row in pilot for dimension in sorted(REVISED) if (row["paper_id"], dimension) in cache
            for entry in flatten(row, dimension, cache[(row["paper_id"], dimension)]["result"])]
    with out.open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    print(f"round {ROUND}: {len(rows)} rows -> {out.relative_to(ROOT)}", flush=True)


if __name__ == "__main__":
    main()
