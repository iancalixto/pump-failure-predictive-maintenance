"""Unit tests for grouped and chronological validation schemes."""

from pumpfail.clean import clean
from pumpfail.io import load_raw
from pumpfail.validation import group_cv, temporal_split


def test_group_cv_has_zero_pump_overlap():
    """No pump_id may appear in both train and validation of the same GroupKFold split."""
    df = clean(load_raw())
    cv = group_cv(n_splits=5)
    for train_idx, val_idx in cv.split(df, df["failure_next_week"], groups=df["pump_id"]):
        train_pumps = set(df.iloc[train_idx]["pump_id"])
        val_pumps = set(df.iloc[val_idx]["pump_id"])
        assert train_pumps.isdisjoint(val_pumps)


def test_temporal_split_strictly_orders_time():
    """First 39 weeks train and last 13 weeks test must partition rows strictly in time."""
    df = clean(load_raw())
    train_mask, test_mask = temporal_split(df, n_train_weeks=39)

    assert not (train_mask & test_mask).any()
    assert (train_mask | test_mask).all()
    assert df.loc[train_mask, "week_start"].nunique() == 39
    assert df.loc[test_mask, "week_start"].nunique() == 13
    assert df.loc[train_mask, "week_start"].max() < df.loc[test_mask, "week_start"].min()
    assert int(train_mask.sum()) == 7609
    assert int(test_mask.sum()) == 2600