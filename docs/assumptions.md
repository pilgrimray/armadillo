# Assumptions

## Product Context

- W1-K3R is a fictional compact aerial imaging and inspection platform used for industrial monitoring, infrastructure inspection, and emergency response.
- The product is modeled as an assembled industrial electronics platform, not as a weapon system.
- The project avoids targeting, weapons effects, tactical employment, and operational military recommendations.

## Planning Horizon

- Initial horizon: 90 calendar days.
- Initial production target: 500 finished W1-K3R units.
- Initial Monte Carlo target: 1,000 runs.
- Time granularity for MVP: daily periods across the 90-day planning horizon.
- Rationale: daily periods are granular enough to model lead-time delays, inbound purchase orders, temporary disruptions, and inventory availability while keeping the MVP simpler than a detailed production scheduler.

## Supply Chain

- Approximately 12 components will be included in the bill of materials.
- Approximately 8-10 fictional suppliers will be included.
- Some components may have multiple qualified suppliers.
- Some components may be single-source to create realistic dependency risk.
- Supplier names, countries, regions, costs, and reliability profiles will be fictional.

## Demand

- Demand will be synthetic and uncertain around a baseline forecast.
- Demand variability should be plausible for low-volume industrial electronics production.
- The initial MVP may model aggregate target demand rather than customer-level orders.

## Inventory and Procurement

- Opening inventory will be synthetic.
- Purchase orders will be synthetic and may be open at the start of the planning horizon.
- The MVP will not optimize purchasing decisions unless a mitigation scenario explicitly changes order timing, supplier choice, or buffer stock.

## Quality

- Component defects or rejections will reduce usable received quantity.
- Defect assumptions should be component-specific and documented.
- The MVP will not model detailed rework loops unless added in a later phase.

## Disruptions

- Disruptions are temporary and scenario-driven.
- Disruptions may affect one supplier, one region, or one component family.
- Disruption effects may include reduced delivery probability, delayed lead times, or partial capacity loss.

## Interpretation

- Outputs are decision-support estimates.
- Results should be presented as ranges and probabilities, not single-point certainty.
- Sensitivity to assumptions should be made visible in later phases.
