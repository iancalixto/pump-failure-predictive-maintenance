# Which Pump Fails Next Week?
**Early Warning for Rare Failures in an Industrial Pump Fleet**  
Course: Data Science in Natural Sciences and Engineering (DSNSE) — FH Kufstein (WS 2026/27)  
Team: **Ian Calixto · Tamino Schumacher · Leon Wohlers**

---
## What This Branch Adds (`feature/imbalance-remedies` — Step 7 of 10 · Phase 2 Part A)

In `notebooks/03_imbalance_remedies.ipynb`, we compared **9 imbalance methods** using the exact same chronological split and out-of-fold threshold protocol:

1. **Non-linear trees + threshold moving beat resampling:** Switching from `LogisticRegression` (`€4.32M/yr`) to plain `HistGradientBoosting` with OOF threshold moving cut annualized cost to **`€2.96M/yr`** (`€3.20M/yr` at 12 inspections/week, catching **`67.3%`** of failures) while keeping honest probabilities (`Brier = 0.0235`). Under-sampling threw away useful majority data (`PR-AUC` dropped to `0.475`), and honest `SMOTE` inside `imblearn.pipeline.Pipeline` (`€3.37M/yr`) did not beat threshold moving.
2. **Why SMOTE *before* splitting is a classic leak:** Running `SMOTE` on the full table before splitting caused `PR-AUC` to jump from `0.633` to a **fake `0.9986`**, because nearest-neighbor interpolation creates synthetic training clones directly anchored on test-set failures.
3. **Claim E Verdict (*"30% probability means 3 in 10 fail"*):** **False for weighted or resampled models unless recalibrated!** On `LogisticRegression(class_weight="balanced")`, out of `250` test pump-weeks scored **25%–35% ("~30%")**, only **`1.6%` actually failed** (an **18.7x overestimate**!). Applying **Bayes prior correction** or **held-out Platt calibration (`CalibratedClassifierCV`)** restored true failure probabilities (`Mean Pred Prob ~4%`).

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
- [x] **5. `feature/validation-and-cost-metrics`** — Tested `validation.py` and `metrics.py`.
- [x] **6. `feature/honest-baseline`** — Phase 1 baseline (`€4.32M/yr`), validation proof, and `viz.py` charts.
- [x] **7. `feature/imbalance-remedies`** *(this branch)* — 9-remedy benchmark (`€2.96M/yr`), SMOTE `0.9986` leak proof, and **Claim E** repair.
- [ ] **8. `feature/temporal-features-and-modes`** — Past-only pump features, cavitation indicator, and Claim D modes.
- [ ] **9. `feature/sunday-evening-list`** — Final 12 vs. 24 weekly budget, Claim C (Site S2), sensor retrofit, and limits.
- [ ] **10. `feature/final-documentation`** — Final executive summary and full reproducibility check.
