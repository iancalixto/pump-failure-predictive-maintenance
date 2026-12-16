"""Honest validation schemes for non-independent pump-week observations."""

import pandas as pd
from sklearn.model_selection import GroupKFold


def group_cv(n_splits: int = 5) -> GroupKFold:
    """Return a GroupKFold splitter keeping all weeks of a pump in the same fold."""
    return GroupKFold(n_splits=n_splits)


def temporal_split(
    df: pd.DataFrame,
    n_train_weeks: int = 39,
) -> tuple[pd.Series, pd.Series]:
    """Return boolean (train_mask, test_mask) for chronological evaluation."""
    weeks = sorted(df["week_start"].unique())
    if not 1 <= n_train_weeks < len(weeks):
        raise ValueError(
            f"n_train_weeks must be between 1 and {len(weeks) - 1}, got {n_train_weeks}."
        )
    cutoff = weeks[n_train_weeks]
    train_mask = df["week_start"] < cutoff
    test_mask = df["week_start"] >= cutoff
    return train_mask, test_mask