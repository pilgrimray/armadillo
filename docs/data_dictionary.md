# Data Dictionary

The Phase 1 dataset is stored in `data/raw/` as CSV files. All records are synthetic and refer only to the fictional W1-K3R industrial inspection platform.

Phase 1.5 adds delivery-performance and custom-field tables. These tables are industry-agnostic and can track delivery issues for any purchased item, not only the W1-K3R demo dataset.

## Common Conventions

- IDs are stable strings such as `CMP-001`, `SUP-001`, and `PO-001`.
- Dates use ISO format: `YYYY-MM-DD`.
- Currency values are in USD.
- Lead-time values are in days.
- Probability and rate fields use decimal values from `0` to `1`.
- Boolean fields use `true` or `false`.

## products.csv

| Field | Meaning |
| --- | --- |
| `product_id` | Unique product identifier. |
| `product_name` | Human-readable product name. |
| `product_family` | Product grouping. |
| `description` | Synthetic product description. |
| `is_active` | Whether the product is included in planning. |
| `notes` | Scope or modeling notes. |

## components.csv

| Field | Meaning |
| --- | --- |
| `component_id` | Unique component identifier. |
| `component_name` | Human-readable component name. |
| `component_category` | Functional category. |
| `unit_of_measure` | Unit used for inventory, orders, and BOM quantities. |
| `criticality` | Planning importance of the component. |
| `is_substitutable` | Whether substitution may be considered in future scenarios. |
| `shelf_life_days` | Optional shelf-life assumption. |
| `notes` | Modeling notes. |

## bill_of_materials.csv

| Field | Meaning |
| --- | --- |
| `bom_id` | Unique BOM row identifier. |
| `product_id` | Product reference. |
| `component_id` | Component reference. |
| `quantity_per_unit` | Quantity required for one finished W1-K3R unit. |
| `scrap_allowance_rate` | Planning allowance for ordinary assembly scrap. |
| `effective_start_date` | Start date for the BOM row. |
| `effective_end_date` | Optional end date. |
| `is_required` | Whether the component is required for production. |
| `notes` | BOM note. |

## suppliers.csv

| Field | Meaning |
| --- | --- |
| `supplier_id` | Unique supplier identifier. |
| `supplier_name` | Fictional supplier name. |
| `supplier_tier` | Supplier role. |
| `region` | Synthetic operating region. |
| `reliability_tier` | Qualitative reliability rating. |
| `base_delivery_failure_rate` | Default delivery failure probability. |
| `default_payment_terms` | Synthetic commercial term. |
| `is_active` | Whether the supplier is active. |
| `notes` | Modeling notes. |

## supplier_components.csv

| Field | Meaning |
| --- | --- |
| `supplier_component_id` | Unique supplier-component relationship ID. |
| `supplier_id` | Supplier reference. |
| `component_id` | Component reference. |
| `qualification_status` | Qualified, backup, conditional, or inactive status. |
| `allocation_share` | Planned sourcing share for the component. |
| `min_order_quantity` | Minimum order quantity. |
| `unit_cost` | Synthetic unit cost in USD. |
| `currency` | Currency code; currently `USD`. |
| `lead_time_days_mean` | Expected lead time in days. |
| `lead_time_days_std` | Lead-time variability in days. |
| `lead_time_days_min` | Minimum plausible lead time in days. |
| `lead_time_days_max` | Maximum plausible lead time in days. |
| `delivery_failure_rate` | Relationship-specific delivery failure probability. |
| `defect_rate` | Expected rejected share of received units. |
| `capacity_per_90_days` | Approximate maximum supply during the planning horizon. |
| `notes` | Modeling notes. |

## inventory.csv

| Field | Meaning |
| --- | --- |
| `inventory_id` | Unique inventory record ID. |
| `component_id` | Component reference. |
| `as_of_date` | Inventory snapshot date. |
| `on_hand_quantity` | Physical stock on hand. |
| `reserved_quantity` | Stock reserved for other work. |
| `quarantine_quantity` | Stock pending quality review. |
| `available_quantity` | Stock available for W1-K3R planning. |
| `location_id` | Synthetic warehouse identifier. |
| `notes` | Modeling notes. |

## purchase_orders.csv

| Field | Meaning |
| --- | --- |
| `purchase_order_id` | Unique purchase order ID. |
| `supplier_id` | Supplier reference. |
| `component_id` | Component reference. |
| `supplier_component_id` | Supplier-component relationship reference. |
| `order_date` | Order placement date. |
| `promised_date` | Expected arrival date. |
| `quantity_ordered` | Ordered quantity. |
| `quantity_received` | Quantity already received. |
| `status` | Order status. |
| `priority` | Normal or expedited handling. |
| `notes` | Modeling notes. |

