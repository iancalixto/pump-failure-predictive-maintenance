"""Unit and contract tests for deterministic Tier-1 data cleaning."""

import numpy as np
import pandas as pd

from pumpfail.clean import (
    add_sensor_flags,
    clean,
    drop_duplicate_pump_weeks,
    recode_sensor_dropouts,
)
from pumpfail.io import load_raw


def test_drop_duplicate_pump_weeks():
    """Duplicate (pump_id, week_start) rows must be removed."""
    df = pd.DataFrame({
        "record_id": ["R1", "R2", "R3"],
        "pump_id": ["P001", "P001", "P002"],
        "week_start": pd.to_datetime(["2025-01-06", "2025-01-06", "2025-01-06"]),
        "running_hours": [100.0, 100.0, 80.0],
    })
    out = drop_duplicate_pump_weeks(df)
    assert len(out) == 2
    assert not out.duplicated(subset=["pump_id", "week_start"]).any()


def test_recode_sensor_dropouts():
    """Zero vibration on a running pump becomes NaN; zero seal leakage stays 0.0."""
    df = pd.DataFrame({
        "running_hours": [120.0, 100.0],
        "vibration_rms_mm_s": [0.0, 2.4],
        "seal_leak_rate_ml_h": [0.0, 1.5],
    })
    out = recode_sensor_dropouts(df)
    assert np.isnan(out.loc[0, "vibration_rms_mm_s"])
    assert out.loc[1, "vibration_rms_mm_s"] == 2.4
    assert out.loc[0, "seal_leak_rate_ml_h"] == 0.0


def test_add_sensor_flags():
    """Pumps with at least one valid reading get 1; uninstrumented pumps get 0."""
    df = pd.DataFrame({
        "pump_id": ["P001", "P001", "P002"],
        "vibration_rms_mm_s": [2.4, np.nan, np.nan],
        "motor_winding_temp_c": [78.0, 80.0, np.nan],
    })
    out = add_sensor_flags(df)
    assert list(out["has_vib_sensor"]) == [1, 1, 0]
    assert list(out["has_rtd_sensor"]) == [1, 1, 0]


def test_clean_full_dataset_contract():
    """Cleaned real dataset must yield (10209, 32) with exact hardware counts and no imputation."""
    df_clean = clean(load_raw())
    assert df_clean.shape == (10209, 32)
    assert not df_clean.duplicated(subset=["pump_id", "week_start"]).any()
    assert (df_clean["vibration_rms_mm_s"] == 0.0).sum() == 0
    assert df_clean["bearing_temp_c"].isna().sum() == 160

    pumps = df_clean.drop_duplicates("pump_id")
    assert (pumps["has_vib_sensor"] == 0).sum() == 25
    assert (pumps["has_rtd_sensor"] == 0).sum() == 29