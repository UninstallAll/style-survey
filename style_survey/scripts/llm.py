"""DeepSeek Flash 调用：关掉思考模式，每次写入 logs/llm_cost.csv，累计超过告警线即停止。"""

from __future__ import annotations

import csv
import json
import os
import threading
import time
from datetime import datetime, timezone
from pathlib import Path

import requests

from common import CONFIG, ROOT

# 每百万 token 的美元价格，取自 DeepSeek 文档。高峰为周一到周五 UTC 01:00–04:00 与 06:00–10:00
PRICES = {
    "peak": {"hit": 0.006, "miss": 0.30, "out": 1.20},
    "offpeak": {"hit": 0.003, "miss": 0.15, "out": 0.60},
}

_lock = threading.Lock()
_env_loaded = False


class CostAlert(RuntimeError):
    pass


def load_env() -> None:
    global _env_loaded
    if _env_loaded:
        return
    path = ROOT / ".env"
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip() and not line.startswith("#") and "=" in line:
                key, value = line.split("=", 1)
                os.environ.setdefault(key, value)
    _env_loaded = True


def _peak(moment: datetime) -> bool:
    if moment.weekday() >= 5:
        return False
    hour = moment.hour + moment.minute / 60
    return (1 <= hour < 4) or (6 <= hour < 10)


def _log_path() -> Path:
    path = ROOT / CONFIG["llm"]["cost_log"]
    path.parent.mkdir(parents=True, exist_ok=True)
    return path


def spent() -> float:
    path = _log_path()
    if not path.exists():
        return 0.0
    with path.open(encoding="utf-8") as handle:
        return sum(float(row["cost_usd"]) for row in csv.DictReader(handle))


def complete(task: str, item_id: str, system: str, user: str, max_tokens: int = 300) -> dict:
    """返回解析后的 JSON。费用达到告警线时抛出 CostAlert，不发起新的请求。"""
    load_env()
    with _lock:
        if spent() >= CONFIG["llm"]["cost_alert_usd"]:
            raise CostAlert(f"累计费用已达到 {CONFIG['llm']['cost_alert_usd']} 美元告警线")
    key = os.environ.get(CONFIG["llm"]["api_key_env"])
    if not key:
        raise RuntimeError(f"缺少环境变量 {CONFIG['llm']['api_key_env']}")

    payload = {
        "model": CONFIG["llm"]["model"],
        "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
        "thinking": {"type": "disabled"},
        "response_format": {"type": "json_object"},
        "max_tokens": max_tokens,
    }
    response = None
    for attempt in range(4):
        response = requests.post(
            f"{CONFIG['llm']['base_url']}/chat/completions",
            headers={"Authorization": f"Bearer {key}"},
            json=payload,
            timeout=90,
        )
        if response.status_code in (429, 500, 502, 503, 504):
            time.sleep(2 ** (attempt + 1))
            continue
        break
    body = response.json()
    if response.status_code != 200:
        raise RuntimeError(f"DeepSeek {response.status_code}: {str(body)[:300]}")

    usage = body.get("usage") or {}
    moment = datetime.now(timezone.utc)
    price = PRICES["peak" if _peak(moment) else "offpeak"]
    hit = usage.get("prompt_cache_hit_tokens", 0)
    miss = usage.get("prompt_cache_miss_tokens", usage.get("prompt_tokens", 0))
    output = usage.get("completion_tokens", 0)
    cost = (hit * price["hit"] + miss * price["miss"] + output * price["out"]) / 1_000_000
    content = body["choices"][0]["message"].get("content") or ""
    try:
        parsed = json.loads(content)
    except json.JSONDecodeError:
        parsed = json.JSONDecoder().raw_decode(content.lstrip())[0]
    with _lock:
        path = _log_path()
        new = not path.exists()
        with path.open("a", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            if new:
                writer.writerow(["time", "task", "item_id", "model", "cache_hit", "cache_miss", "output", "cost_usd"])
            writer.writerow([moment.isoformat(), task, item_id, CONFIG["llm"]["model"], hit, miss, output, f"{cost:.8f}"])
    return parsed
