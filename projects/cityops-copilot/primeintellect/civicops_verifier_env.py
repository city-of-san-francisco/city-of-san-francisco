from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple
from urllib.parse import parse_qs, urlparse

import pandas as pd


DATA_SFGOV_HOST = "data.sfgov.org"


@dataclass(frozen=True)
class GroundingIndex:
    # For each signal, store allowed (h3, category) pairs produced by our pipeline.
    allowed: dict[str, set[tuple[str, str]]]


def _project_dir() -> Path:
    # projects/cityops-copilot/primeintellect/civicops_verifier_env.py -> projects/cityops-copilot/
    return Path(__file__).resolve().parents[1]


def _load_grounding_index(project_dir: Path) -> GroundingIndex:
    out_dir = project_dir / "data" / "outputs"
    allowed: dict[str, set[tuple[str, str]]] = {}
    for signal in ["sf311", "sfpd", "fire_ems"]:
        p = out_dir / f"{signal}.hotspots.parquet"
        if not p.exists():
            allowed[signal] = set()
            continue
        df = pd.read_parquet(p)
        # Column 1 is the category column (we kept it as df.columns[1] in the pipeline output).
        if len(df.columns) < 2:
            allowed[signal] = set()
            continue
        cat_col = df.columns[1]
        allowed[signal] = set((str(h), str(c)) for h, c in zip(df["h3"].astype(str), df[cat_col].astype(str)))
    return GroundingIndex(allowed=allowed)


def _extract_text_from_completion(completion: Any) -> str:
    # verifiers passes completion as list[Messages] in many cases. We accept both that and plain strings.
    if isinstance(completion, str):
        return completion
    if isinstance(completion, list) and completion:
        last = completion[-1]
        if isinstance(last, dict) and "content" in last:
            return str(last["content"])
    return ""


def _parse_json(text: str) -> Optional[dict[str, Any]]:
    text = text.strip()
    if not text:
        return None
    try:
        return json.loads(text)
    except Exception:
        # Some models wrap JSON in code fences; strip those.
        fenced = re.sub(r"^```(?:json)?\\s*|\\s*```$", "", text, flags=re.IGNORECASE | re.MULTILINE).strip()
        try:
            return json.loads(fenced)
        except Exception:
            return None


def _is_valid_datasf_url(url: str) -> bool:
    try:
        u = urlparse(url)
        if u.scheme not in ("http", "https"):
            return False
        if u.netloc != DATA_SFGOV_HOST:
            return False
        if not u.path.startswith("/resource/"):
            return False
        qs = parse_qs(u.query)
        # Evidence should at least include select/where/order (our pipeline does).
        return "$select" in qs and "$order" in qs
    except Exception:
        return False


def _score_action(
    action: dict[str, Any],
    *,
    grounding: GroundingIndex,
) -> Tuple[float, dict[str, float]]:
    """
    Returns (reward, metrics)
    """
    metrics: dict[str, float] = {}

    required = ["title", "signal", "category", "h3", "evidence_url"]
    if not all(k in action for k in required):
        return 0.0, {"missing_fields": 1.0}

    signal = str(action["signal"])
    category = str(action["category"])
    h3_cell = str(action["h3"])
    evidence_url = str(action["evidence_url"])

    fmt_ok = 1.0
    evidence_ok = 1.0 if _is_valid_datasf_url(evidence_url) else 0.0
    grounded_ok = 1.0 if (signal in grounding.allowed and (h3_cell, category) in grounding.allowed[signal]) else 0.0

    # Weighted: grounding is most important (prevents hallucinations), then evidence URL validity, then format.
    reward = 0.6 * grounded_ok + 0.3 * evidence_ok + 0.1 * fmt_ok
    metrics.update({"format_ok": fmt_ok, "evidence_ok": evidence_ok, "grounded_ok": grounded_ok})
    return reward, metrics


def civicops_rubric_factory(project_dir: Optional[Path] = None):
    """
    Returns an async rubric function compatible with verifiers' Rubric.
    """
    if project_dir is None:
        project_dir = _project_dir()
    grounding = _load_grounding_index(project_dir)

    async def rubric(completion, answer=None, state=None, **kwargs) -> float:
        text = _extract_text_from_completion(completion)
        obj = _parse_json(text)
        if obj is None or not isinstance(obj, dict):
            return 0.0

        actions = obj.get("actions")
        if not isinstance(actions, list) or not actions:
            return 0.0

        # Score up to first 10 actions
        per: list[float] = []
        for a in actions[:10]:
            if not isinstance(a, dict):
                per.append(0.0)
                continue
            r, _m = _score_action(a, grounding=grounding)
            per.append(r)

        return float(sum(per) / max(len(per), 1))

    return rubric


def load_environment(**kwargs):
    """
    Entry point expected by Prime Intellect environments tooling.

    This environment is intentionally minimal: it provides a single-turn task where
    the model must output strict JSON policy actions grounded to our pipeline outputs.
    """
    import verifiers as vf

    project_dir = _project_dir()
    summary_path = project_dir / "data" / "outputs" / "summary.json"
    if not summary_path.exists():
        raise FileNotFoundError(
            f"Missing {summary_path}. Run the pipeline first: "
            "PYTHONPATH=src python -m cityops.pipeline --days 14 --refresh"
        )
    summary = json.loads(summary_path.read_text(encoding="utf-8"))

    # Build a tiny dataset of prompts from the current outputs.
    # Each example asks for 5 actions across all signals, grounded to the evidence URLs.
    prompt = (
        "You are CityOps Copilot. Produce STRICT JSON only.\n\n"
        "Task: Propose 5 actions across SF signals (sf311, sfpd, fire_ems), grounded to provided hotspots.\n"
        "Output schema:\n"
        "{\n"
        '  "actions": [\n'
        "    {\n"
        '      "title": string,\n'
        '      "signal": "sf311" | "sfpd" | "fire_ems",\n'
        '      "category": string,\n'
        '      "h3": string,\n'
        '      "evidence_url": string\n'
        "    }\n"
        "  ]\n"
        "}\n\n"
        "Ground truth snapshots:\n"
        f"- sf311 base query: {summary['signals']['sf311']['base_query_url']}\n"
        f"- sfpd base query: {summary['signals']['sfpd']['base_query_url']}\n"
        f"- fire_ems base query: {summary['signals']['fire_ems']['base_query_url']}\n"
    )

    dataset = [{"question": prompt} for _ in range(5)]

    rubric = vf.Rubric(funcs=[civicops_rubric_factory(project_dir)])

    return vf.SingleTurnEnv(
        dataset=dataset,
        rubric=rubric,
        system_prompt="You are a civic policy analyst. Output strict JSON only.",
        **kwargs,
    )

