# Which Pump Fails Next Week?
**Early Warning for Rare Failures in an Industrial Pump Fleet**  
Course: Data Science in Natural Sciences and Engineering (DSNSE) — FH Kufstein (WS 2026/27)  
Team: **Ian Calixto · Tamino Schumacher · Leon Wohlers**

---
## What This Branch Adds (`feature/feature-governance` — Step 3 of 10)

Every prediction is made on **Sunday at 23:59** for the coming week. In this branch, we audited all 32 columns against that rule (`docs/GOVERNANCE.md`) and added automatic leakage protection in `src/pumpfail/features.py` (**16 tests passing**):

- **26 safe deployment features (`FEATURES`):** Master pump data, weekly operating summaries, weekly sensor averages, maintenance status at the end of the week, plus `has_vib_sensor` and `has_rtd_sensor`.
- **3 helper keys excluded from `X`:** `record_id` (database ID), `pump_id` (used only to group folds and compute each pump's past history, so the model does not memorize pump tags), and `week_start` (used only to order and split time, since 2025 calendar dates will not repeat in 2026).
- **The "perfect" leaky column (`repair_cost_eur`):** Filled in only after an emergency breakdown (`402/402` failures). Feeding `repair_cost_eur` into a model gives a fake **`ROC-AUC = 1.0000` and `PR-AUC = 1.0000`**, which is completely useless on Sunday night because the breakdown bill does not exist yet!
- **Automatic code guard:** `split_features_target()` runs `validate_no_leakage(X)` and raises `LeakageError` if `repair_cost_eur`, `failure_mode`, `failure_next_week`, or IDs ever enter `X`.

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
- [x] **3. `feature/feature-governance`** *(this branch)* — `docs/GOVERNANCE.md`, `LeakageError` guards, and empirical leakage proof.
- [ ] **4. `feature/imbalance-and-intern-model`** — Explore the 3.94% failure rate and explain Claims A & B.
- [ ] **5. `feature/validation-and-cost-metrics`** — Build `GroupKFold`, temporal split, and Euro cost metrics.
- [ ] **6. `feature/honest-baseline`** — First honest baseline model, validation comparison, and cost table.
- [ ] **7. `feature/imbalance-remedies`** — Test class weights, under-sampling, SMOTE leak demo, and Claim E calibration.
- [ ] **8. `feature/temporal-features-and-modes`** — Past-only pump features, cavitation indicator, and Claim D modes.
- [ ] **9. `feature/sunday-evening-list`** — Final 12 vs. 24 weekly budget, Claim C (Site S2), sensor retrofit, and limits.
- [ ] **10. `feature/final-documentation`** — Final executive summary and full reproducibility check.
