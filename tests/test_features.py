"""Unit tests for Sunday 23:59 feature governance and leakage guards."""

import pandas as pd
import pytest

from pumpfail.clean import clean
from pumpfail.features import (
    CATEGORICAL_FEATURES,
    EXCLUDED_COLUMNS,
    FEATURES,
     NUMERIC_FEATURES,
    PRIMARY_TARGET,
    LeakageError,
    split_features_target,
    validate_no_leakage,
)
from pumpfail.io import load_raw


def test_feature_lists_partition_all_32_columns():
    """FEATURES (26) and EXCLUDED_COLUMNS (6) must partition all 32 clean columns."""
    df_clean = clean(load_raw())
    assert len(CATEGORICAL_FEATURES) == 4
    assert len(NUMERIC_FEATURES) == 22
    assert len(FEATURES) == 26
    assert set(FEATURES) == set(CATEGORICAL_FEATURES) | set(NUMERIC_FEATURES)
    assert set(FEATURES).isdisjoint(EXCLUDED_COLUMNS.keys())
    assert set(FEATURES) | set(EXCLUDED_COLUMNS.keys()) == set(df_clean.columns)


@pytest.mark.parametrize(
    "bad_col",
    [
        "repair_cost_eur",
        "failure_mode",
        "failure_next_week",
        "pump_id",
        "record_id",
        "week_start",
    ],
)
def test_validate_no_leakage_raises_on_forbidden_columns(bad_col: str):
    """Any post-event, target, or identifier column in X must raise LeakageError."""
    X_leaky = pd.DataFrame({bad_col: [1], "vibration_rms_mm_s": [2.5]})
    with pytest.raises(LeakageError):
        validate_no_leakage(X_leaky)


def test_split_features_target_returns_safe_matrix():
    """split_features_target must return safe X (10209, 26) and binary target y."""
    df_clean = clean(load_raw())
    X, y = split_features_target(df_clean)
    assert X.shape == (10209, 26)
    assert list(X.columns) == FEATURES
    assert y.name == PRIMARY_TARGET
    assert int(y.sum()) == 402