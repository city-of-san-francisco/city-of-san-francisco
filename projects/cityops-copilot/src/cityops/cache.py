from __future__ import annotations

import hashlib
import json
from dataclasses import asdict
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import pandas as pd

from .soda import SodaQuery


def _hash_query(q: SodaQuery) -> str:
    payload = json.dumps({"dataset_id": q.dataset_id, "params": q.params}, sort_keys=True).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()[:16]


def cache_paths(
    project_dir: Path,
    dataset_id: str,
    query_fingerprint: str,
) -> Tuple[Path, Path]:
    cache_dir = project_dir / "data" / "cache"
    cache_dir.mkdir(parents=True, exist_ok=True)
    data_path = cache_dir / f"{dataset_id}.{query_fingerprint}.parquet"
    meta_path = cache_dir / f"{dataset_id}.{query_fingerprint}.meta.json"
    return data_path, meta_path


def write_cache(
    project_dir: Path,
    dataset_id: str,
    q: SodaQuery,
    rows: List[Dict[str, Any]],
) -> Path:
    fp = _hash_query(q)
    data_path, meta_path = cache_paths(project_dir, dataset_id, fp)
    df = pd.DataFrame(rows)
    df.to_parquet(data_path, index=False)
    meta_path.write_text(json.dumps({"query": asdict(q), "rows": len(rows)}, indent=2), encoding="utf-8")
    return data_path


def read_cache(project_dir: Path, dataset_id: str, q: SodaQuery) -> Optional[pd.DataFrame]:
    fp = _hash_query(q)
    data_path, _meta_path = cache_paths(project_dir, dataset_id, fp)
    if not data_path.exists():
        return None
    return pd.read_parquet(data_path)