## delivery_records.csv

| Field | Meaning |
| --- | --- |
| `delivery_record_id` | Unique delivery outcome record. |
| `purchase_order_id` | Purchase order reference. |
| `supplier_id` | Supplier reference. |
| `component_id` | Component or purchased item reference. |
| `promised_date` | Date promised by the supplier. |
| `actual_date` | Actual receipt date. |
| `ordered_quantity` | Quantity ordered. |
| `received_quantity` | Quantity physically received. |
| `accepted_quantity` | Quantity accepted for use. |
| `rejected_quantity` | Quantity rejected or unusable. |
| `delivery_status` | Receipt status. |
| `issue_responsibility` | Party responsible for the issue, when known. |
| `notes` | Receipt notes. |

## custom_field_definitions.csv

| Field | Meaning |
| --- | --- |
| `custom_field_id` | Unique user-created field ID. |
| `field_name` | User-facing field name. |
| `description` | Description of what the field captures. |
| `field_type` | Value type: boolean, integer, decimal, text, single-select, or date. |
| `is_required` | Whether the field is required when applicable. |
| `is_active` | Whether the field is available for new responses. |
| `scope` | Field scope: all_deliveries, supplier, component, or item_category. |
| `scope_supplier_id` | Supplier target when scope is supplier. |
| `scope_component_id` | Component or item target when scope is component. |
| `scope_item_category` | Category target when scope is item_category. |
| `allowed_values` | Delimited option list for single-select fields. |
| `synthetic_demo_probability` | Optional demo occurrence probability, not a real-world estimate. |
| `notes` | Modeling notes. |

## custom_field_responses.csv

| Field | Meaning |
| --- | --- |
| `custom_field_response_id` | Unique response ID. |
| `delivery_record_id` | Delivery record reference. |
| `custom_field_id` | Custom field definition reference. |
| `value_boolean` | Boolean response value. |
| `value_integer` | Integer response value. |
| `value_decimal` | Decimal response value. |
| `value_text` | Text response value. |
| `value_single_select` | Single-select response value. |
| `value_date` | Date response value. |
| `recorded_at` | Date the value was recorded. |
| `notes` | Response note. |

## custom_field_impact_rules.csv

| Field | Meaning |
| --- | --- |
| `impact_rule_id` | Unique impact rule ID. |
| `custom_field_id` | Custom field definition reference. |
| `trigger_value` | Value that activates the rule. |
| `affects_supplier_quality_score` | Whether the field should affect future supplier quality scoring. |
| `usable_quantity_multiplier` | Multiplier for usable quantity. |
| `additional_delay_days` | Extra delay days caused by the issue. |
| `additional_rework_cost_usd` | Rework or handling cost in USD. |
| `available_for_simulation_input` | Whether this issue can feed future simulation inputs. |
| `is_informational_only` | Whether the field is tracked without model impact. |
| `notes` | Explanation of the rule. |

## demand_forecast.csv

| Field | Meaning |
| --- | --- |
| `forecast_id` | Unique forecast ID. |
| `product_id` | Product reference. |
| `forecast_date` | Date the forecast is issued. |
| `period_start_date` | First date of the planning horizon. |
| `period_end_date` | Last date of the planning horizon. |
| `target_quantity` | Production target for the horizon. |
| `demand_mean` | Expected demand. |
| `demand_std` | Demand variability assumption. |
| `demand_distribution` | Planned distribution family. |
| `service_target` | Desired service or attainment target. |
| `notes` | Modeling notes. |

## disruption_scenarios.csv

| Field | Meaning |
| --- | --- |
| `scenario_id` | Unique scenario ID. |
| `scenario_name` | Human-readable scenario name. |
| `scenario_type` | Scenario category. |
| `description` | Plain-language scenario description. |
| `is_baseline` | Whether the row is the baseline scenario. |
| `random_seed` | Seed used for reproducibility. |
| `event_id` | Optional disruption event ID. |
| `affected_supplier_id` | Optional affected supplier. |
| `affected_component_id` | Optional affected component. |
| `affected_region` | Optional affected region. |
| `start_day` | Day offset from horizon start. |
| `duration_days` | Duration of disruption. |
| `severity` | Qualitative severity. |
| `lead_time_multiplier` | Lead-time multiplier during the event. |
| `delivery_failure_rate_delta` | Added delivery failure probability. |
| `capacity_multiplier` | Capacity multiplier during the event. |
| `defect_rate_delta` | Added defect probability. |
| `notes` | Modeling notes. |
