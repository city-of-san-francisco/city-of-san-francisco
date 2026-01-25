# CityOps Copilot (DGX Spark Hackathon Project)

**Goal:** a working “command center” system that ingests San Francisco open data, detects emerging hotspots, and produces a ranked set of suggested interventions **with evidence links**.

This project is designed to run on a laptop (CPU) and scale up on a DGX Spark (optional GPU acceleration paths are stubbed for RAPIDS/cuML).

## What it does

- **Ingest (DataSF SODA)**: pulls recent records from:
  - **SF 311 Cases** (`vw6y-z8j6`)
  - **SFPD Incident Reports (2018+)** (`wg3w-h783`)
  - **Fire/EMS Calls** (`nuek-vuh3`)
- **Analyze**:
  - spatial aggregation using **H3 hexes**
  - “emerging hotspot” score: compare last *N* days vs prior baseline window
  - simple 7‑day volume forecast per signal
- **Recommend**:
  - a “Top actions” list (ranked) with supporting metrics and a clickable DataSF query URL
- **Visualize**:
  - Streamlit dashboard with a map + ranked actions + evidence

## Quickstart

From repo root:

```bash
cd projects/cityops-copilot
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Optional but recommended for higher rate limits
export DATASF_APP_TOKEN="YOUR_TOKEN"

python -m cityops.pipeline --days 14 --refresh
streamlit run app/streamlit_app.py
```

## Prime Intellect bounty (Verifiers)

We include a verifier environment that scores policy recommendations for **format + grounding + evidence**.

- **Docs**: `projects/cityops-copilot/primeintellect/README.md`
- **Prime environments tooling**: see `https://docs.primeintellect.ai/tutorials-environments/install` and `https://docs.primeintellect.ai/tutorials-environments/evaluating`

## Environment

- **`DATASF_APP_TOKEN`** (optional): DataSF app token (higher rate limits). If unset, requests are unauthenticated.

## Repo layout

- `app/streamlit_app.py`: dashboard UI
- `src/cityops/`: pipeline + analysis code
- `data/cache/`: cached parquet pulls (gitignored)

