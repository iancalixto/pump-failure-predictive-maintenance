# Which Pump Fails Next Week?
**Early Warning for Rare Failures in an Industrial Pump Fleet**  
Course: Data Science in Natural Sciences and Engineering (DSNSE) — FH Kufstein (WS 2026/27)  
Team: **Ian Calixto · Tamino Schumacher · Leon Wohlers**

---
## What This Branch Adds (`feature/validation-and-cost-metrics` — Step 5 of 10 · Phase 1 Code)

Rows from the same pump are not independent, and accuracy does not measure Euros. In this branch, we built and tested our validation and cost modules (**22 unit tests passing**):

1. **Honest Validation (`src/pumpfail/validation.py`):**
   - `group_cv(n_splits=5)`: `GroupKFold` by `pump_id` so the same pump never appears in both training and validation of a fold (used to test unseen pumps and pick thresholds on training data without leakage).
   - `temporal_split(df, n_train_weeks=39)`: Trains on weeks 1–39 (`7,609` rows) and tests on the future 13 weeks (`2,600` rows, Oct–Dec 2025).
2. **Business Cost & Capacity Metrics (`src/pumpfail/metrics.py`):**
   - `operational_cost()`: `€1,200 * inspections + €18,000 * missed_failures` (checked against hand-calculated unit tests).
   - `annualize_cost()`: Scales 13-week test costs by `52 / 13 = 4` to a full 52-week year.
   - `best_threshold()`: Finds the Euro-minimizing cutoff on out-of-fold training predictions without touching test data.
   - `weekly_top_k_flags()` & `recall_at_weekly_budget()`: Flags at most `k = 12` highest-risk pumps *inside each calendar week* to match real technician capacity.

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
## Progress So Far

- [x] **1. `feature/project-setup`** — Folders, `uv` environment, decision log, and `load_raw()`.
- [x] **2. `feature/data-audit-and-cleaning`** — Audit notebook and tested `clean()` (`10,209 x 32`).
- [x] **3. `feature/feature-governance`** — `docs/GOVERNANCE.md` and `LeakageError` guards.
- [x] **4. `feature/imbalance-and-intern-model`** — Imbalance breakdown and refutation of Claims A & B.
- [x] **5. `feature/validation-and-cost-metrics`** *(this branch)* — Tested `validation.py` and `metrics.py` (`22 passed`).
- [ ] **6. `feature/honest-baseline`** — First honest baseline model, validation comparison, and cost table.
- [ ] **7. `feature/imbalance-remedies`** — Test class weights, under-sampling, SMOTE leak demo, and Claim E calibration.
- [ ] **8. `feature/temporal-features-and-modes`** — Past-only pump features, cavitation indicator, and Claim D modes.
- [ ] **9. `feature/sunday-evening-list`** — Final 12 vs. 24 weekly budget, Claim C (Site S2), sensor retrofit, and limits.
- [ ] **10. `feature/final-documentation`** — Final executive summary and full reproducibility check.
