from __future__ import annotations

import os
import time
from dataclasses import dataclass
from typing import Any, Dict, Iterable, List, Optional, Tuple
from urllib.parse import urlencode

import requests


DATASF_BASE = "https://data.sfgov.org/resource"


@dataclass(frozen=True)
class SodaQuery:
    dataset_id: str
    params: Dict[str, str]

    def url(self, fmt: str = "json") -> str:
        qs = urlencode(self.params, safe="(),><= '\"$")
        return f"{DATASF_BASE}/{self.dataset_id}.{fmt}?{qs}"


def _headers() -> Dict[str, str]:
    token = os.getenv("DATASF_APP_TOKEN", "").strip()
    hdrs: Dict[str, str] = {"User-Agent": "cityops-copilot/0.1"}
    if token:
        hdrs["X-App-Token"] = token
    return hdrs


def paged_fetch(
    dataset_id: str,
    *,
    select: str,
    where: str,
    order: str,
    page_size: int = 5000,
    max_pages: int = 50,
    sleep_s: float = 0.2,
) -> Tuple[List[Dict[str, Any]], List[SodaQuery]]:
    """
    Fetch up to max_pages * page_size records.

    Returns (rows, evidence_queries).
    """
    rows: List[Dict[str, Any]] = []
    evidence: List[SodaQuery] = []

    for page in range(max_pages):
        offset = page * page_size
        params = {
            "$select": select,
            "$where": where,
            "$order": order,
            "$limit": str(page_size),
            "$offset": str(offset),
        }
        q = SodaQuery(dataset_id=dataset_id, params=params)
        evidence.append(q)

        resp = requests.get(q.url("json"), headers=_headers(), timeout=60)
        resp.raise_for_status()
        batch = resp.json()
        if not isinstance(batch, list):
            raise ValueError(f"Unexpected response for {dataset_id}: {type(batch)}")
        if not batch:
            break
        rows.extend(batch)
        if len(batch) < page_size:
            break
        time.sleep(sleep_s)

    return rows, evidence

