"""各阶段共用：读配置、礼貌请求、OpenAlex 翻页。"""

from __future__ import annotations

import os
import time
from pathlib import Path
from urllib.parse import urlparse

import requests
import yaml

ROOT = Path(__file__).resolve().parents[1]
CONFIG = yaml.safe_load((ROOT / "config.yaml").read_text(encoding="utf-8"))

_last_request: dict[str, float] = {}
_session = requests.Session()
_session.headers["User-Agent"] = CONFIG["fetch"]["user_agent"]


def polite_get(url: str, params: dict | None = None, retries: int = 4, **kwargs) -> requests.Response:
    domain = urlparse(url).netloc
    interval = CONFIG["fetch"]["restricted_domains"].get(domain, CONFIG["fetch"]["min_interval_seconds"])
    timeout = kwargs.pop("timeout", 60)
    for attempt in range(retries):
        wait = _last_request.get(domain, 0) + interval - time.time()
        if wait > 0:
            time.sleep(wait)
        _last_request[domain] = time.time()
        response = _session.get(url, params=params, timeout=timeout, **kwargs)
        if response.status_code in (429, 500, 502, 503, 504):
            time.sleep(interval * 2 ** (attempt + 1))
            continue
        return response
    return response


def openalex_params(params: dict) -> dict:
    params = {**params, "mailto": CONFIG["openalex"]["mailto"]}
    key = os.environ.get("OPENALEX_API_KEY")
    if key:
        params["api_key"] = key
    return params


def openalex_works(filter_text: str, select: str | None = None, limit: int | None = None) -> list[dict]:
    """有 OPENALEX_API_KEY 时用游标翻页；没有时用页码翻页（OpenAlex 限前 10000 条）。"""
    use_cursor = bool(os.environ.get("OPENALEX_API_KEY"))
    results, cursor, page = [], "*", 1
    while True:
        params = {"filter": filter_text, "per_page": 200}
        params.update({"cursor": cursor} if use_cursor else {"page": page})
        if select:
            params["select"] = select
        response = polite_get(f"{CONFIG['openalex']['base_url']}/works", openalex_params(params))
        body = response.json()
        if "results" not in body:
            raise RuntimeError(f"OpenAlex {response.status_code}: {str(body)[:300]}")
        results += body["results"]
        if limit and len(results) >= limit:
            break
        if use_cursor:
            cursor = body["meta"].get("next_cursor")
            if not cursor:
                break
        else:
            if len(results) >= body["meta"]["count"] or not body["results"] or page * 200 >= 10000:
                break
            page += 1
    return results


def openalex_group(filter_text: str, group_by: str) -> dict:
    response = polite_get(
        f"{CONFIG['openalex']['base_url']}/works", openalex_params({"filter": filter_text, "group_by": group_by})
    )
    body = response.json()
    if "group_by" not in body:
        raise RuntimeError(f"OpenAlex {response.status_code}: {str(body)[:300]}")
    return {group["key"]: group["count"] for group in body["group_by"]}
