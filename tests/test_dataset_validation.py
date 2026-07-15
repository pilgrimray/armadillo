import csv
import filecmp
from datetime import date, timedelta
from pathlib import Path

from armadillo.data_generation import FIELDNAMES, generate_raw_data

RAW_DATA_DIR = Path("data/raw")
REQUIRED_FILES = set(FIELDNAMES)
PRODUCT_ID = "W1-K3R"
HORIZON_START = date.fromisoformat("2026-07-01")
HORIZON_END = HORIZON_START + timedelta(days=89)
EARLIEST_ORDER_DATE = HORIZON_START - timedelta(days=45)
VALID_CUSTOM_FIELD_TYPES = {"boolean", "integer", "decimal", "text", "single-select", "date"}
VALID_CUSTOM_FIELD_SCOPES = {"all_deliveries", "supplier", "component", "item_category"}
VALID_DELIVERY_STATUSES = {
    "complete",
    "late",
    "partial",
    "partial_late",
    "rejected",
    "late_with_rejection",
    "not_delivered",
}
VALID_ISSUE_RESPONSIBILITIES = {"none", "supplier", "buyer", "carrier", "shared", "unknown"}


def read_csv(filename: str) -> list[dict[str, str]]:
    with (RAW_DATA_DIR / filename).open(newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def ids(rows: list[dict[str, str]], column: str) -> set[str]:
    return {row[column] for row in rows}


def assert_unique(rows: list[dict[str, str]], column: str) -> None:
    values = [row[column] for row in rows]
    assert len(values) == len(set(values)), f"{column} contains duplicate values"


def test_required_files_exist() -> None:
    existing = {path.name for path in RAW_DATA_DIR.glob("*.csv")}
    assert REQUIRED_FILES <= existing


def test_ids_are_unique() -> None:
    unique_checks = {
        "products.csv": "product_id",
        "components.csv": "component_id",
        "bill_of_materials.csv": "bom_id",
        "suppliers.csv": "supplier_id",
        "supplier_components.csv": "supplier_component_id",
        "inventory.csv": "inventory_id",
        "purchase_orders.csv": "purchase_order_id",
        "delivery_records.csv": "delivery_record_id",
        "custom_field_definitions.csv": "custom_field_id",
        "custom_field_responses.csv": "custom_field_response_id",
        "custom_field_impact_rules.csv": "impact_rule_id",
        "demand_forecast.csv": "forecast_id",
    }
    for filename, column in unique_checks.items():
        assert_unique(read_csv(filename), column)

    disruption_event_ids = [
        row["event_id"] for row in read_csv("disruption_scenarios.csv") if row["event_id"]
    ]
    assert len(disruption_event_ids) == len(set(disruption_event_ids))


def test_foreign_key_relationships_are_valid() -> None:
    product_ids = ids(read_csv("products.csv"), "product_id")
    component_ids = ids(read_csv("components.csv"), "component_id")
    supplier_ids = ids(read_csv("suppliers.csv"), "supplier_id")
    supplier_component_ids = ids(read_csv("supplier_components.csv"), "supplier_component_id")
    purchase_order_ids = ids(read_csv("purchase_orders.csv"), "purchase_order_id")
    delivery_record_ids = ids(read_csv("delivery_records.csv"), "delivery_record_id")
    custom_field_ids = ids(read_csv("custom_field_definitions.csv"), "custom_field_id")
    scenario_ids = ids(read_csv("disruption_scenarios.csv"), "scenario_id")

    assert product_ids == {PRODUCT_ID}

    for row in read_csv("bill_of_materials.csv"):
        assert row["product_id"] in product_ids
        assert row["component_id"] in component_ids

    for row in read_csv("supplier_components.csv"):
        assert row["supplier_id"] in supplier_ids
        assert row["component_id"] in component_ids

    for row in read_csv("inventory.csv"):
        assert row["component_id"] in component_ids

    for row in read_csv("purchase_orders.csv"):
        assert row["supplier_id"] in supplier_ids
        assert row["component_id"] in component_ids
        assert row["supplier_component_id"] in supplier_component_ids

    for row in read_csv("delivery_records.csv"):
        assert row["purchase_order_id"] in purchase_order_ids
        assert row["supplier_id"] in supplier_ids
        assert row["component_id"] in component_ids

    for row in read_csv("custom_field_definitions.csv"):
        if row["scope_supplier_id"]:
            assert row["scope_supplier_id"] in supplier_ids
        if row["scope_component_id"]:
            assert row["scope_component_id"] in component_ids

    for row in read_csv("custom_field_responses.csv"):
        assert row["delivery_record_id"] in delivery_record_ids
        assert row["custom_field_id"] in custom_field_ids

    for row in read_csv("custom_field_impact_rules.csv"):
        assert row["custom_field_id"] in custom_field_ids

    for row in read_csv("demand_forecast.csv"):
        assert row["product_id"] in product_ids

    for row in read_csv("disruption_scenarios.csv"):
        assert row["scenario_id"] in scenario_ids
        if row["affected_supplier_id"]:
            assert row["affected_supplier_id"] in supplier_ids
        if row["affected_component_id"]:
            assert row["affected_component_id"] in component_ids


def test_quantities_and_prices_are_positive() -> None:
    for row in read_csv("bill_of_materials.csv"):
        assert float(row["quantity_per_unit"]) > 0

    for row in read_csv("supplier_components.csv"):
        assert float(row["min_order_quantity"]) > 0
        assert float(row["unit_cost"]) > 0
        assert row["currency"] == "USD"
        assert float(row["lead_time_days_mean"]) > 0
        assert float(row["lead_time_days_std"]) > 0
        assert float(row["lead_time_days_min"]) > 0
        assert float(row["lead_time_days_max"]) >= float(row["lead_time_days_mean"])
        assert float(row["capacity_per_90_days"]) > 0

    for row in read_csv("inventory.csv"):
        assert float(row["on_hand_quantity"]) >= 0
        assert float(row["reserved_quantity"]) >= 0
        assert float(row["quarantine_quantity"]) >= 0
        assert float(row["available_quantity"]) >= 0
        assert float(row["on_hand_quantity"]) >= (
            float(row["reserved_quantity"]) + float(row["quarantine_quantity"])
        )

    for row in read_csv("purchase_orders.csv"):
        assert float(row["quantity_ordered"]) > 0
        assert float(row["quantity_received"]) >= 0

    for row in read_csv("delivery_records.csv"):
        assert float(row["ordered_quantity"]) > 0
        assert float(row["received_quantity"]) >= 0
        assert float(row["accepted_quantity"]) >= 0
        assert float(row["rejected_quantity"]) >= 0
        assert float(row["received_quantity"]) == (
            float(row["accepted_quantity"]) + float(row["rejected_quantity"])
        )
        assert float(row["ordered_quantity"]) >= float(row["received_quantity"])

    for row in read_csv("demand_forecast.csv"):
        assert float(row["target_quantity"]) > 0
        assert float(row["demand_mean"]) > 0
        assert float(row["demand_std"]) > 0


def test_probabilities_are_between_zero_and_one() -> None:
    probability_columns = {
        "suppliers.csv": ["base_delivery_failure_rate"],
        "supplier_components.csv": [
            "allocation_share",
            "delivery_failure_rate",
            "defect_rate",
        ],
        "bill_of_materials.csv": ["scrap_allowance_rate"],
        "demand_forecast.csv": ["service_target"],
        "disruption_scenarios.csv": [
            "delivery_failure_rate_delta",
            "capacity_multiplier",
            "defect_rate_delta",
        ],
        "custom_field_definitions.csv": ["synthetic_demo_probability"],
        "custom_field_impact_rules.csv": [
            "usable_quantity_multiplier",
        ],
    }

    for filename, columns in probability_columns.items():
        for row in read_csv(filename):
            for column in columns:
                if row[column] != "":
                    value = float(row[column])
                    assert 0 <= value <= 1, f"{filename} {column} out of range"


def test_every_bom_component_has_at_least_one_supplier() -> None:
    bom_components = ids(read_csv("bill_of_materials.csv"), "component_id")
    supplied_components = ids(read_csv("supplier_components.csv"), "component_id")
    assert bom_components <= supplied_components


def test_purchase_order_arrival_dates_are_sensible() -> None:
    for row in read_csv("purchase_orders.csv"):
        order_date = date.fromisoformat(row["order_date"])
        promised_date = date.fromisoformat(row["promised_date"])
        assert EARLIEST_ORDER_DATE <= order_date <= HORIZON_END
        assert HORIZON_START <= promised_date <= HORIZON_END
        assert order_date <= promised_date


def test_delivery_records_support_standard_supplier_metrics() -> None:
    purchase_orders = {row["purchase_order_id"]: row for row in read_csv("purchase_orders.csv")}

    for row in read_csv("delivery_records.csv"):
        promised_date = date.fromisoformat(row["promised_date"])
        actual_date = date.fromisoformat(row["actual_date"])
        assert HORIZON_START <= promised_date <= HORIZON_END
        assert HORIZON_START <= actual_date <= HORIZON_END + timedelta(days=14)
        assert row["delivery_status"] in VALID_DELIVERY_STATUSES
        assert row["issue_responsibility"] in VALID_ISSUE_RESPONSIBILITIES

        purchase_order = purchase_orders[row["purchase_order_id"]]
        assert row["supplier_id"] == purchase_order["supplier_id"]
        assert row["component_id"] == purchase_order["component_id"]
        assert row["promised_date"] == purchase_order["promised_date"]
        assert float(row["ordered_quantity"]) == float(purchase_order["quantity_ordered"])


def test_bom_quantities_are_consistent_with_w1k3r_design() -> None:
    expected_quantities = {
        "CMP-001": 1,
        "CMP-002": 4,
        "CMP-003": 1,
        "CMP-004": 1,
        "CMP-005": 1,
        "CMP-006": 1,
        "CMP-007": 1,
        "CMP-008": 1,
        "CMP-009": 2,
        "CMP-010": 1,
        "CMP-011": 1,
        "CMP-012": 1,
    }
    actual_quantities = {
        row["component_id"]: int(row["quantity_per_unit"])
        for row in read_csv("bill_of_materials.csv")
    }
    assert actual_quantities == expected_quantities


def test_custom_field_types_and_scopes_are_valid() -> None:
    definitions = read_csv("custom_field_definitions.csv")

    for row in definitions:
        assert row["field_type"] in VALID_CUSTOM_FIELD_TYPES
        assert row["scope"] in VALID_CUSTOM_FIELD_SCOPES
        assert row["is_required"] in {"true", "false"}
        assert row["is_active"] in {"true", "false"}

        if row["field_type"] == "single-select":
            assert row["allowed_values"]

        if row["scope"] == "supplier":
            assert row["scope_supplier_id"]
        if row["scope"] == "component":
            assert row["scope_component_id"]
        if row["scope"] == "item_category":
            assert row["scope_item_category"]

    wrong_color = next(row for row in definitions if row["field_name"] == "Wrong color")
    assert wrong_color["scope_component_id"] == "CMP-003"
    assert float(wrong_color["synthetic_demo_probability"]) == 0.080


def test_custom_field_responses_store_values_flexibly() -> None:
    definitions = {row["custom_field_id"]: row for row in read_csv("custom_field_definitions.csv")}
    value_columns = [
        "value_boolean",
        "value_integer",
        "value_decimal",
        "value_text",
        "value_single_select",
        "value_date",
    ]

    for row in read_csv("custom_field_responses.csv"):
        definition = definitions[row["custom_field_id"]]
        provided_values = [column for column in value_columns if row[column] != ""]
        assert len(provided_values) == 1

        field_type = definition["field_type"]
        if field_type == "boolean":
            assert row["value_boolean"] in {"true", "false"}
        if field_type == "integer":
            assert row["value_integer"].isdigit()
        if field_type == "decimal":
            float(row["value_decimal"])
        if field_type == "text":
            assert row["value_text"]
        if field_type == "single-select":
            allowed_values = set(definition["allowed_values"].split("|"))
            assert row["value_single_select"] in allowed_values
        if field_type == "date":
            date.fromisoformat(row["value_date"])


def test_custom_field_impact_rules_are_valid() -> None:
    for row in read_csv("custom_field_impact_rules.csv"):
        assert row["affects_supplier_quality_score"] in {"true", "false"}
        assert row["available_for_simulation_input"] in {"true", "false"}
        assert row["is_informational_only"] in {"true", "false"}
        assert 0 <= float(row["usable_quantity_multiplier"]) <= 1
        assert int(row["additional_delay_days"]) >= 0
        assert float(row["additional_rework_cost_usd"]) >= 0

        has_model_impact = (
            row["affects_supplier_quality_score"] == "true"
            or row["available_for_simulation_input"] == "true"
            or float(row["usable_quantity_multiplier"]) < 1
            or int(row["additional_delay_days"]) > 0
            or float(row["additional_rework_cost_usd"]) > 0
        )
        assert (row["is_informational_only"] == "true") is not has_model_impact


def test_core_data_model_has_no_industry_specific_assumptions() -> None:
    text = Path("docs/data_model.md").read_text(encoding="utf-8").lower()
    industry_specific_terms = {
        "aerial",
        "drone",
        "propeller",
        "flight controller",
        "deftech",
        "weapon",
        "targeting",
        "military",
    }
    assert not any(term in text for term in industry_specific_terms)


def test_dataset_risk_shape_matches_design_intent() -> None:
    component_supplier_counts: dict[str, int] = {}
    for row in read_csv("supplier_components.csv"):
        if row["qualification_status"] in {"qualified", "backup"}:
            component_supplier_counts[row["component_id"]] = (
                component_supplier_counts.get(row["component_id"], 0) + 1
            )

    single_source_components = {
        component_id for component_id, count in component_supplier_counts.items() if count == 1
    }
    dual_source_components = {
        component_id for component_id, count in component_supplier_counts.items() if count == 2
    }

    assert len(single_source_components) >= 3
    assert len(dual_source_components) >= 3
    assert {"CMP-007", "CMP-008"} <= single_source_components

    supplier_component_counts: dict[str, int] = {}
    for row in read_csv("supplier_components.csv"):
        supplier_component_counts[row["supplier_id"]] = (
            supplier_component_counts.get(row["supplier_id"], 0) + 1
        )
    assert any(count > 1 for count in supplier_component_counts.values())


def test_generated_dataset_is_reproducible(tmp_path: Path) -> None:
    first_output = tmp_path / "first"
    second_output = tmp_path / "second"

    generate_raw_data(first_output)
    generate_raw_data(second_output)

    for filename in REQUIRED_FILES:
        assert filecmp.cmp(first_output / filename, second_output / filename, shallow=False)
        assert filecmp.cmp(RAW_DATA_DIR / filename, first_output / filename, shallow=False)
