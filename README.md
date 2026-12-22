# Which Pump Fails Next Week?
**Early Warning for Rare Failures in an Industrial Pump Fleet**  
Course: Data Science in Natural Sciences and Engineering (DSNSE) — FH Kufstein (WS 2026/27)  
Team: **Ian Calixto · Tamino Schumacher · Leon Wohlers**

---
## What This Branch Adds (`feature/data-audit-and-cleaning` — Step 2 of 10)

Before training any model, we checked every column of the raw dataset in `notebooks/00_data_audit.ipynb` and turned our findings into tested cleaning rules in `src/pumpfail/clean.py` (**8 tests passing**):

1. **40 exact duplicate rows removed (`10,249` -> `10,209` rows):** 40 `(pump_id, week_start)` pairs were exported twice with identical numbers and different `record_id`s.
2. **9 pumps started mid-year (kept):** 9 pumps have fewer than 52 weeks, but once they start reporting, they have **zero missing weeks** until the end of 2025. They are real working pumps, so we keep them.
3. **Missing sensors are NOT random:**
   - **25 older pumps** have 100% missing vibration (no accelerometer installed).
   - **29 older motors** have 100% missing winding temperature — heavily concentrated at **Site S3 (`47.4%` missing)**!
   - By contrast, discharge pressure (`2.2%`), bearing temperature (`1.6%`), and seal leak (`3.1%`) have small random telemetry gaps across all sites.
   - *Our fix:* Add `has_vib_sensor` and `has_rtd_sensor` (`0/1` flags), and **do not fill medians here** (imputation happens later inside cross-validation folds to avoid data leakage).
4. **94 fake zero vibration values fixed:** Every row has `running_hours >= 5 h` and real vibration starts at `0.30 mm/s`, so `vibration_rms_mm_s == 0.0` (94 rows) is a lost sensor signal -> converted to `NaN`. Meanwhile, `seal_leak_rate_ml_h == 0.0` (88 rows) smoothly touches `0.1 ml/h` and represents a dry, intact seal -> kept as `0.0`.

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
- [x] **2. `feature/data-audit-and-cleaning`** *(this branch)* — Audit notebook (`00_data_audit.ipynb`) and tested `clean()` (`10,209 x 32`).
- [ ] **3. `feature/feature-governance`** — Check the Sunday 23:59 rule and block data leakage.
- [ ] **4. `feature/imbalance-and-intern-model`** — Explore the 3.94% failure rate and explain Claims A & B.
- [ ] **5. `feature/validation-and-cost-metrics`** — Build `GroupKFold`, temporal split, and Euro cost metrics.
- [ ] **6. `feature/honest-baseline`** — First honest baseline model, validation comparison, and cost table.
- [ ] **7. `feature/imbalance-remedies`** — Test class weights, under-sampling, SMOTE leak demo, and Claim E calibration.
- [ ] **8. `feature/temporal-features-and-modes`** — Past-only pump features, cavitation indicator, and Claim D modes.
- [ ] **9. `feature/sunday-evening-list`** — Final 12 vs. 24 weekly budget, Claim C (Site S2), sensor retrofit, and limits.
- [ ] **10. `feature/final-documentation`** — Final executive summary and full reproducibility check.
