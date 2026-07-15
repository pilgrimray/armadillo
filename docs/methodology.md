# Methodology

## Analytical Framing

Armadillo will use Monte Carlo simulation to estimate a range of possible production outcomes for W1-K3R under supply-chain uncertainty. Each run will represent one plausible 90-day planning horizon using daily time periods. Aggregated results will describe distributions, bottlenecks, and relative scenario performance.

Outputs are not exact predictions. They are decision-support estimates based on explicit assumptions, synthetic data, and simplified operational rules.

## Planned Simulation Flow

1. Load synthetic product, component, supplier, inventory, purchase order, demand, and disruption data.
2. Validate schemas and relationship integrity.
3. For each Monte Carlo run:
   - sample demand across 90 daily periods;
   - sample supplier lead times and delivery failures;
   - sample component defect or rejection outcomes;
   - apply temporary supplier disruptions;
   - estimate available component quantities;
   - calculate feasible W1-K3R production from the bill of materials;
   - record bottleneck components and lost production.
4. Aggregate run-level outcomes into decision metrics.
5. Compare baseline and mitigation scenarios.

## Time Period Decision

The MVP will use daily time periods across the 90-day planning horizon. Daily periods are detailed enough to represent supplier delays, purchase order arrivals, temporary disruptions, and changing component availability without adding the complexity of hourly scheduling or shop-floor dispatch logic. This keeps the first simulator understandable, reproducible, and aligned with tactical supply-chain planning.

## Planned Uncertainty Models

| Uncertainty | Initial Modeling Approach | Notes |
| --- | --- | --- |
| Demand variability | Distribution around forecast demand | Keep transparent and configurable. |
| Supplier lead-time variability | Supplier-component lead-time distribution | Start simple, then refine by supplier reliability tier. |
| Supplier delivery failure | Bernoulli event per purchase order or delivery cycle | May be affected by disruptions. |
| Component defect/rejection rate | Binomial rejection count on received units | Rates should be component-specific. |
| Temporary supplier disruption | Scenario event with start day, duration, and severity | Can increase lead time, reduce capacity, or block deliveries. |

## Planned Metrics

- Expected production: mean completed W1-K3R units across runs.
- Probability of meeting target: share of runs where production meets or exceeds target.
- Production percentiles: p5, p10, p25, p50, p75, p90, and p95.
- Bottleneck frequency: share of runs where a component is production-limiting.
- Expected lost production: target production minus simulated production, floored at zero.
- Supplier dependency risk: exposure score based on single-source components, constrained supply share, disruption exposure, and component criticality.
- Scenario lift: difference between mitigation and baseline metrics.

## Reproducibility

- All stochastic runs should accept an explicit random seed.
- Synthetic input files should be version-controlled unless too large.
- Processed outputs should be reproducible from raw inputs and code.
- Method changes should be documented in `docs/methodology.md`.

## Limitations

- Synthetic data cannot represent any real supplier network.
- The MVP will simplify production scheduling, procurement constraints, and capacity planning.
- Risk scores should support comparison and prioritization, not replace expert judgment.
