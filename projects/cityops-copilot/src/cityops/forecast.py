from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

import pandas as pd


@dataclass(frozen=True)
class ForecastResult:
    daily: pd.DataFrame
    expected_next_7d: float


def simple_volume_forecast(
    df: pd.DataFrame,
    *,
    time_col: str,
    now: Optional[pd.Timestamp] = None,
    lookback_days: int = 28,
) -> ForecastResult:
    """
    A simple, robust baseline forecast:
    - compute daily counts over last `lookback_days`
    - expected next 7 days = 7 * mean(daily_count)
    """
    if now is None:
        now = pd.Timestamp.utcnow()

    d = df.copy()
    d[time_col] = pd.to_datetime(d[time_col], errors="coerce", utc=True)
    d = d.dropna(subset=[time_col])
    d["day"] = d[time_col].dt.floor("D")

    start = (now - pd.Timedelta(days=lookback_days)).floor("D")
    in_lb = d["day"] >= start
    daily = d.loc[in_lb].groupby("day").size().rename("count").reset_index()

    mean_daily = float(daily["count"].mean()) if len(daily) else 0.0
    expected_next_7d = 7.0 * mean_daily
    return ForecastResult(daily=daily, expected_next_7d=expected_next_7d)

