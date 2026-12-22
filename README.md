# Which Pump Fails Next Week?
**Early Warning for Rare Failures in an Industrial Pump Fleet**  
Course: Data Science in Natural Sciences and Engineering (DSNSE) — FH Kufstein (WS 2026/27)  
Team: **Ian Calixto · Tamino Schumacher · Leon Wohlers**

---
## What This Branch Adds (`feature/imbalance-and-intern-model` — Step 4 of 10 · End of Phase 0)

In `notebooks/01_imbalance_and_intern_model.ipynb`, we measured how rare failures really are and reproduced the "Intern's Model" to test **Claim A** and **Claim B**:

1. **Small real sample size (`3.94%` failures):** Out of `10,209` pump-weeks, only **`402` are failures** across `185` pumps (`15` pumps never fail all year). In the last 13 weeks of the year (`2,600` rows), there are `104` failures total — and rare causes like `motor` (`35/yr`) or `cavitation` (`43/yr`) have very few examples.
2. **Claim A is False (*"96% accuracy means the problem is solved"*):** Because 96% of weeks are healthy, a dummy rule that always predicts *"no failure"* already gets **`96.00%` accuracy** while missing every breakdown (**>€7.2M/year** in breakdown bills). The intern's `LogisticRegression` at the default `0.50` threshold gets **`96.54%` accuracy** yet misses **`85` out of `104` breakdowns (`81.7%` missed)**!
3. **Claim B is False (*"The model almost never raises a flag, so sensors tell us nothing"*):** The sensors actually carry strong signal (`ROC-AUC = 0.856`, giving failing pumps a **15x higher median risk score: `15.1%` vs. `1.0%`**). It only stayed quiet because a `50%` alarm cutoff is way too high for a `3.9%` event — lowering the cutoff to our economic break-even (`6.7%`) already catches **`71.2%` of failures (`74/104`)** with the exact same sensor data!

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
- [x] **4. `feature/imbalance-and-intern-model`** *(this branch)* — Imbalance breakdown and refutation of **Claims A & B**.
- [ ] **5. `feature/validation-and-cost-metrics`** — Build `GroupKFold`, temporal split, and Euro cost metrics.
- [ ] **6. `feature/honest-baseline`** — First honest baseline model, validation comparison, and cost table.
- [ ] **7. `feature/imbalance-remedies`** — Test class weights, under-sampling, SMOTE leak demo, and Claim E calibration.
- [ ] **8. `feature/temporal-features-and-modes`** — Past-only pump features, cavitation indicator, and Claim D modes.
- [ ] **9. `feature/sunday-evening-list`** — Final 12 vs. 24 weekly budget, Claim C (Site S2), sensor retrofit, and limits.
- [ ] **10. `feature/final-documentation`** — Final executive summary and full reproducibility check.
