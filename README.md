# Armadillo

Armadillo is a configurable operational-risk and supplier-intelligence concept for small businesses. The first use case is supplier and delivery tracking: recording purchase orders, delivery outcomes, quality issues, custom receipt fields, and the rules that decide whether an issue should affect future analytics.

The current repository is a completed Phase 1 and Phase 1.5 data foundation. It does not yet include a working application, supplier scorecards, mobile workflows, Monte Carlo simulation, or production planning recommendations.

Public landing page: [https://armadillo.help](https://armadillo.help)

## Demo Dataset

The demo dataset uses W1-K3R, a fictional unarmed industrial imaging and inspection product. W1-K3R exists only to make the synthetic supply-chain data concrete and reviewable. It is not based on real companies, real suppliers, private data, weapons, targeting, or operational military activity.

The dataset includes:

- 12 components;
- 9 fictional suppliers;
- supplier-component relationships;
- opening inventory;
- purchase orders;
- delivery records;
- configurable custom fields;
- custom-field responses;
- impact rules for deciding whether an issue affects scoring, usable quantity, delay, rework cost, or future simulation inputs.

## Current Milestone

Completed:

- product definition and repository foundation;
- deterministic synthetic dataset generation;
- W1-K3R bill of materials;
- supplier and purchase-order relationships;
- delivery-record modeling;
- configurable custom fields and impact rules;
- data dictionary and design documentation;
- automated validation tests.

Planned but not implemented yet:

- working delivery-entry application;
- supplier performance scorecards;
- mobile-first workflows;
- Monte Carlo risk simulation;
- production planning recommendations.

## Repository Layout

```text
app/                 Future application layer
data/raw/            Synthetic source data inputs
data/processed/      Derived outputs, intentionally ignored except .gitkeep
docs/                Product, methodology, data model, and dataset documentation
notebooks/           Future exploratory analysis notebooks
src/armadillo/       Python package for data generation and future analytics logic
tests/               Automated tests
```

## Getting Started

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
python -m armadillo.data_generation
python -m pytest
```

## Validation

The validation suite checks package imports, deterministic dataset generation, required CSV files, unique IDs, foreign-key relationships, quantity and probability ranges, custom field definitions, custom field responses, impact rules, and the industry-neutral core data model.

Useful checks:

```powershell
python -m pytest
python -m compileall src tests
python -m ruff check .
python -m ruff format --check .
```

## Interpretation

All data is synthetic. Any future risk indicators should be treated as decision-support estimates, not exact predictions of real supplier behavior.
