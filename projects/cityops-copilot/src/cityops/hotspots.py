from __future__ import annotations

from dataclasses import dataclass
from typing import Optional, Tuple

import numpy as np
import pandas as pd
import h3


@dataclass(frozen=True)
class HotspotResult:
    df_hex: pd.DataFrame
    window_days: int
    baseline_days: int


def _to_datetime(series: pd.Series) -> pd.Series:
    return pd.to_datetime(series, errors="coerce", utc=True)


def compute_hotspots(
    df: pd.DataFrame,
    *,
    time_col: str,
    lat_col: str,
    lon_col: str,
    category_col: str,
    now: Optional[pd.Timestamp] = None,
    window_days: int = 7,
    baseline_days: int = 28,
    h3_res: int = 8,
) -> HotspotResult:
    """
    Returns hex-level aggregation with an "emerging_score" that compares the last `window_days`
    to the preceding `baseline_days` (excluding the window).
    """
    if now is None:
        now = pd.Timestamp.utcnow()

    df = df.copy()
    df[time_col] = _to_datetime(df[time_col])
    df = df.dropna(subset=[time_col, lat_col, lon_col])

    # Normalize lat/lon
    df[lat_col] = pd.to_numeric(df[lat_col], errors="coerce")
    df[lon_col] = pd.to_numeric(df[lon_col], errors="coerce")
    df = df.dropna(subset=[lat_col, lon_col])

    df["h3"] = [
        h3.latlng_to_cell(float(lat), float(lon), h3_res) for lat, lon in zip(df[lat_col].values, df[lon_col].values)
    ]
    df["day"] = df[time_col].dt.floor("D")

    window_start = (now - pd.Timedelta(days=window_days)).floor("D")
    baseline_start = (now - pd.Timedelta(days=(window_days + baseline_days))).floor("D")
    baseline_end = window_start

    in_window = (df["day"] >= window_start) & (df["day"] < now.floor("D") + pd.Timedelta(days=1))
    in_baseline = (df["day"] >= baseline_start) & (df["day"] < baseline_end)

    df_w = df.loc[in_window]
    df_b = df.loc[in_baseline]

    # Aggregate counts by hex and category
    w = df_w.groupby(["h3", category_col]).size().rename("count_window").reset_index()
    b = df_b.groupby(["h3", category_col]).size().rename("count_baseline").reset_index()

    agg = w.merge(b, on=["h3", category_col], how="outer").fillna(0)
    agg["count_window"] = agg["count_window"].astype(int)
    agg["count_baseline"] = agg["count_baseline"].astype(int)

    # Normalize baseline to window length (expected count in window)
    agg["expected_in_window"] = agg["count_baseline"] * (window_days / max(baseline_days, 1))

    # Poisson-ish surprise score (safe + intuitive)
    # emerging_score ~ (observed - expected) / sqrt(expected + 1)
    agg["emerging_score"] = (agg["count_window"] - agg["expected_in_window"]) / np.sqrt(agg["expected_in_window"] + 1.0)

    # Add centroid for mapping
    centroids = agg["h3"].apply(lambda c: h3.cell_to_latlng(c))
    agg["centroid_lat"] = centroids.apply(lambda t: t[0])
    agg["centroid_lon"] = centroids.apply(lambda t: t[1])

    # Sort for convenience
    agg = agg.sort_values(["emerging_score", "count_window"], ascending=False).reset_index(drop=True)
    return HotspotResult(df_hex=agg, window_days=window_days, baseline_days=baseline_days)

