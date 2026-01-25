from __future__ import annotations

import json
from pathlib import Path

from primeintellect.civicops_verifier_env import civicops_rubric_factory


def main() -> None:
    project_dir = Path(__file__).resolve().parents[1]
    rubric = civicops_rubric_factory(project_dir)

    # Load current grounding info by reading the pipeline outputs and picking an actual hotspot row.
    hs = project_dir / "data" / "outputs" / "sf311.hotspots.parquet"
    if not hs.exists():
        raise FileNotFoundError(
            f"Missing {hs}. Run: PYTHONPATH=src python -m cityops.pipeline --days 14 --refresh"
        )

    import pandas as pd

    df = pd.read_parquet(hs).head(1)
    cat_col = df.columns[1]
    h3_cell = str(df.iloc[0]["h3"])
    category = str(df.iloc[0][cat_col])

    good = {
        "actions": [
            {
                "title": "Target 311 spike",
                "signal": "sf311",
                "category": category,
                "h3": h3_cell,
                "evidence_url": "https://data.sfgov.org/resource/vw6y-z8j6.json?$select=requested_datetime,lat,long,service_name&$where=requested_datetime>='2026-01-01T00:00:00.000'&$order=requested_datetime%20DESC",
            }
        ]
    }

    bad = {"actions": [{"title": "No evidence", "signal": "sf311"}]}

    # The rubric expects "completion" like verifiers: list[Messages] with a final assistant message.
    completion_good = [{"role": "assistant", "content": json.dumps(good)}]
    completion_bad = [{"role": "assistant", "content": json.dumps(bad)}]

    import asyncio

    r_good = asyncio.run(rubric(completion_good))
    r_bad = asyncio.run(rubric(completion_bad))

    print("good_reward", r_good)
    print("bad_reward", r_bad)


if __name__ == "__main__":
    main()

