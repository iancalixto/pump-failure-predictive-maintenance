"""Canonical I/O utilities for the pump failure predictive maintenance project."""

from pathlib import Path
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[2]
RAW_DATA_PATH = REPO_ROOT / "data" / "raw" / "pump_weekly_condition.csv"
INTERIM_DATA_PATH = REPO_ROOT / "data" / "interim" / "pump_clean.csv"


def load_raw(path: Path | str = RAW_DATA_PATH) -> pd.DataFrame:
    """Load the raw pump weekly condition dataset with canonical date parsing."""
    csv_path = Path(path)
    if not csv_path.is_file():
        raise FileNotFoundError(
            f"Raw data file not found at '{csv_path}'. Run `make data` first."
        )

    return pd.read_csv(csv_path, parse_dates=["week_start"])
