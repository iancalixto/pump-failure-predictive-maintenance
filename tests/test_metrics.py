"""Hand-calculated unit tests for cost-sensitive and budget-constrained metrics."""

import numpy as np
import pandas as pd

from pumpfail.metrics import (
    annualize_cost,
    best_threshold,
    operational_cost,
    recall_at_share_budget,
    recall_at_weekly_budget,
    weekly_top_k_flags,
)


def test_operational_cost_hand_calculated():
    """1 TP + 1 FP + 1 FN + 1 TN must cost 2 * 1,200 + 1 * 18,000 = EUR 20,400."""
    y_true = np.array([1, 0, 1, 0])
    flags = np.array([1, 1, 0, 0])
    assert operational_cost(y_true, flags) == 20_400.0


def test_annualize_cost_scales_13_weeks_to_52():
    """13 weeks of EUR 100,000 must project to EUR 400,000 over a 52-week year."""
    assert annualize_cost(100_000.0, n_weeks=13) == 400_000.0


def test_best_threshold_minimizes_euro_cost():
    """Threshold search must pick a cutoff below 0.30 to catch EUR 18,000 failures."""
    y_true = np.array([1, 1, 0, 0, 0])
    proba = np.array([0.35, 0.25, 0.03, 0.02, 0.01])
    t_opt, min_c = best_threshold(y_true, proba)
    assert 0.04 <= t_opt <= 0.25
    assert min_c == 2_400.0  # 2 inspections caught both failures, 0 FN


def test_weekly_budget_enforces_exact_k_per_week():
    """Weekly top-k must select exactly k pumps in each calendar week independently."""
    weeks = pd.to_datetime(["2025-10-06"] * 3 + ["2025-10-13"] * 3)
    proba = np.array([0.90, 0.80, 0.70, 0.15, 0.05, 0.01])
    y_true = np.array([1, 0, 1, 1, 0, 0])

    flags = weekly_top_k_flags(weeks, proba, k=1)
    assert list(flags.astype(int)) == [1, 0, 0, 1, 0, 0]
    assert recall_at_weekly_budget(y_true, proba, weeks, k=1) == 2 / 3
    assert recall_at_share_budget(y_true, proba, share=2 / 6) == 1 / 3