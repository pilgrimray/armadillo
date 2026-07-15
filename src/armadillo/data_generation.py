"""Generate the Phase 1 synthetic supply-chain dataset for Armadillo."""

from __future__ import annotations

import argparse
import csv
from collections.abc import Iterable
from pathlib import Path
from random import Random

from armadillo.config import DEFAULT_RANDOM_SEED

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_OUTPUT_DIR = PROJECT_ROOT / "data" / "raw"

FIELDNAMES: dict[str, list[str]] = {
    "products.csv": [
        "product_id",
        "product_name",
        "product_family",
        "description",
        "is_active",
        "notes",
    ],
    "components.csv": [
        "component_id",
        "component_name",
        "component_category",
        "unit_of_measure",
        "criticality",
        "is_substitutable",
        "shelf_life_days",
        "notes",
    ],
    "bill_of_materials.csv": [
        "bom_id",
        "product_id",
        "component_id",
        "quantity_per_unit",
        "scrap_allowance_rate",
        "effective_start_date",
        "effective_end_date",
        "is_required",
        "notes",
    ],
    "suppliers.csv": [
        "supplier_id",
        "supplier_name",
        "supplier_tier",
        "region",
        "reliability_tier",
        "base_delivery_failure_rate",
        "default_payment_terms",
        "is_active",
        "notes",
    ],
    "supplier_components.csv": [
        "supplier_component_id",
        "supplier_id",
        "component_id",
        "qualification_status",
        "allocation_share",
        "min_order_quantity",
        "unit_cost",
        "currency",
        "lead_time_days_mean",
        "lead_time_days_std",
        "lead_time_days_min",
        "lead_time_days_max",
        "delivery_failure_rate",
        "defect_rate",
        "capacity_per_90_days",
        "notes",
    ],
    "inventory.csv": [
        "inventory_id",
        "component_id",
        "as_of_date",
        "on_hand_quantity",
        "reserved_quantity",
        "quarantine_quantity",
        "available_quantity",
        "location_id",
        "notes",
    ],
    "purchase_orders.csv": [
        "purchase_order_id",
        "supplier_id",
        "component_id",
        "supplier_component_id",
        "order_date",
        "promised_date",
        "quantity_ordered",
        "quantity_received",
        "status",
        "priority",
        "notes",
    ],
    "delivery_records.csv": [
        "delivery_record_id",
        "purchase_order_id",
        "supplier_id",
        "component_id",
        "promised_date",
        "actual_date",
        "ordered_quantity",
        "received_quantity",
        "accepted_quantity",
        "rejected_quantity",
        "delivery_status",
        "issue_responsibility",
        "notes",
    ],
    "custom_field_definitions.csv": [
        "custom_field_id",
        "field_name",
        "description",
        "field_type",
        "is_required",
        "is_active",
        "scope",
        "scope_supplier_id",
        "scope_component_id",
        "scope_item_category",
        "allowed_values",
        "synthetic_demo_probability",
        "notes",
    ],
    "custom_field_responses.csv": [
        "custom_field_response_id",
        "delivery_record_id",
        "custom_field_id",
        "value_boolean",
        "value_integer",
        "value_decimal",
        "value_text",
        "value_single_select",
        "value_date",
        "recorded_at",
        "notes",
    ],
    "custom_field_impact_rules.csv": [
        "impact_rule_id",
        "custom_field_id",
        "trigger_value",
        "affects_supplier_quality_score",
        "usable_quantity_multiplier",
        "additional_delay_days",
        "additional_rework_cost_usd",
        "available_for_simulation_input",
        "is_informational_only",
        "notes",
    ],
    "demand_forecast.csv": [
        "forecast_id",
        "product_id",
        "forecast_date",
        "period_start_date",
        "period_end_date",
        "target_quantity",
        "demand_mean",
        "demand_std",
        "demand_distribution",
        "service_target",
        "notes",
    ],
    "disruption_scenarios.csv": [
        "scenario_id",
        "scenario_name",
        "scenario_type",
        "description",
        "is_baseline",
        "random_seed",
        "event_id",
        "affected_supplier_id",
        "affected_component_id",
        "affected_region",
        "start_day",
        "duration_days",
        "severity",
        "lead_time_multiplier",
        "delivery_failure_rate_delta",
        "capacity_multiplier",
        "defect_rate_delta",
        "notes",
    ],
}


