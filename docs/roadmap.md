# Roadmap

## Phase 0 - Project Definition and Repository Foundation

Status: complete when initial scaffolding, documentation, package metadata, and smoke tests exist.

Deliverables:

- Repository structure.
- Product requirements.
- Methodology notes.
- Assumptions.
- Data model.
- Minimal Python package.
- Smoke test.

## Phase 1 - Synthetic Data Foundation

Planned deliverables:

- Synthetic W1-K3R product data.
- Component master with approximately 12 components.
- Supplier master with approximately 8-10 suppliers.
- Bill of materials.
- Supplier-component qualification matrix.
- Initial inventory, purchase orders, demand forecast, and baseline scenario files.
- Data validation utilities and tests.

## Phase 1.5 - Industry-Agnostic Delivery Tracking Model

Status: complete when delivery records, custom field definitions, custom field responses, impact rules, documentation, and validation tests exist.

Deliverables:

- Delivery records linked to purchase orders, suppliers, and purchased items.
- Flexible custom field definition-and-response model.
- Optional impact rules for supplier quality scoring, usable quantity, delay, rework cost, and future simulation inputs.
- Demo custom fields such as wrong color, damaged packaging, missing certification documents, and rework required.
- Validation tests for field types, scopes, relationships, impact rules, and industry-neutral core modeling.

## Phase 2 - Core Simulation Engine

Planned deliverables:

- Reproducible Monte Carlo runner.
- Demand, lead-time, delivery failure, defect, and disruption sampling.
- Production feasibility calculation from BOM and available components.
- Run-level result storage.
- Unit and integration tests.

## Phase 3 - Metrics and Scenario Comparison

Planned deliverables:

- Expected production.
- Target-attainment probability.
- Production percentiles.
- Bottleneck frequency.
- Expected lost production.
- Supplier dependency risk.
- Baseline versus mitigation comparison.

## Phase 4 - Streamlit Dashboard

Planned deliverables:

- Scenario selector.
- Production distribution visualization.
- Bottleneck ranking.
- Supplier risk view.
- Mitigation comparison view.
- Assumption and methodology panels.

## Phase 5 - Portfolio Polish

Planned deliverables:

- End-to-end reproducibility instructions.
- Example narrative analysis.
- Visual QA and README improvements.
- Optional hosted demo or recorded walkthrough.
