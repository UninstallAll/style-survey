"""阶段五：为没通过的字段做人工盲标表。表里不放模型答案。

    .venv/bin/python scripts/stage5_blind.py

从验证集里按类型各抽 2 到 3 篇（跳过全文有问题的），写
review/blind/blind_labels.csv、review/blind/README.md，并把 PDF 按标题拷进 review/blind/pdfs/。
"""

from __future__ import annotations

import csv
import random
import re
import shutil
import sys
from collections import defaultdict
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CONFIG, ROOT  # noqa: E402

CODEBOOK = yaml.safe_load((ROOT / "codebook.yaml").read_text(encoding="utf-8"))
OUT = ROOT / "review" / "blind"
BAD_TEXT = {"isea2025:074", "isea2025:090", "W7130730656"}
PER_TYPE = {"EQL": 3, "EQN": 2, "SYS": 2, "TEC": 2, "DES": 3, "THE": 2}

FIELDS = [
    ("related_organization", "", "按主题 / 按方法 / 按时间 / 按学科 / 混合 / 没有相关工作",
     "相关工作（或承担这个作用的背景、理论章节）按什么划分小节或段落。全文都不综述已有工作才填没有相关工作。"),
    ("related_gap", "", "有 / 部分 / 没有",
     "相关工作里有没有明确写出已有工作的不足，或本文与它们的区别。各小节都写了填有，只在个别地方写填部分，全部只是罗列文献填没有。"),
    ("closest_work", "", "问题 / 方法 / 对象 / 数据 / 结果 / 没有",
     "有没有点名一项具体的已有工作，并说明本文和它哪里不同。按区别所在填；有多处时取最接近的那一项。没有点名具体工作填没有。"),
    ("limitations_impact", "count", "整数", "作者明确承认的不足有几条，不论写在哪个章节。"),
    ("limitations_impact", "with_impact", "整数", "其中有几条说明了这个不足会怎样限制结论。"),
    ("limitations_impact", "with_response", "整数", "其中有几条说明了已经怎样缓解或今后怎么解决。"),
    ("named_framework", "present", "有 / 没有", "有没有提出一个被命名的框架、模型或概念（不含单纯的系统名）。"),
    ("named_framework", "diagram", "有 / 没有 / 不适用", "如果有，论文里有没有一张图展示它的结构或流程。present 为没有时填不适用。"),
]


def safe_name(title: str) -> str:
    return " ".join(re.sub(r"[\\/:*?\"<>|]", "", title).split())[:120]


def main() -> None:
    pilot = [row for row in csv.DictReader((ROOT / "data" / "pilot_set.csv").open(encoding="utf-8")) if row["paper_id"] not in BAD_TEXT]
    rng = random.Random(CONFIG["seed"])
    grouped = defaultdict(list)
    for row in pilot:
        grouped[row["type_main"]].append(row)
    chosen = []
    for type_name in sorted(grouped):
        rows = sorted(grouped[type_name], key=lambda row: row["paper_id"])
        rng.shuffle(rows)
        chosen.extend(rows[:PER_TYPE[type_name]])
    definitions = CODEBOOK["item_definitions"]
    pdf_dir = OUT / "pdfs"
    pdf_dir.mkdir(parents=True, exist_ok=True)
    labels = []
    for number, row in enumerate(chosen, 1):
        source = ROOT / "data" / "pdf" / "selected" / f"{row['paper_id'].replace(':', '_')}.pdf"
        filename = f"{number:02d} {safe_name(row['title'])}.pdf"
        shutil.copy2(source, pdf_dir / filename)
        base = {"no": f"{number:02d}", "paper_id": row["paper_id"], "type_main": row["type_main"], "title": row["title"]}
        for dimension, field, allowed, rule in FIELDS:
            labels.append(base | {"dimension": dimension, "item": field, "allowed": allowed, "rule": rule, "human_value": "", "note": ""})
        for dimension, key in (("method_report", "method_items"), ("results_report", "results_items")):
            for item in CODEBOOK[key][row["type_main"]]:
                labels.append(base | {"dimension": dimension, "item": item, "allowed": "有 / 部分 / 没有",
                                      "rule": definitions.get(item, ""), "human_value": "", "note": ""})
    with (OUT / "blind_labels.csv").open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(labels[0].keys()))
        writer.writeheader()
        writer.writerows(labels)
    by_type = defaultdict(int)
    for row in chosen:
        by_type[row["type_main"]] += 1
    (OUT / "README.md").write_text("\n".join([
        "# 盲标说明",
        "",
        f"共 {len(chosen)} 篇（{'、'.join(f'{name} {count}' for name, count in sorted(by_type.items()))}），{len(labels)} 格。",
        "PDF 在 `pdfs/`，文件名前的编号对应表里的 `no` 列。",
        "",
        "1. 打开 `blind_labels.csv`，一篇一篇来：先打开同编号的 PDF，再填这一篇的所有行。",
        "2. `human_value` 只能填 `allowed` 列里的值；判断标准看 `rule` 列。",
        "3. 拿不准就填你倾向的值，在 `note` 写一句原因。完全无法判断填 N/A。",
        "4. 请自己读论文判断，不要让 AI 代填，也不要去看之前的模型答案。这一步的目的就是得到独立的人工判断。",
        "5. 填完保存为 CSV（UTF-8），放回这个文件夹，文件名不变。",
        "",
    ]), encoding="utf-8")
    print(f"{len(chosen)} papers, {len(labels)} cells -> {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
