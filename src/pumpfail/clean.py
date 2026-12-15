"""Deterministic Tier-1 data cleaning rules."""

import numpy as np
import pandas as pd


def drop_duplicate_pump_weeks(df: pd.DataFrame) -> pd.DataFrame:
    """Sort chronologically and drop duplicate (pump_id, week_start) rows."""
    return (
        df.sort_values(["pump_id", "week_start", "record_id"])
        .drop_duplicates(subset=["pump_id", "week_start"], keep="first")
        .reset_index(drop=True)
    )


def recode_sensor_dropouts(df: pd.DataFrame) -> pd.DataFrame:
    """Recode impossible zero vibration on running pumps to NaN."""
    out = df.copy()
    dropout_mask = (out["running_hours"] > 0) & (out["vibration_rms_mm_s"] == 0.0)
    out.loc[dropout_mask, "vibration_rms_mm_s"] = np.nan
    return out


def add_sensor_flags(df: pd.DataFrame) -> pd.DataFrame:
    """Add static binary hardware flags (0/1) for vibration and RTD sensors per pump."""
    out = df.copy()
    out["has_vib_sensor"] = (
        out.groupby("pump_id")["vibration_rms_mm_s"]
        .transform(lambda s: int(s.notna().any()))
    )
    out["has_rtd_sensor"] = (
        out.groupby("pump_id")["motor_winding_temp_c"]
        .transform(lambda s: int(s.notna().any()))
    )
    return out


def clean(df: pd.DataFrame) -> pd.DataFrame:
    """Run the full deterministic Tier-1 cleaning pipeline (zero statistical leakage)."""
    return (
        df.pipe(drop_duplicate_pump_weeks)
        .pipe(recode_sensor_dropouts)
        .pipe(add_sensor_flags)
    )