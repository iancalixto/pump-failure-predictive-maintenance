"""Cost-sensitive and budget-constrained evaluation metrics."""

import numpy as np
import pandas as pd

INSPECTION_COST_EUR: float = 1_200.0
FAILURE_COST_EUR: float = 18_000.0
ECONOMIC_THRESHOLD: float = INSPECTION_COST_EUR / FAILURE_COST_EUR


def operational_cost(
    y_true,
    flag,
    inspection_cost: float = INSPECTION_COST_EUR,
    failure_cost: float = FAILURE_COST_EUR,
) -> float:
    """Compute total EUR cost: 1,200 * (TP + FP) + 18,000 * FN."""
    y_arr = np.asarray(y_true, dtype=int)
    flag_arr = np.asarray(flag, dtype=bool)
    n_inspections = int(flag_arr.sum())
    n_missed = int(((y_arr == 1) & (~flag_arr)).sum())
    return float(inspection_cost * n_inspections + failure_cost * n_missed)


def annualize_cost(
    total_cost: float,
    n_weeks: int,
    weeks_per_year: int = 52,
) -> float:
    """Project an n_weeks operational cost onto a standard 52-week year."""
    if n_weeks <= 0:
        raise ValueError("n_weeks must be strictly positive.")
    return float(total_cost * (weeks_per_year / n_weeks))


def best_threshold(
    y_true,
    proba,
    thresholds=None,
    inspection_cost: float = INSPECTION_COST_EUR,
    failure_cost: float = FAILURE_COST_EUR,
) -> tuple[float, float]:
    """Select probability threshold minimizing operational cost (fit on train OOF only)."""
    y_arr = np.asarray(y_true, dtype=int)
    p_arr = np.asarray(proba, dtype=float)
    grid = (
        np.linspace(0.01, 0.99, 99)
        if thresholds is None
        else np.asarray(thresholds, dtype=float)
    )
    costs = np.array(
        [
            operational_cost(
                y_arr,
                p_arr >= t,
                inspection_cost=inspection_cost,
                failure_cost=failure_cost,
            )
            for t in grid
        ]
    )
    best_idx = int(np.argmin(costs))
    return float(grid[best_idx]), float(costs[best_idx])


def recall_at_share_budget(y_true, proba, share: float = 0.05) -> float:
    """Recall when flagging the top `share` fraction of all pump-weeks globally."""
    y_arr = np.asarray(y_true, dtype=int)
    p_arr = np.asarray(proba, dtype=float)
    total_pos = int((y_arr == 1).sum())
    if total_pos == 0:
        return 0.0
    n_flag = max(1, int(round(len(p_arr) * share)))
    top_idx = np.argsort(-p_arr, kind="mergesort")[:n_flag]
    return float(y_arr[top_idx].sum() / total_pos)


def weekly_top_k_flags(week_start, proba, k: int = 12) -> np.ndarray:
    """Boolean mask flagging up to the top-k highest-risk pumps inside each week."""
    p_arr = np.asarray(proba, dtype=float)
    w_ser = pd.Series(week_start).reset_index(drop=True)
    flags = np.zeros(len(p_arr), dtype=bool)
    for _, idx in w_ser.groupby(w_ser, sort=False).groups.items():
        pos = np.asarray(list(idx), dtype=int)
        order = np.argsort(-p_arr[pos], kind="mergesort")[: min(k, len(pos))]
        flags[pos[order]] = True
    return flags


def recall_at_weekly_budget(y_true, proba, week_start, k: int = 12) -> float:
    """Recall achieved when inspecting at most `k` highest-risk pumps every week."""
    y_arr = np.asarray(y_true, dtype=int)
    total_pos = int((y_arr == 1).sum())
    if total_pos == 0:
        return 0.0
    flags = weekly_top_k_flags(week_start, proba, k=k)
    return float(y_arr[flags].sum() / total_pos)