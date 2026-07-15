# Product Requirements

## Project Summary

Armadillo is an industry-agnostic synthetic supply-chain resilience simulator. The demo dataset uses an industrial electronics product called W1-K3R, but the product should support configurable purchased-item supply chains across different industries. It will estimate how uncertain demand, supplier lead times, delivery failures, defects, and temporary disruptions can affect production over a 90-day planning horizon.

The project is designed as a portfolio artifact for analytics, manufacturing, procurement, and logistics roles. It demonstrates analytical framing, simulation design, configurable data modeling, and clear communication of uncertainty without modeling weapons, targeting, or operational activity.

## Users

- Operations analyst comparing production risks across mitigation strategies.
- Supply-chain planner evaluating supplier dependency and inventory buffers.
- Procurement user recording supplier delivery outcomes and quality issues.
- Manufacturing manager identifying components that constrain output.
- Hiring manager or reviewer assessing analytical engineering maturity.

## Product Scope

### In Scope for MVP

- Synthetic W1-K3R product and component master data.
- Bill of materials with approximately 12 components.
- Approximately 8-10 fictional suppliers.
- 90-day planning horizon.
- 500-unit production target.
- Monte Carlo simulation with at least 1,000 runs.
- Scenario comparison for mitigation options such as secondary sourcing, safety stock, and expedited orders.
- Delivery outcome records that support future supplier-performance metrics.
- User-defined custom fields for delivery issues and receipt observations.
- Optional impact rules that decide whether a custom issue affects scoring, quantity, delay, cost, or future simulation inputs.
- Decision-support metrics and documented assumptions.

### Out of Scope

- Real supplier, military, or proprietary data.
- Weapons performance, targeting, tactical planning, or operational activity.
- Automated procurement recommendations.
- Financial accounting or contract optimization.
- Full production scheduling optimization.
- Supplier scorecard UI or database workflow in Phase 1.5.

## Core Questions

- How much production should planners expect under baseline uncertainty?
- What is the probability of meeting a target production quantity?
- Which components most often constrain production?
- Which suppliers create the highest dependency risk?
- Which mitigation scenarios produce the largest improvement in resilience?
- Which delivery issues should affect future supplier scoring or simulation assumptions?

## Main Outputs

- Expected production.
- Probability of meeting production target.
- Production outcome percentiles.
- Bottleneck frequency by component.
- Expected lost production.
- Supplier dependency risk.
- Comparison of mitigation scenarios.

## MVP Acceptance Criteria

The MVP is complete when:

- The project includes documented synthetic inputs for W1-K3R, components, suppliers, inventory, purchase orders, demand, and disruptions.
- Delivery records can support on-time delivery, OTIF, fill rate, defect rate, delay, non-delivery, and lead-time variability calculations.
- Custom fields can be defined without adding new columns to delivery records.
- Custom fields can remain informational or be configured to affect future analytical inputs.
- The simulator runs at least 1,000 reproducible Monte Carlo runs across a 90-day horizon.
- Results include expected production, target-attainment probability, production percentiles, expected lost production, bottleneck frequency, supplier dependency risk, and mitigation comparison.
- The random seed, planning horizon, run count, demand assumptions, lead-time assumptions, disruption assumptions, and defect assumptions are configurable.
- Simulation logic is implemented in `src/armadillo/` and can run independently of the future UI.
- A user can reproduce the baseline run from repository instructions.
- Automated tests cover data validation, core simulation behavior, and metric calculations.
- Documentation states that outputs are decision-support estimates rather than exact predictions.

## Phase 0 Acceptance Criteria

Phase 0 is complete when:

- Git is initialized.
- Required repository directories exist.
- Core documentation files exist.
- Minimal Python package configuration exists.
- A basic import smoke test passes.
- No business logic, dashboard, or full simulation engine is implemented.
