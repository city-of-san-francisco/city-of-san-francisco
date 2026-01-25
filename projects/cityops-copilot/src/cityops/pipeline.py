from __future__ import annotations

import argparse
import json
from dataclasses import asdict
from pathlib import Path
from typing import Any, Dict, List, Tuple

import pandas as pd

from .cache import read_cache, write_cache
from .datasets import DATASETS
from .forecast import simple_volume_forecast
from .hotspots import compute_hotspots
from .soda import SodaQuery, paged_fetch
from .actions import recommend_actions


def _project_dir() -> Path:
    # projects/cityops-copilot/src/cityops/pipeline.py -> projects/cityops-copilot/
    return Path(__file__).resolve().parents[2]


def fetch_signal(signal: str, *, days: int, refresh: bool) -> Tuple[pd.DataFrame, SodaQuery]:
    spec = DATASETS[signal]

    # Keep select tight for performance
    if signal == "fire_ems":
        # Fire/EMS uses a GeoJSON point field `case_location` instead of separate lat/lon columns.
        select_cols = [spec.time_col, "case_location", spec.category_col]
    else:
        select_cols = [spec.time_col, spec.lat_col, spec.lon_col, spec.category_col]
    # Avoid spaces to keep SoQL parsing maximally compatible.
    select = ",".join(select_cols)

    # SoQL: last N days
    # Use an explicit timestamp (most compatible across Socrata deployments).
    cutoff = (pd.Timestamp.utcnow() - pd.Timedelta(days=int(days))).strftime("%Y-%m-%dT%H:%M:%S.000")
    where = f"{spec.time_col}>='{cutoff}'"
    order = f"{spec.time_col} DESC"

    q = SodaQuery(dataset_id=spec.dataset_id, params={"$select": select, "$where": where, "$order": order})

    project_dir = _project_dir()
    if not refresh:
        cached = read_cache(project_dir, spec.dataset_id, q)
        if cached is not None:
            return cached, q

    rows, _evidence_pages = paged_fetch(
        spec.dataset_id,
        select=select,
        where=where,
        order=order,
        page_size=5000,
        max_pages=30,
    )
    df = pd.DataFrame(rows)
    if signal == "fire_ems" and "case_location" in df.columns:
        # case_location: {"type":"Point","coordinates":[lon,lat]}
        coords = df["case_location"].apply(lambda v: (None, None) if not isinstance(v, dict) else v.get("coordinates"))
        df["__lon_from_case_location__"] = coords.apply(lambda c: c[0] if isinstance(c, (list, tuple)) and len(c) == 2 else None)
        df["__lat_from_case_location__"] = coords.apply(lambda c: c[1] if isinstance(c, (list, tuple)) and len(c) == 2 else None)

    write_cache(project_dir, spec.dataset_id, q, rows)
    return df, q


def run(days: int = 14, refresh: bool = False) -> Path:
    project_dir = _project_dir()
    out_dir = project_dir / "data" / "outputs"
    out_dir.mkdir(parents=True, exist_ok=True)

    outputs: Dict[str, Any] = {"days": days, "signals": {}}

    for signal in ["sf311", "sfpd", "fire_ems"]:
        spec = DATASETS[signal]
        df, base_q = fetch_signal(signal, days=days, refresh=refresh)

        hs = compute_hotspots(
            df,
            time_col=spec.time_col,
            lat_col=spec.lat_col,
            lon_col=spec.lon_col,
            category_col=spec.category_col,
            window_days=min(7, days),
            baseline_days=max(1, days - min(7, days)),
            h3_res=8,
        )

        fc = simple_volume_forecast(df, time_col=spec.time_col, lookback_days=min(28, days))

        actions = recommend_actions(
            signal_name=signal,
            hotspots_hex=hs.df_hex,
            window_days=hs.window_days,
            base_query=base_q,
            top_k=10,
        )

        # Persist per-signal frames for the dashboard
        hs_path = out_dir / f"{signal}.hotspots.parquet"
        hs.df_hex.to_parquet(hs_path, index=False)

        outputs["signals"][signal] = {
            "dataset_id": spec.dataset_id,
            "base_query_url": base_q.url("json"),
            "expected_next_7d": fc.expected_next_7d,
            "hotspots_parquet": str(hs_path.relative_to(project_dir)),
            "actions": [asdict(a) for a in actions],
        }

    summary_path = out_dir / "summary.json"
    summary_path.write_text(json.dumps(outputs, indent=2), encoding="utf-8")
    return summary_path


def main() -> None:
    ap = argparse.ArgumentParser(description="CityOps Copilot pipeline")
    ap.add_argument("--days", type=int, default=14, help="How many recent days to fetch from DataSF")
    ap.add_argument("--refresh", action="store_true", help="Ignore cache and refetch")
    args = ap.parse_args()

    out = run(days=args.days, refresh=args.refresh)
    print(str(out))


if __name__ == "__main__":
    main()

