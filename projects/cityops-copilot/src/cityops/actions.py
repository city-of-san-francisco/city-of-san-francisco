from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List, Optional

import pandas as pd

from .soda import SodaQuery


@dataclass(frozen=True)
class Action:
    rank: int
    title: str
    rationale: str
    signal: str
    category: str
    h3: str
    centroid_lat: float
    centroid_lon: float
    emerging_score: float
    count_window: int
    expected_in_window: float
    evidence_url: str


def _action_title(signal: str, category: str) -> str:
    if signal == "sf311":
        return f"Target 311 spike: {category}"
    if signal == "sfpd":
        return f"Focus patrol/response: {category}"
    if signal == "fire_ems":
        return f"Resource readiness: {category}"
    return f"Respond to spike: {signal} / {category}"


def _action_rationale(row: pd.Series, window_days: int) -> str:
    return (
        f"Emerging hotspot: observed {int(row['count_window'])} in last {window_days}d "
        f"vs expected {row['expected_in_window']:.1f} (score {row['emerging_score']:.2f})."
    )


def recommend_actions(
    *,
    signal_name: str,
    hotspots_hex: pd.DataFrame,
    window_days: int,
    base_query: SodaQuery,
    top_k: int = 10,
) -> List[Action]:
    """
    Convert hex/category hotspots into human-readable actions with evidence URLs.
    """
    actions: List[Action] = []
    top = hotspots_hex.head(top_k).reset_index(drop=True)

    for i, row in top.iterrows():
        # Evidence URL uses the base query (time window pull) to let reviewers click through
        # to the exact source dataset pull used for the demo.
        evidence_url = base_query.url("json")

        actions.append(
            Action(
                rank=i + 1,
                title=_action_title(signal_name, str(row.iloc[1])),
                rationale=_action_rationale(row, window_days),
                signal=signal_name,
                category=str(row.iloc[1]),
                h3=str(row["h3"]),
                centroid_lat=float(row["centroid_lat"]),
                centroid_lon=float(row["centroid_lon"]),
                emerging_score=float(row["emerging_score"]),
                count_window=int(row["count_window"]),
                expected_in_window=float(row["expected_in_window"]),
                evidence_url=evidence_url,
            )
        )
    return actions

