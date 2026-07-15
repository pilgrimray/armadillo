# AGENTS.md

## Project Intent

Armadillo is a supply-chain analytics portfolio project. Keep the work grounded in industrial electronics, manufacturing, logistics, and resilience planning. Do not introduce weapons modeling, targeting, tactical operations, or real defense-sensitive data.

## Engineering Guidance

- Use Python 3.12+.
- Keep business logic in `src/armadillo/`.
- Keep future UI code in `app/`.
- Keep synthetic source inputs in `data/raw/` and derived outputs in `data/processed/`.
- Prefer readable, testable modules over notebook-only workflows.
- Separate data loading, validation, simulation, scenario configuration, metrics, and reporting.
- Make random processes reproducible with explicit seeds.
- Treat all risk indicators as decision-support estimates, not predictions.

## Documentation Standards

- Document assumptions before implementing model behavior.
- Explain why each uncertainty is modeled and what simplification is being made.
- Keep synthetic data realistic enough for manufacturing analysis but simple enough to audit.
- Update `docs/data_model.md` when schemas or relationships change.
- Update `docs/roadmap.md` when phase boundaries change.

## Testing Standards

- Add focused tests for each new unit of simulation, data validation, and metric logic.
- Keep smoke tests fast.
- Do not require network access for tests.
- Do not depend on private or real supplier data.
