# Data Model

This document defines the planned MVP data entities, required fields, and relationships. The core Armadillo data model is industry-agnostic: W1-K3R is only the demo dataset, not a constraint on the product. The same model should work for purchased items in electronics, machinery, apparel, food, healthcare, construction, or other supply chains.

## Entity Relationship Overview

```text
products 1---many bill_of_materials many---1 components
components 1---many supplier_components many---1 suppliers
components 1---many inventory
components 1---many purchase_orders
suppliers 1---many purchase_orders
purchase_orders 1---many delivery_records
delivery_records 1---many custom_field_responses many---1 custom_field_definitions
custom_field_definitions 1---many custom_field_impact_rules
products 1---many demand_forecast
disruption_scenarios 1---many disruption_events
suppliers/components may be affected by disruption_events
```

## Products

Represents finished goods that can be assembled.

Required fields:

- `product_id`: Stable unique product identifier, such as `W1-K3R`.
- `product_name`: Human-readable product name.
- `product_family`: Product grouping, such as `industrial_platform`, `packaged_goods`, or `machined_assembly`.
- `description`: Short synthetic description.
- `is_active`: Whether the product is included in simulation.
- `notes`: Optional scope or modeling notes.

Relationships:

- One product has many bill-of-material rows.
- One product has many demand forecast rows.

## Components

Represents purchased or assembled items required to build or fulfill a product.

Required fields:

- `component_id`: Stable unique component identifier.
- `component_name`: Human-readable component name.
- `component_category`: Category such as sensor, PCB, enclosure, power, compute, cable, or fastener.
- `unit_of_measure`: Unit used for inventory and purchase orders.
- `criticality`: Ordinal rating such as low, medium, high, or mission_critical.
- `is_substitutable`: Whether alternatives may be allowed in future scenarios.
- `shelf_life_days`: Optional shelf-life constraint.
- `notes`: Optional modeling notes.

Relationships:

- One component can appear in many bill-of-material rows.
- One component can have many qualified supplier relationships.
- One component can have many inventory records and purchase orders.

## Bill Of Materials

Defines component quantities needed per finished product.

Required fields:

- `bom_id`: Stable unique row identifier.
- `product_id`: Product reference.
- `component_id`: Component reference.
- `quantity_per_unit`: Quantity of component required per finished unit.
- `scrap_allowance_rate`: Planned extra quantity for ordinary assembly scrap.
- `effective_start_date`: Date when the BOM row becomes active.
- `effective_end_date`: Optional date when the BOM row expires.
- `is_required`: Whether the component is mandatory for production.
- `notes`: Optional engineering or planning note.

Relationships:

- Many BOM rows belong to one product.
- Many BOM rows reference one component.

## Suppliers

Represents fictional supplier organizations.

Required fields:

- `supplier_id`: Stable unique supplier identifier.
- `supplier_name`: Fictional supplier name.
- `supplier_tier`: Tier or role, such as manufacturer, distributor, or integrator.
- `region`: Synthetic operating region.
- `reliability_tier`: Rating such as high, medium, or low.
- `base_delivery_failure_rate`: Default probability of delivery failure.
- `default_payment_terms`: Optional synthetic commercial term.
- `is_active`: Whether the supplier is eligible for use.
- `notes`: Optional modeling notes.

Relationships:

- One supplier can provide many components through supplier-component rows.
- One supplier can have many purchase orders.
- One supplier may be affected by disruption events.

## Supplier-Component Relationships

Defines which suppliers are qualified for which components and the expected supply behavior.

Required fields:

- `supplier_component_id`: Stable unique relationship identifier.
- `supplier_id`: Supplier reference.
- `component_id`: Component reference.
- `qualification_status`: Status such as qualified, conditional, backup, or inactive.
- `allocation_share`: Planned sourcing share for the component.
- `min_order_quantity`: Minimum order quantity.
- `unit_cost`: Synthetic unit cost.
- `currency`: Currency code for synthetic costing.
- `lead_time_days_mean`: Expected lead time.
- `lead_time_days_std`: Lead-time variability.
- `lead_time_days_min`: Minimum plausible lead time.
- `lead_time_days_max`: Maximum plausible lead time.
- `delivery_failure_rate`: Relationship-specific delivery failure probability.
- `defect_rate`: Expected rejection rate for received units.
- `capacity_per_90_days`: Approximate maximum supply over the planning horizon.
- `notes`: Optional modeling notes.

