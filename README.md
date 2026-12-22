# Which Pump Fails Next Week?
**Early Warning for Rare Failures in an Industrial Pump Fleet**  
Course: Data Science in Natural Sciences and Engineering (DSNSE) — FH Kufstein (WS 2026/27)  
Team: **Ian Calixto · Tamino Schumacher · Leon Wohlers**

---
## What This Branch Adds (`feature/project-setup` — Step 1 of 10)

This first branch sets up a clean, shared foundation for the whole team:
- **Clear folder layout:** `src/pumpfail/` for shared Python code, `tests/` for `pytest` checks, `notebooks/` for step-by-step analysis, `docs/` for documentation, `results/` for summary tables, and `reports/figures/` for charts.
- **Safe data folders:** Raw and cleaned CSV files live in `data/raw/` and `data/interim/` and are ignored by Git so we never push heavy data files.
- **Shared data loader (`src/pumpfail/io.py`):** `load_raw()` loads `pump_weekly_condition.csv` (`10,249 rows x 30 columns`) and parses `week_start` as a real date, verified by **4 automated unit tests** (`tests/test_io.py`).
- **Decision Log (`docs/DECISIONS.md`):** A simple table where we record *what* we decided, *why*, and *what alternative we rejected* so every team member can explain every choice in class.

---

## The Problem in Plain Words

Our company runs **200 centrifugal pumps** across **3 sites** (`S1`, `S2`, `S3`), moving clean water, abrasive slurry, and hot chemicals. We have **52 weeks** of weekly sensor and maintenance data from 2025.

- **Failures are rare:** Only about **4%** of pump-weeks end in a breakdown (`402` failures out of `10,209` clean pump-weeks).
- **Emergency breakdown cost:** **€18,000** on average (night call-out, parts, and stopped production).
- **Planned inspection cost:** **€1,200** (a technician checks the pump in time and prevents the breakdown).
- **Economic break-even point:** Since `1,200 / 18,000 = 6.67%`, an inspection already saves money when failure risk is above **~6.7%** — as long as probabilities are honest.
- **Weekly team limit ("The Sunday List"):** Technicians can inspect **at most 12 pumps per week** (or 24 with a second technician). Every Sunday evening, our system must rank which pumps to check first.

---

## Quick Setup (Run Locally in 4 Commands)

We use **`uv`** so everyone on the team runs the exact same Python 3.11 environment:

```bash
uv venv --python 3.11
source .venv/bin/activate
uv pip install -e ".[dev]"
make data && make test
```

---
## Branch Roadmap

- [x] **1. `feature/project-setup`** *(this branch)* — Folders, `uv` environment, decision log, and `load_raw()` + tests.
- [ ] **2. `feature/data-audit-and-cleaning`** — Audit raw data issues and build deterministic `clean()`.
- [ ] **3. `feature/feature-governance`** — Check the Sunday 23:59 rule and block data leakage.
- [ ] **4. `feature/imbalance-and-intern-model`** — Explore the 3.94% failure rate and explain Claims A & B.
- [ ] **5. `feature/validation-and-cost-metrics`** — Build `GroupKFold`, temporal split, and Euro cost metrics.
- [ ] **6. `feature/honest-baseline`** — First honest baseline model, validation comparison, and cost table.
- [ ] **7. `feature/imbalance-remedies`** — Test class weights, under-sampling, SMOTE leak demo, and Claim E calibration.
- [ ] **8. `feature/temporal-features-and-modes`** — Past-only pump features, cavitation indicator, and Claim D modes.
- [ ] **9. `feature/sunday-evening-list`** — Final 12 vs. 24 weekly budget, Claim C (Site S2), sensor retrofit, and limits.
- [ ] **10. `feature/final-documentation`** — Final executive summary and full reproducibility check.
