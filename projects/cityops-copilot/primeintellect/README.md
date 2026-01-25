# Prime Intellect Bounty: Best Use of Verifiers

This folder adds a **verifiers environment** that grades CivicOps-style policy recommendations for:

- **Strict JSON format** (machine-checkable outputs)
- **Grounding** against the CityOps Copilot pipeline outputs (actions must reference real hotspots)
- **Evidence integrity** (DataSF evidence URLs)

## Why this fits our project

Our system already produces “Top Actions” for SF open data. The verifier environment makes the next step possible:

- train/evaluate a model that can generate *policy recommendations* **with evidence**
- verify those recommendations are **grounded** (not hallucinated)

## Setup

Install `verifiers` into the CityOps Copilot venv:

```bash
cd /Users/orbit/city-of-san-francisco/projects/cityops-copilot
source .venv/bin/activate
pip install -r requirements-primeintellect.txt
```

## Run the verifier demo (no LLM required)

This runs the rubric directly against a sample “good” and “bad” model output:

```bash
cd /Users/orbit/city-of-san-francisco/projects/cityops-copilot
source .venv/bin/activate
PYTHONPATH=src:. python primeintellect/demo_verifier.py
```

## (Optional) Use Prime environments CLI

Prime Intellect provides tooling to install/evaluate environments (see docs):

- Install & use environments: `https://docs.primeintellect.ai/tutorials-environments/install`
- Evaluate environments: `https://docs.primeintellect.ai/tutorials-environments/evaluating`

