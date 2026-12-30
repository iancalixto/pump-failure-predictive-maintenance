"""Unit tests for canonical raw data loading."""

from pathlib import Path
import pandas as pd
import pytest

from pumpfail.io import load_raw


def test_load_raw_shape():
    """Raw historian export must have 10,249 rows and 30 columns."""
    df = load_raw()
    assert isinstance(df, pd.DataFrame)
    assert df.shape == (10249, 30)


def test_week_start_is_datetime():
    """week_start column must be parsed as a datetime64 dtype."""
    df = load_raw()
    assert pd.api.types.is_datetime64_any_dtype(df["week_start"])


def test_primary_keys_and_targets_exist():
    """Primary identifiers, targets, and audit columns must be present."""
    df = load_raw()
    expected = {
        "record_id",
        "pump_id",
        "week_start",
        "failure_next_week",
        "failure_mode",
        "repair_cost_eur",
    }
    assert expected.issubset(df.columns)


def test_load_raw_missing_file_raises(tmp_path: Path):
    """Passing a non-existent CSV path must raise a clear FileNotFoundError."""
    missing_csv = tmp_path / "does_not_exist.csv"
    with pytest.raises(FileNotFoundError):
        load_raw(missing_csv)