Relationships:

- Many supplier-component rows reference one supplier.
- Many supplier-component rows reference one component.
- Purchase orders should reference a valid supplier-component relationship where practical.

## Inventory

Represents available and constrained component stock.

Required fields:

- `inventory_id`: Stable unique inventory record identifier.
- `component_id`: Component reference.
- `as_of_date`: Date of inventory snapshot.
- `on_hand_quantity`: Physical quantity in stock.
- `reserved_quantity`: Quantity allocated to other work.
- `quarantine_quantity`: Quantity pending quality review.
- `available_quantity`: Quantity available for W1-K3R planning.
- `location_id`: Synthetic location or warehouse identifier.
- `notes`: Optional modeling notes.

Relationships:

- Many inventory records reference one component.

## Purchase Orders

Represents synthetic inbound supply during or near the planning horizon.

Required fields:

- `purchase_order_id`: Stable unique purchase order identifier.
- `supplier_id`: Supplier reference.
- `component_id`: Component reference.
- `supplier_component_id`: Optional supplier-component relationship reference.
- `order_date`: Date order was placed.
- `promised_date`: Supplier-promised delivery date.
- `quantity_ordered`: Ordered quantity.
- `quantity_received`: Quantity already received, if any.
- `status`: Status such as open, partially_received, received, cancelled, or delayed.
- `priority`: Normal, expedited, or emergency.
- `notes`: Optional modeling notes.

Relationships:

- Many purchase orders reference one supplier.
- Many purchase orders reference one component.
- Purchase orders can be affected by supplier and disruption assumptions.

## Delivery Records

Represents actual receipt outcomes for purchase orders. These records are the basis for future supplier-performance tracking.

Required fields:

- `delivery_record_id`: Stable unique delivery record identifier.
- `purchase_order_id`: Purchase order reference.
- `supplier_id`: Supplier reference.
- `component_id`: Component or purchased item reference.
- `promised_date`: Date the supplier promised delivery.
- `actual_date`: Date material was actually received, or blank if not delivered.
- `ordered_quantity`: Quantity ordered on the purchase order.
- `received_quantity`: Quantity physically received.
- `accepted_quantity`: Quantity accepted for use after inspection.
- `rejected_quantity`: Quantity rejected or unusable.
- `delivery_status`: Status such as complete, late, partial, partial_late, rejected, late_with_rejection, or not_delivered.
- `issue_responsibility`: Responsible party such as none, supplier, buyer, carrier, shared, or unknown.
- `notes`: Optional receipt notes.

Relationships:

- Many delivery records reference one purchase order.
- Many delivery records reference one supplier.
- Many delivery records reference one component or purchased item.
- One delivery record can have many custom field responses.

Supported future metrics:

- On-time delivery: whether `actual_date` is on or before `promised_date`.
- OTIF: whether delivery was on time and received/accepted in full.
- Fill rate: received or accepted quantity divided by ordered quantity.
- Defect rate: rejected quantity divided by received quantity.
- Average delay: days between promised and actual dates for late deliveries.
- Non-delivery rate: share of expected deliveries with no receipt.
- Lead-time variability: variation between order, promised, and actual receipt dates.

## Custom Field Definitions

Represents user-created fields for recording delivery details that are not part of the standard delivery schema.

Required fields:

- `custom_field_id`: Stable unique custom field identifier.
- `field_name`: User-facing field name.
- `description`: Plain-language description.
- `field_type`: Type of value captured. Supported values: boolean, integer, decimal, text, single-select, date.
- `is_required`: Whether users must provide a value when the field applies.
- `is_active`: Whether the field is currently available for new responses.
- `scope`: Where the field applies. Supported values: all_deliveries, supplier, component, item_category.
- `scope_supplier_id`: Optional supplier reference when scope is supplier.
- `scope_component_id`: Optional component or item reference when scope is component.
- `scope_item_category`: Optional item category when scope is item_category.
- `allowed_values`: Delimited values for single-select fields.
- `synthetic_demo_probability`: Optional synthetic occurrence probability used only in demo data.
- `notes`: Optional modeling notes.

Relationships:

- One custom field definition can have many custom field responses.
- One custom field definition can have zero or many impact rules.

## Custom Field Responses

Stores the value entered for a custom field on a specific delivery record. Armadillo uses a definition-and-response model instead of adding one column to `delivery_records` for every custom field.

