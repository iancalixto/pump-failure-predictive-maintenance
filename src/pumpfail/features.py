"""Feature governance lists and automated Sunday 23:59 anti-leakage guards."""

import pandas as pd

PRIMARY_TARGET = "failure_next_week"
SECONDARY_TARGET = "failure_mode"

CATEGORICAL_FEATURES: list[str] = [
    "site",
    "fluid",
    "duty_cycle",
    "last_maintenance_type",
]

NUMERIC_FEATURES: list[str] = [
    "rated_power_kw",
    "rated_speed_rpm",
    "install_year",
    "running_hours",
    "starts_count",
    "flow_ratio_bep",
    "suction_pressure_bar",
    "discharge_pressure_bar",
    "fluid_temp_c",
    "ambient_temp_c",
    "ambient_humidity_pct",
    "control_valve_pos_pct",
    "vibration_rms_mm_s",
    "bearing_temp_c",
    "motor_winding_temp_c",
    "motor_current_pct",
    "seal_leak_rate_ml_h",
    "days_since_lubrication",
    "weeks_since_pm",
    "hours_since_overhaul",
    "has_vib_sensor",
    "has_rtd_sensor",
]

FEATURES: list[str] = CATEGORICAL_FEATURES + NUMERIC_FEATURES

EXCLUDED_COLUMNS: dict[str, str] = {
    "record_id": "Arbitrary database export row identifier.",
    "pump_id": "Group key only (causes pump memorization if used as feature).",
    "week_start": "Temporal key only (absolute 2025 dates do not generalize).",
    "failure_next_week": "Primary future target variable.",
    "failure_mode": "Post-failure teardown root cause (secondary target / leakage).",
    "repair_cost_eur": "Post-failure repair invoice (100% target leakage).",
}


class LeakageError(ValueError):
    """Raised when forbidden post-event, target, or ID columns enter feature matrix X."""


def validate_no_leakage(X: pd.DataFrame) -> None:
    """Raise LeakageError if any forbidden or non-generalizable column is in X."""
    forbidden_found = sorted(set(X.columns) & set(EXCLUDED_COLUMNS.keys()))
    if forbidden_found:
        details = "; ".join(f"{c} ({EXCLUDED_COLUMNS[c]})" for c in forbidden_found)
        raise LeakageError(f"Governance violation — forbidden columns in X: {details}")


def split_features_target(
    df: pd.DataFrame,
    target: str = PRIMARY_TARGET,
) -> tuple[pd.DataFrame, pd.Series]:
    """Extract governed deployment features X and target y with anti-leakage check."""
    X = df[FEATURES].copy()
    validate_no_leakage(X)
    y = df[target].copy()
    return X, y
