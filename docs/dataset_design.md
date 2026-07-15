# Dataset Design

## Plain-Language Summary

The Phase 1 dataset describes a fictional company building W1-K3R, an unarmed compact aerial imaging and inspection platform. The production target is 500 finished units over 90 daily planning periods. The dataset is synthetic, deterministic, and designed for later simulation work.

Armadillo itself is industry-agnostic. W1-K3R is a demo product chosen to make the portfolio dataset concrete; the core model is intended to work for any configurable purchased-item supply chain.

It is intentionally realistic enough to expose supply-chain tradeoffs, but it is not based on real suppliers, real products, sensitive data, weapons, targeting, or military operations.

## Why Each Component Exists

- Airframe kit: the structural body needed for each finished unit.
- Electric motor: four motors are required per unit, making this a high-volume propulsion item.
- Propeller set: one matched set is needed per unit and is easier to source than motors.
- Flight controller: coordinates control electronics and is important for assembly readiness.
- Navigation module: provides navigation and positioning inputs for inspection use cases.
- Radio module: enables industrial communications and remote monitoring workflows.
- Optical sensor: the main imaging payload, intentionally modeled as a high-criticality item.
- Compute module: handles onboard processing, also modeled as a high-criticality item.
- Battery pack: two packs are required per unit, making it volume-heavy and operationally visible.
- Power distribution board: routes power across the platform electronics.
- Wiring harness: connects subsystems and is required for final assembly.
- Fastener set: low-cost but necessary hardware for physical assembly.

## Intended Bottlenecks

Optical sensors and compute modules are intended to be the main potential bottlenecks. They have long lead times, single approved suppliers, imperfect delivery reliability, meaningful defect rates, and purchase orders arriving later in the 90-day horizon.

Airframe kits are also single-sourced and may constrain production if inbound deliveries slip. Battery packs look important because each W1-K3R needs two packs, but the dataset gives batteries two suppliers, stronger inbound coverage, and larger capacity so they are not automatically the main bottleneck.

## Single-Source Dependency

The following components have only one approved supplier:

- Airframe kit: `CMP-001`
- Optical sensor: `CMP-007`
- Compute module: `CMP-008`
- Wiring harness: `CMP-011`
- Fastener set: `CMP-012`

This creates meaningful dependency risk while still leaving enough diversified components to compare risk types.

## Dual-Source Coverage

Several components have two supplier relationships, including electric motors, propeller sets, flight controllers, navigation modules, radio modules, battery packs, and power distribution boards. Some suppliers provide more than one component, which lets future analysis distinguish component risk from supplier concentration risk.

## Artificial Assumptions

- Supplier names, regions, prices, lead times, defect rates, and capacities are fictional.
- The 500-unit target is chosen to make component constraints visible without making failure inevitable.
- Opening inventory is deliberately insufficient to build all 500 units without inbound purchase orders.
- Purchase order dates are selected to create a mix of early, middle, and late arrivals.
- Disruption scenarios are simplified and stored in one CSV for Phase 1.
- The dataset does not model production labor, factory capacity, detailed scheduling, rework loops, or procurement optimization.

## Why This Dataset Is Useful For Simulation

The dataset includes the core ingredients needed for Monte Carlo simulation later:

- a product and bill of materials;
- component inventory;
- supplier qualification and sourcing shares;
- lead-time variability;
- delivery failure probabilities;
- defect rates;
- open purchase orders;
- demand target and uncertainty;
- disruption scenarios.

Because the data has both diversified and single-source components, later simulation can estimate which constraints matter most under different assumptions and mitigation strategies.

## Risk Indicators Are Not Predictions

The future risk indicators from this dataset will be decision-support estimates, not predictions of real supplier behavior. They will describe how the synthetic W1-K3R supply chain behaves under documented assumptions. Any bottleneck frequency, supplier dependency score, or production percentile should be interpreted as a planning signal for this fictional scenario, not a claim about real companies, regions, or supply markets.

## Delivery Tracking and Custom Fields

Phase 1.5 adds demo delivery records and user-defined custom fields. This prepares Armadillo for future supplier-performance tracking without building the UI, database, scorecard, or simulation engine yet.

The demo custom fields include:

- Wrong color: scoped to the W1-K3R propeller set (`CMP-003`) with a synthetic demonstration occurrence probability of 8%. This is not a real-world estimate.
- Packaging damaged: available for all deliveries and currently informational in the demo impact rules.
- Certification documents missing: scoped to the power item category and configured as a potential delay/scoring issue.
- Rework required: available for all deliveries with options of none, minor, and major.
- Temperature at receipt and remaining shelf life days: cross-industry examples showing that custom fields can cover regulated, perishable, or sensitive materials.

Custom field values are stored in `custom_field_responses.csv`, linked to `delivery_records.csv` and `custom_field_definitions.csv`. The delivery table does not gain a new column for every field. That design keeps the model simple and extensible as procurement users create their own fields.

Not every tracked issue should affect simulation. Some fields are useful for context, audits, supplier conversations, or later review. Impact rules decide whether an issue affects future supplier scoring, usable quantity, delay, rework cost, simulation inputs, or remains informational only.