Required fields:

- `custom_field_response_id`: Stable unique response identifier.
- `delivery_record_id`: Delivery record reference.
- `custom_field_id`: Custom field definition reference.
- `value_boolean`: Boolean value when the field type is boolean.
- `value_integer`: Integer value when the field type is integer.
- `value_decimal`: Decimal value when the field type is decimal.
- `value_text`: Text value when the field type is text.
- `value_single_select`: Selected value when the field type is single-select.
- `value_date`: Date value when the field type is date.
- `recorded_at`: Date when the response was recorded.
- `notes`: Optional response note.

Rules:

- Each response should populate exactly one value column.
- The populated value column must match the custom field's `field_type`.
- Single-select responses must match the definition's `allowed_values`.

## Custom Field Impact Rules

Defines optional effects of custom fields on future scoring, usable quantity, costs, delays, or simulation inputs.

Required fields:

- `impact_rule_id`: Stable unique impact rule identifier.
- `custom_field_id`: Custom field definition reference.
- `trigger_value`: Value that activates the rule.
- `affects_supplier_quality_score`: Whether the issue should affect future supplier quality scoring.
- `usable_quantity_multiplier`: Multiplier applied to accepted or usable quantity.
- `additional_delay_days`: Extra delay days attributed to the issue.
- `additional_rework_cost_usd`: Synthetic or user-estimated rework cost.
- `available_for_simulation_input`: Whether the issue can be used by future simulation inputs.
- `is_informational_only`: Whether the field is tracked but should not affect metrics or simulation.
- `notes`: Optional explanation.

Not every tracked issue should affect simulation. Some fields are useful for operational visibility, warranty analysis, supplier conversations, or audit trails, but may not change production outcomes.

## Demand Forecast

Represents expected demand or production target for W1-K3R.

Required fields:

- `forecast_id`: Stable unique forecast identifier.
- `product_id`: Product reference.
- `forecast_date`: Date forecast was created.
- `period_start_date`: First date of demand period.
- `period_end_date`: Last date of demand period.
- `target_quantity`: Planned production or demand target.
- `demand_mean`: Expected demand quantity.
- `demand_std`: Demand variability.
- `demand_distribution`: Distribution family, such as normal, triangular, or poisson.
- `service_target`: Optional target probability or fill-rate assumption.
- `notes`: Optional modeling notes.

Relationships:

- Many forecast rows reference one product.

## Disruption Scenarios

Represents named scenario configurations and their component events.

Required fields for `disruption_scenarios`:

- `scenario_id`: Stable unique scenario identifier.
- `scenario_name`: Human-readable name.
- `scenario_type`: Baseline, supplier_outage, regional_delay, quality_escape, demand_surge, or mitigation.
- `description`: Plain-language scenario description.
- `is_baseline`: Whether this scenario is the default baseline.
- `random_seed`: Optional scenario-level seed.
- `notes`: Optional modeling notes.

Required fields for `disruption_events`:

- `event_id`: Stable unique event identifier.
- `scenario_id`: Scenario reference.
- `affected_supplier_id`: Optional supplier reference.
- `affected_component_id`: Optional component reference.
- `affected_region`: Optional synthetic region.
- `start_day`: Day offset from horizon start.
- `duration_days`: Event duration.
- `severity`: Low, medium, high, or custom numeric severity.
- `lead_time_multiplier`: Multiplier applied to sampled lead time.
- `delivery_failure_rate_delta`: Added delivery failure probability.
- `capacity_multiplier`: Multiplier applied to supplier capacity.
- `defect_rate_delta`: Added defect or rejection probability.
- `notes`: Optional modeling notes.

Relationships:

- One disruption scenario can contain many disruption events.
- Events may affect suppliers, components, regions, or a combination.

## Data Quality Rules

- All foreign keys must reference valid records.
- Quantities must be non-negative.
- Rates must be between 0 and 1.
- Custom field types must use the supported type list.
- Custom field scopes must use the supported scope list.
- Custom field responses must reference valid definitions and delivery records.
- Custom field impact rules must use non-negative costs and delays.
- Lead-time minimum must be less than or equal to lead-time mean and maximum.
- Allocation shares for each component should sum to approximately 1 across active qualified suppliers.
- Baseline scenario should exist exactly once.
- Dates should be ISO 8601 formatted.