def _bool(value: bool) -> str:
    return "true" if value else "false"


def _jittered(value: float, rng: Random, width: float = 0.015) -> str:
    return f"{max(0.0, min(0.35, value + rng.uniform(-width, width))):.3f}"


def build_dataset(seed: int = DEFAULT_RANDOM_SEED) -> dict[str, list[dict[str, object]]]:
    """Return the deterministic Phase 1 dataset."""

    rng = Random(seed)

    products = [
        {
            "product_id": "W1-K3R",
            "product_name": "W1-K3R Aerial Imaging and Inspection Platform",
            "product_family": "compact_aerial_inspection_platform",
            "description": (
                "Unarmed fictional industrial platform for monitoring, infrastructure "
                "inspection, and emergency response imaging."
            ),
            "is_active": _bool(True),
            "notes": "Synthetic product used only for supply-chain analytics.",
        }
    ]

    component_specs = [
        ("CMP-001", "Airframe kit", "mechanical", "kit", "high", False, ""),
        ("CMP-002", "Electric motor", "propulsion", "each", "high", False, ""),
        ("CMP-003", "Propeller set", "propulsion", "set", "medium", True, ""),
        ("CMP-004", "Flight controller", "control_electronics", "each", "high", False, ""),
        ("CMP-005", "Navigation module", "navigation", "each", "high", False, ""),
        ("CMP-006", "Radio module", "communications", "each", "medium", True, ""),
        ("CMP-007", "Optical sensor", "sensor", "each", "mission_critical", False, ""),
        ("CMP-008", "Compute module", "compute", "each", "mission_critical", False, ""),
        ("CMP-009", "Battery pack", "power", "each", "high", True, "730"),
        ("CMP-010", "Power distribution board", "power_electronics", "each", "high", False, ""),
        ("CMP-011", "Wiring harness", "cable", "each", "medium", True, ""),
        ("CMP-012", "Fastener set", "hardware", "set", "low", True, ""),
    ]
    components = [
        {
            "component_id": component_id,
            "component_name": name,
            "component_category": category,
            "unit_of_measure": unit,
            "criticality": criticality,
            "is_substitutable": _bool(is_substitutable),
            "shelf_life_days": shelf_life,
            "notes": "Synthetic component for W1-K3R bill of materials.",
        }
        for (
            component_id,
            name,
            category,
            unit,
            criticality,
            is_substitutable,
            shelf_life,
        ) in component_specs
    ]

    quantities = {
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
    bill_of_materials = [
        {
            "bom_id": f"BOM-{index:03d}",
            "product_id": "W1-K3R",
            "component_id": component_id,
            "quantity_per_unit": quantity,
            "scrap_allowance_rate": "0.010" if component_id in {"CMP-011", "CMP-012"} else "0.020",
            "effective_start_date": "2026-07-01",
            "effective_end_date": "",
            "is_required": _bool(True),
            "notes": "Required for one finished W1-K3R unit.",
        }
        for index, (component_id, quantity) in enumerate(quantities.items(), start=1)
    ]

    suppliers = [
        ("SUP-001", "Aster Frameworks", "manufacturer", "North America", "medium", 0.050),
        ("SUP-002", "Northstar Motion Systems", "manufacturer", "North America", "high", 0.030),
        ("SUP-003", "HelioProp Components", "manufacturer", "Eastern Europe", "medium", 0.055),
        ("SUP-004", "Vector Avionics Lab", "manufacturer", "Western Europe", "medium", 0.060),
        ("SUP-005", "Cedar Navigation Works", "manufacturer", "North America", "high", 0.035),
        ("SUP-006", "LumaSense Optics", "manufacturer", "East Asia", "medium", 0.070),
        ("SUP-007", "Quartz Compute Systems", "manufacturer", "East Asia", "medium", 0.080),
        ("SUP-008", "VoltEdge Energy", "manufacturer", "Southeast Asia", "medium", 0.055),
        ("SUP-009", "Harbor Industrial Supply", "distributor", "North America", "high", 0.025),
    ]
    suppliers_rows = [
        {
            "supplier_id": supplier_id,
            "supplier_name": name,
            "supplier_tier": tier,
            "region": region,
            "reliability_tier": reliability,
            "base_delivery_failure_rate": f"{failure_rate:.3f}",
            "default_payment_terms": "net_30",
            "is_active": _bool(True),
            "notes": "Fictional supplier; no real company represented.",
        }
        for supplier_id, name, tier, region, reliability, failure_rate in suppliers
    ]

    supplier_component_specs = [
        ("SUP-001", "CMP-001", "qualified", 1.00, 20, 310.00, 24, 5, 16, 38, 0.070, 0.025, 420),
        ("SUP-002", "CMP-002", "qualified", 0.65, 100, 48.00, 18, 4, 10, 30, 0.040, 0.018, 1600),
        ("SUP-003", "CMP-002", "qualified", 0.35, 80, 44.50, 26, 7, 14, 45, 0.070, 0.025, 850),
        ("SUP-003", "CMP-003", "qualified", 0.70, 100, 22.00, 14, 3, 7, 24, 0.050, 0.015, 650),
        ("SUP-009", "CMP-003", "qualified", 0.30, 50, 25.50, 9, 2, 4, 18, 0.030, 0.012, 350),
        ("SUP-004", "CMP-004", "qualified", 0.60, 25, 185.00, 32, 8, 18, 52, 0.065, 0.030, 360),
        ("SUP-005", "CMP-004", "backup", 0.40, 25, 198.00, 24, 6, 14, 42, 0.045, 0.022, 280),
        ("SUP-005", "CMP-005", "qualified", 0.70, 25, 132.00, 20, 5, 12, 34, 0.040, 0.018, 420),
        ("SUP-004", "CMP-005", "backup", 0.30, 25, 138.00, 28, 7, 16, 46, 0.060, 0.024, 240),
        ("SUP-004", "CMP-006", "qualified", 0.55, 30, 74.00, 21, 5, 12, 35, 0.055, 0.020, 520),
        ("SUP-009", "CMP-006", "qualified", 0.45, 30, 79.00, 12, 3, 6, 22, 0.030, 0.015, 480),
        ("SUP-006", "CMP-007", "qualified", 1.00, 20, 420.00, 41, 10, 24, 68, 0.090, 0.045, 520),
        ("SUP-007", "CMP-008", "qualified", 1.00, 20, 365.00, 38, 9, 22, 64, 0.085, 0.040, 540),
        ("SUP-008", "CMP-009", "qualified", 0.55, 100, 96.00, 19, 5, 10, 34, 0.055, 0.020, 1200),
        ("SUP-009", "CMP-009", "qualified", 0.45, 75, 103.00, 13, 3, 7, 24, 0.030, 0.018, 950),
        ("SUP-005", "CMP-010", "qualified", 0.50, 25, 58.00, 18, 4, 10, 30, 0.040, 0.020, 520),
        ("SUP-009", "CMP-010", "qualified", 0.50, 25, 61.00, 11, 3, 6, 20, 0.030, 0.016, 430),
        ("SUP-009", "CMP-011", "qualified", 1.00, 50, 19.00, 10, 2, 5, 18, 0.025, 0.012, 900),
        ("SUP-009", "CMP-012", "qualified", 1.00, 100, 7.50, 7, 2, 3, 14, 0.020, 0.008, 1200),
    ]
    supplier_components = [
        {
            "supplier_component_id": f"SC-{index:03d}",
            "supplier_id": supplier_id,
            "component_id": component_id,
            "qualification_status": status,
            "allocation_share": f"{share:.2f}",
            "min_order_quantity": moq,
            "unit_cost": f"{unit_cost:.2f}",
            "currency": "USD",
            "lead_time_days_mean": mean,
            "lead_time_days_std": std,
            "lead_time_days_min": min_days,
            "lead_time_days_max": max_days,
            "delivery_failure_rate": _jittered(failure_rate, rng, 0.004),
            "defect_rate": _jittered(defect_rate, rng, 0.003),
            "capacity_per_90_days": capacity,
            "notes": "Synthetic qualification and risk profile.",
        }
        for index, (
            supplier_id,
            component_id,
            status,
            share,
            moq,
            unit_cost,
            mean,
            std,
            min_days,
            max_days,
            failure_rate,
            defect_rate,
            capacity,
        ) in enumerate(supplier_component_specs, start=1)
    ]

    available_quantities = {
        "CMP-001": (180, 18, 2),
        "CMP-002": (920, 80, 20),
        "CMP-003": (260, 25, 5),
        "CMP-004": (210, 20, 0),
        "CMP-005": (225, 18, 4),
        "CMP-006": (260, 20, 0),
        "CMP-007": (145, 8, 7),
        "CMP-008": (155, 10, 5),
        "CMP-009": (760, 60, 20),
        "CMP-010": (240, 20, 0),
        "CMP-011": (300, 20, 0),
        "CMP-012": (380, 30, 0),
    }
    inventory = [
        {
            "inventory_id": f"INV-{index:03d}",
            "component_id": component_id,
            "as_of_date": "2026-07-01",
            "on_hand_quantity": on_hand,
            "reserved_quantity": reserved,
            "quarantine_quantity": quarantine,
            "available_quantity": on_hand - reserved - quarantine,
            "location_id": "WH-A",
            "notes": "Opening synthetic inventory; insufficient alone for 500 units.",
        }
        for index, (component_id, (on_hand, reserved, quarantine)) in enumerate(
            available_quantities.items(), start=1
        )
    ]

    sc_by_pair = {
        (row["supplier_id"], row["component_id"]): row["supplier_component_id"]
        for row in supplier_components
    }
    purchase_order_specs = [
        ("SUP-001", "CMP-001", "2026-06-12", "2026-07-29", 220, 0, "open", "normal"),
        ("SUP-002", "CMP-002", "2026-06-18", "2026-07-17", 650, 0, "open", "normal"),
        ("SUP-003", "CMP-002", "2026-06-20", "2026-08-09", 420, 0, "open", "normal"),
        ("SUP-003", "CMP-003", "2026-06-22", "2026-07-21", 230, 0, "open", "normal"),
        ("SUP-004", "CMP-004", "2026-06-10", "2026-08-18", 190, 0, "open", "normal"),
        ("SUP-005", "CMP-004", "2026-06-25", "2026-08-03", 130, 0, "open", "expedited"),
        ("SUP-005", "CMP-005", "2026-06-16", "2026-07-26", 240, 0, "open", "normal"),
        ("SUP-004", "CMP-006", "2026-06-28", "2026-08-12", 220, 0, "open", "normal"),
        ("SUP-009", "CMP-006", "2026-06-30", "2026-07-19", 160, 0, "open", "expedited"),
        ("SUP-006", "CMP-007", "2026-06-08", "2026-08-24", 330, 0, "open", "normal"),
        ("SUP-007", "CMP-008", "2026-06-09", "2026-08-21", 320, 0, "open", "normal"),
        ("SUP-008", "CMP-009", "2026-06-14", "2026-07-30", 520, 0, "open", "normal"),
        ("SUP-009", "CMP-009", "2026-06-27", "2026-07-20", 360, 0, "open", "expedited"),
        ("SUP-005", "CMP-010", "2026-06-21", "2026-07-27", 210, 0, "open", "normal"),
        ("SUP-009", "CMP-010", "2026-06-29", "2026-07-18", 150, 0, "open", "expedited"),
        ("SUP-009", "CMP-011", "2026-06-24", "2026-07-15", 260, 0, "open", "normal"),
        ("SUP-009", "CMP-012", "2026-06-24", "2026-07-12", 210, 0, "open", "normal"),
    ]
    purchase_orders = [
        {
            "purchase_order_id": f"PO-{index:03d}",
            "supplier_id": supplier_id,
            "component_id": component_id,
            "supplier_component_id": sc_by_pair[(supplier_id, component_id)],
            "order_date": order_date,
            "promised_date": promised_date,
            "quantity_ordered": quantity,
            "quantity_received": received,
            "status": status,
            "priority": priority,
            "notes": "Synthetic open order for the 90-day planning horizon.",
        }
        for index, (
            supplier_id,
            component_id,
            order_date,
            promised_date,
            quantity,
            received,
            status,
            priority,
        ) in enumerate(purchase_order_specs, start=1)
    ]

    delivery_records = [
        {
            "delivery_record_id": "DLV-001",
            "purchase_order_id": "PO-002",
            "supplier_id": "SUP-002",
            "component_id": "CMP-002",
            "promised_date": "2026-07-17",
            "actual_date": "2026-07-17",
            "ordered_quantity": 650,
            "received_quantity": 650,
            "accepted_quantity": 642,
            "rejected_quantity": 8,
            "delivery_status": "complete",
            "issue_responsibility": "supplier",
            "notes": "Demo receipt for motor order; small quality rejection.",
        },
        {
            "delivery_record_id": "DLV-002",
            "purchase_order_id": "PO-004",
            "supplier_id": "SUP-003",
            "component_id": "CMP-003",
            "promised_date": "2026-07-21",
            "actual_date": "2026-07-24",
            "ordered_quantity": 230,
            "received_quantity": 230,
            "accepted_quantity": 216,
            "rejected_quantity": 14,
            "delivery_status": "late_with_rejection",
            "issue_responsibility": "supplier",
            "notes": "Demo occurrence of wrong color on propeller sets.",
        },
        {
            "delivery_record_id": "DLV-003",
            "purchase_order_id": "PO-009",
            "supplier_id": "SUP-009",
            "component_id": "CMP-006",
            "promised_date": "2026-07-19",
            "actual_date": "2026-07-18",
            "ordered_quantity": 160,
            "received_quantity": 160,
            "accepted_quantity": 160,
            "rejected_quantity": 0,
            "delivery_status": "complete",
            "issue_responsibility": "none",
            "notes": "Demo on-time and in-full delivery.",
        },
        {
            "delivery_record_id": "DLV-004",
            "purchase_order_id": "PO-011",
            "supplier_id": "SUP-007",
            "component_id": "CMP-008",
            "promised_date": "2026-08-21",
            "actual_date": "2026-08-28",
            "ordered_quantity": 320,
            "received_quantity": 300,
            "accepted_quantity": 286,
            "rejected_quantity": 14,
            "delivery_status": "partial_late",
            "issue_responsibility": "shared",
            "notes": "Demo late partial delivery with rework required.",
        },
    ]

    custom_field_definitions = [
        {
            "custom_field_id": "CFD-001",
            "field_name": "Wrong color",
            "description": "Tracks whether received items do not match the specified color.",
            "field_type": "boolean",
            "is_required": _bool(False),
            "is_active": _bool(True),
            "scope": "component",
            "scope_supplier_id": "",
            "scope_component_id": "CMP-003",
            "scope_item_category": "",
            "allowed_values": "",
            "synthetic_demo_probability": "0.080",
            "notes": (
                "Synthetic demonstration field for W1-K3R propeller sets; not a "
                "real-world estimate."
            ),
        },
        {
            "custom_field_id": "CFD-002",
            "field_name": "Packaging damaged",
            "description": "Tracks visible damage to inbound packaging at receipt.",
            "field_type": "boolean",
            "is_required": _bool(False),
            "is_active": _bool(True),
            "scope": "all_deliveries",
            "scope_supplier_id": "",
            "scope_component_id": "",
            "scope_item_category": "",
            "allowed_values": "",
            "synthetic_demo_probability": "0.050",
            "notes": "General logistics quality field for any delivery.",
        },
        {
            "custom_field_id": "CFD-003",
            "field_name": "Certification documents missing",
            "description": "Tracks whether required certificates or paperwork are missing.",
            "field_type": "boolean",
            "is_required": _bool(False),
            "is_active": _bool(True),
            "scope": "item_category",
            "scope_supplier_id": "",
            "scope_component_id": "",
            "scope_item_category": "power",
            "allowed_values": "",
            "synthetic_demo_probability": "0.030",
            "notes": "Applicable to categories where documentation controls may matter.",
        },
        {
            "custom_field_id": "CFD-004",
            "field_name": "Rework required",
            "description": "Indicates whether received items require rework before use.",
            "field_type": "single-select",
            "is_required": _bool(False),
            "is_active": _bool(True),
            "scope": "all_deliveries",
            "scope_supplier_id": "",
            "scope_component_id": "",
            "scope_item_category": "",
            "allowed_values": "none|minor|major",
            "synthetic_demo_probability": "0.060",
            "notes": "Example field that may affect cost or usable quantity.",
        },
        {
            "custom_field_id": "CFD-005",
            "field_name": "Temperature at receipt",
            "description": "Records measured temperature at receipt when relevant.",
            "field_type": "decimal",
            "is_required": _bool(False),
            "is_active": _bool(True),
            "scope": "item_category",
            "scope_supplier_id": "",
            "scope_component_id": "",
            "scope_item_category": "power",
            "allowed_values": "",
            "synthetic_demo_probability": "",
            "notes": "Cross-industry example for cold-chain or sensitive materials.",
        },
        {
            "custom_field_id": "CFD-006",
            "field_name": "Remaining shelf life days",
            "description": "Records remaining shelf life at receipt.",
            "field_type": "integer",
            "is_required": _bool(False),
            "is_active": _bool(True),
            "scope": "all_deliveries",
            "scope_supplier_id": "",
            "scope_component_id": "",
            "scope_item_category": "",
            "allowed_values": "",
            "synthetic_demo_probability": "",
            "notes": "Industry-agnostic shelf-life tracking example.",
        },
    ]

    custom_field_responses = [
        {
            "custom_field_response_id": "CFR-001",
            "delivery_record_id": "DLV-002",
            "custom_field_id": "CFD-001",
            "value_boolean": _bool(True),
            "value_integer": "",
            "value_decimal": "",
            "value_text": "",
            "value_single_select": "",
            "value_date": "",
            "recorded_at": "2026-07-24",
            "notes": "Wrong color observed on demo propeller delivery.",
        },
        {
            "custom_field_response_id": "CFR-002",
            "delivery_record_id": "DLV-002",
            "custom_field_id": "CFD-002",
            "value_boolean": _bool(False),
            "value_integer": "",
            "value_decimal": "",
            "value_text": "",
            "value_single_select": "",
            "value_date": "",
            "recorded_at": "2026-07-24",
            "notes": "Packaging intact.",
        },
        {
            "custom_field_response_id": "CFR-003",
            "delivery_record_id": "DLV-004",
            "custom_field_id": "CFD-004",
            "value_boolean": "",
            "value_integer": "",
            "value_decimal": "",
            "value_text": "",
            "value_single_select": "minor",
            "value_date": "",
            "recorded_at": "2026-08-28",
            "notes": "Minor rework needed before use.",
        },
        {
            "custom_field_response_id": "CFR-004",
            "delivery_record_id": "DLV-001",
            "custom_field_id": "CFD-006",
            "value_boolean": "",
            "value_integer": 540,
            "value_decimal": "",
            "value_text": "",
            "value_single_select": "",
            "value_date": "",
            "recorded_at": "2026-07-17",
            "notes": "Example integer custom value.",
        },
        {
            "custom_field_response_id": "CFR-005",
            "delivery_record_id": "DLV-004",
            "custom_field_id": "CFD-002",
            "value_boolean": _bool(True),
            "value_integer": "",
            "value_decimal": "",
            "value_text": "",
            "value_single_select": "",
            "value_date": "",
            "recorded_at": "2026-08-28",
            "notes": "Packaging damage noted on partial delivery.",
        },
    ]

    custom_field_impact_rules = [
        {
            "impact_rule_id": "CIR-001",
            "custom_field_id": "CFD-001",
            "trigger_value": "true",
            "affects_supplier_quality_score": _bool(True),
            "usable_quantity_multiplier": "0.94",
            "additional_delay_days": 0,
            "additional_rework_cost_usd": "0.00",
            "available_for_simulation_input": _bool(True),
            "is_informational_only": _bool(False),
            "notes": "Synthetic demo rule; wrong color can reduce usable propeller quantity.",
        },
        {
            "impact_rule_id": "CIR-002",
            "custom_field_id": "CFD-002",
            "trigger_value": "true",
            "affects_supplier_quality_score": _bool(False),
            "usable_quantity_multiplier": "1.00",
            "additional_delay_days": 0,
            "additional_rework_cost_usd": "0.00",
            "available_for_simulation_input": _bool(False),
            "is_informational_only": _bool(True),
            "notes": "Packaging damage is tracked but not always production-impacting.",
        },
        {
            "impact_rule_id": "CIR-003",
            "custom_field_id": "CFD-003",
            "trigger_value": "true",
            "affects_supplier_quality_score": _bool(True),
            "usable_quantity_multiplier": "1.00",
            "additional_delay_days": 3,
            "additional_rework_cost_usd": "0.00",
            "available_for_simulation_input": _bool(True),
            "is_informational_only": _bool(False),
            "notes": "Missing documents may hold material until paperwork is resolved.",
        },
        {
            "impact_rule_id": "CIR-004",
            "custom_field_id": "CFD-004",
            "trigger_value": "minor",
            "affects_supplier_quality_score": _bool(True),
            "usable_quantity_multiplier": "0.98",
            "additional_delay_days": 2,
            "additional_rework_cost_usd": "250.00",
            "available_for_simulation_input": _bool(True),
            "is_informational_only": _bool(False),
            "notes": "Minor rework can affect cost, delay, and usable quantity.",
        },
        {
            "impact_rule_id": "CIR-005",
            "custom_field_id": "CFD-006",
            "trigger_value": "any",
            "affects_supplier_quality_score": _bool(False),
            "usable_quantity_multiplier": "1.00",
            "additional_delay_days": 0,
            "additional_rework_cost_usd": "0.00",
            "available_for_simulation_input": _bool(False),
            "is_informational_only": _bool(True),
            "notes": "Shelf-life tracking can remain informational unless configured otherwise.",
        },
    ]

    demand_forecast = [
        {
            "forecast_id": "FC-001",
            "product_id": "W1-K3R",
            "forecast_date": "2026-07-01",
            "period_start_date": "2026-07-01",
            "period_end_date": "2026-09-28",
            "target_quantity": 500,
            "demand_mean": 500,
            "demand_std": 45,
            "demand_distribution": "truncated_normal",
            "service_target": "0.900",
            "notes": "Synthetic 90-day demand target over daily periods.",
        }
    ]

    disruption_scenarios = [
        {
            "scenario_id": "SCN-001",
            "scenario_name": "Baseline",
            "scenario_type": "baseline",
            "description": "No named disruption; only normal supplier variability applies.",
            "is_baseline": _bool(True),
            "random_seed": seed,
            "event_id": "",
            "affected_supplier_id": "",
            "affected_component_id": "",
            "affected_region": "",
            "start_day": "",
            "duration_days": "",
            "severity": "none",
            "lead_time_multiplier": "1.00",
            "delivery_failure_rate_delta": "0.000",
            "capacity_multiplier": "1.00",
            "defect_rate_delta": "0.000",
            "notes": "Reference case for later scenario comparisons.",
        },
        {
            "scenario_id": "SCN-002",
            "scenario_name": "Optics Delay",
            "scenario_type": "supplier_outage",
            "description": "Temporary capacity and lead-time shock at optical sensor supplier.",
            "is_baseline": _bool(False),
            "random_seed": seed,
            "event_id": "EVT-001",
            "affected_supplier_id": "SUP-006",
            "affected_component_id": "CMP-007",
            "affected_region": "East Asia",
            "start_day": 22,
            "duration_days": 24,
            "severity": "high",
            "lead_time_multiplier": "1.45",
            "delivery_failure_rate_delta": "0.080",
            "capacity_multiplier": "0.70",
            "defect_rate_delta": "0.015",
            "notes": "Designed to stress a single-source bottleneck component.",
        },
        {
            "scenario_id": "SCN-003",
            "scenario_name": "Compute Allocation Tightening",
            "scenario_type": "regional_delay",
            "description": (
                "Compute supplier lead times stretch during regional allocation pressure."
            ),
            "is_baseline": _bool(False),
            "random_seed": seed,
            "event_id": "EVT-002",
            "affected_supplier_id": "SUP-007",
            "affected_component_id": "CMP-008",
            "affected_region": "East Asia",
            "start_day": 30,
            "duration_days": 30,
            "severity": "medium",
            "lead_time_multiplier": "1.30",
            "delivery_failure_rate_delta": "0.050",
            "capacity_multiplier": "0.85",
            "defect_rate_delta": "0.010",
            "notes": "Designed to test sensitivity to compute module dependency.",
        },
        {
            "scenario_id": "SCN-004",
            "scenario_name": "Battery Logistics Delay",
            "scenario_type": "regional_delay",
            "description": "Battery inbound logistics are slower but remain diversified.",
            "is_baseline": _bool(False),
            "random_seed": seed,
            "event_id": "EVT-003",
            "affected_supplier_id": "",
            "affected_component_id": "CMP-009",
            "affected_region": "Southeast Asia",
            "start_day": 15,
            "duration_days": 18,
            "severity": "medium",
            "lead_time_multiplier": "1.20",
            "delivery_failure_rate_delta": "0.030",
            "capacity_multiplier": "0.90",
            "defect_rate_delta": "0.005",
            "notes": "Important because two battery packs are required per unit.",
        },
    ]

    return {
        "products.csv": products,
        "components.csv": components,
        "bill_of_materials.csv": bill_of_materials,
        "suppliers.csv": suppliers_rows,
        "supplier_components.csv": supplier_components,
        "inventory.csv": inventory,
        "purchase_orders.csv": purchase_orders,
        "delivery_records.csv": delivery_records,
        "custom_field_definitions.csv": custom_field_definitions,
        "custom_field_responses.csv": custom_field_responses,
        "custom_field_impact_rules.csv": custom_field_impact_rules,
        "demand_forecast.csv": demand_forecast,
        "disruption_scenarios.csv": disruption_scenarios,
    }


def write_csv(path: Path, fieldnames: list[str], rows: Iterable[dict[str, object]]) -> None:
    """Write rows to a CSV file with stable line endings."""

    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def generate_raw_data(
    output_dir: Path = DEFAULT_OUTPUT_DIR, seed: int = DEFAULT_RANDOM_SEED
) -> None:
    """Generate all raw Phase 1 CSV files."""

    dataset = build_dataset(seed=seed)
    for filename, rows in dataset.items():
        write_csv(output_dir / filename, FIELDNAMES[filename], rows)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DEFAULT_OUTPUT_DIR,
        help="Directory where raw CSV files will be written.",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=DEFAULT_RANDOM_SEED,
        help="Fixed random seed used for deterministic synthetic data.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    generate_raw_data(output_dir=args.output_dir, seed=args.seed)


if __name__ == "__main__":
    main()
