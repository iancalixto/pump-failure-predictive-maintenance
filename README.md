# Which Pump Fails Next Week?
**Early Warning for Rare Failures in an Industrial Pump Fleet**  
Course: Data Science in Natural Sciences and Engineering (DSNSE) — FH Kufstein (WS 2026/27)  
Team: **Ian Calixto · Tamino Schumacher · Leon Wohlers**

---
## What This Branch Adds (`feature/honest-baseline` — Step 6 of 10 · End of Phase 1)

In `notebooks/02_honest_baseline.ipynb` (plus our clean grey-first/Okabe-Ito chart theme in `src/pumpfail/viz.py`), we completed all four tasks of **Phase 1**:

1. **Why Random K-Fold misleads:** Random `StratifiedKFold` puts different weeks of the same pump in train and validation, inflating tree `PR-AUC` by **+4.0 points** (`0.618` vs. `0.578` on `GroupKFold`). For management, we report the **Temporal Split (39 weeks train -> 13 future weeks test)** paired with **`GroupKFold`**.
2. **Right metrics vs. wrong metrics:** `Accuracy @ 0.50` (`96.54%`) and `F1 @ 0.50` (`0.297`) hide missed €18k breakdowns. Our plain `LogisticRegression` baseline reaches **`PR-AUC = 0.417` (>10x random `0.040`)**, catches **`49.0%` of failures under a 12-pump/week limit**, and outputs well-calibrated probabilities.
3. **€3.16M/year saved without touching test labels:** Picking the threshold on training `GroupKFold` out-of-fold predictions gives **`t_opt = 0.08`** (right near theoretical `0.067`), cutting annualized cost from **€7.49M** (no inspections) and **€6.24M** (`@ 0.50`) down to **€4.32M/year**.
4. **Which failure modes are caught:** At `t = 0.08`, linear baseline recall is high on **`seal` (`79.2%`)** and **`bearing` (`78.6%`)** (direct sensor rises), weak on **`motor` (`23.1%`)** and **`cavitation` (`0.0%`)** (non-linear physics -> addressed in Phase 2), and near zero on unpredictable **`other`** faults.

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
- [x] **6. `feature/honest-baseline`** *(this branch)* — Phase 1 baseline (`€4.32M/yr`), validation proof, and `viz.py` charts.
- [ ] **7. `feature/imbalance-remedies`** — Test class weights, under-sampling, SMOTE leak demo, and Claim E calibration.
- [ ] **8. `feature/temporal-features-and-modes`** — Past-only pump features, cavitation indicator, and Claim D modes.
- [ ] **9. `feature/sunday-evening-list`** — Final 12 vs. 24 weekly budget, Claim C (Site S2), sensor retrofit, and limits.
- [ ] **10. `feature/final-documentation`** — Final executive summary and full reproducibility check.
