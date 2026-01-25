from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List

import pandas as pd
import pydeck as pdk
import streamlit as st


PROJECT_DIR = Path(__file__).resolve().parents[1]
OUT_DIR = PROJECT_DIR / "data" / "outputs"


def load_summary() -> Dict[str, Any]:
    p = OUT_DIR / "summary.json"
    return json.loads(p.read_text(encoding="utf-8"))


st.set_page_config(page_title="CityOps Copilot", layout="wide")
st.title("CityOps Copilot — SF Open Data Command Center")

summary = load_summary()
st.caption(f"Data window: last {summary['days']} days (cached pulls)")

signals = list(summary["signals"].keys())
signal = st.sidebar.selectbox("Signal", signals, index=0)
sig = summary["signals"][signal]

st.sidebar.markdown("### Evidence")
st.sidebar.markdown(f"- **Dataset**: `{sig['dataset_id']}`")
st.sidebar.markdown(f"- **Base query**: {sig['base_query_url']}")
st.sidebar.markdown("---")
st.sidebar.markdown("### Forecast")
st.sidebar.metric("Expected next 7 days (simple baseline)", f"{sig['expected_next_7d']:.1f}")

colA, colB = st.columns([2, 1])

with colB:
    st.subheader("Top Actions (ranked)")
    for a in sig["actions"][:10]:
        st.markdown(f"**#{a['rank']} — {a['title']}**")
        st.markdown(a["rationale"])
        st.markdown(f"- **Evidence**: {a['evidence_url']}")
        st.markdown("---")

with colA:
    st.subheader("Emerging hotspots map (H3 centroids)")
    hs_path = PROJECT_DIR / sig["hotspots_parquet"]
    df = pd.read_parquet(hs_path)
    df = df.head(250)

    if len(df) == 0:
        st.info("No data found for this signal in the selected window.")
    else:
        layer = pdk.Layer(
            "ScatterplotLayer",
            df,
            get_position=["centroid_lon", "centroid_lat"],
            get_radius=75,
            get_fill_color="[255, 0, 0, 140]",
            pickable=True,
        )
        view = pdk.ViewState(
            latitude=float(df["centroid_lat"].mean()),
            longitude=float(df["centroid_lon"].mean()),
            zoom=11,
        )
        tooltip = {
            "html": "<b>H3</b>: {h3}<br/><b>Category</b>: {0}<br/><b>Score</b>: {emerging_score}<br/><b>Window</b>: {count_window}",
            "style": {"backgroundColor": "white", "color": "black"},
        }

        # Rename category column to a stable tooltip key {0} hack isn't great; keep simple:
        # Streamlit/pydeck tooltips require exact column names, so we expose it as "category".
        cat_col = df.columns[1]
        df = df.rename(columns={cat_col: "category"})
        layer.data = df
        tooltip["html"] = "<b>H3</b>: {h3}<br/><b>Category</b>: {category}<br/><b>Score</b>: {emerging_score}<br/><b>Window</b>: {count_window}"

        st.pydeck_chart(pdk.Deck(layers=[layer], initial_view_state=view, tooltip=tooltip))

st.markdown("### Notes")
st.markdown(
    "- This is a CPU-friendly baseline. On DGX Spark, swap pandas→cuDF and hotspot aggregation→GPU kernels for higher throughput.\n"
    "- The evidence links point to the exact DataSF query used for this run."
)

