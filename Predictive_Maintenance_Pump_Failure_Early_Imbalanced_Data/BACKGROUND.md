# Background primer: pumps, condition monitoring and the statistics of rare events

**Read this before the project brief if you have never worked with rotating machinery or with imbalanced classification.** It explains every technical term in the brief and the data dictionary, and the statistical ideas the project is built around. Nothing here requires prior knowledge of mechanical engineering.

---

## Part 1 - What a centrifugal pump is and how it fails

A **centrifugal pump** is the most common machine in any process plant. An electric **motor** turns a **shaft**; on the shaft sits an **impeller**, a wheel with curved vanes, inside a spiral casing. The spinning impeller flings the liquid outwards, converting speed into pressure. Water, slurry or chemicals enter at the **suction** side (the inlet) and leave at the **discharge** side (the outlet).

Four components wear out and account for nearly all failures:

| Component | What it does | How it fails | What you can measure |
|---|---|---|---|
| **Bearings** | Support the shaft so it spins with almost no friction | Fatigue of the rolling elements, lack of grease, contamination. Damage grows over weeks, then the bearing seizes | **Vibration** rises as the raceway roughens; **bearing temperature** rises as friction grows |
| **Mechanical seal** | Keeps the liquid inside the casing where the shaft passes through | The seal faces wear; leakage grows until it is unacceptable or the seal fails suddenly | **Seal leak rate** (ml/h collected from the drain). Many starts and stops and abrasive slurry wear seals faster |
| **Impeller / hydraulics** | Moves the liquid | **Cavitation**: when the pressure at the inlet is too low, vapour bubbles form and collapse violently on the impeller, eroding it like sandblasting | Low **suction pressure**, high **flow** (far above the design point), hot fluid; cavitation also causes a characteristic **vibration** and a drop in **discharge pressure** |
| **Motor** | Provides the torque | The winding insulation ages with temperature; the rule of thumb is that its life halves for every 10 °C. Overload and frequent starts heat the winding | **Winding temperature** (from an embedded sensor), **motor current** |

A fifth category, **other**, collects everything that cannot be predicted from the sensors: a coupling that breaks, a foreign object, a power supply fault. No model will catch those, and an honest analysis says so.

### Terms used in the data dictionary

* **BEP (best-efficiency point)**: the flow at which the pump was designed to run. `flow_ratio_bep` = actual flow / BEP flow. Running far above 1 increases cavitation risk and loads the bearings; running far below 1 causes recirculation and vibration. Both are bad; 0.8 to 1.1 is comfortable.
* **NPSH (net positive suction head)**: the pressure margin at the inlet that keeps the liquid from boiling. We do not have it directly, but `suction_pressure_bar`, `fluid_temp_c` and `flow_ratio_bep` together determine it. Low suction pressure + hot fluid + high flow = cavitation.
* **RMS vibration velocity (mm/s)**: the standard overall vibration measure of ISO 20816. For medium-size pumps, below 2.8 mm/s is good, 2.8 to 7.1 mm/s is the alert zone, above 7.1 mm/s is unacceptable.
* **RTD**: a resistance temperature sensor embedded in the motor winding. Older or smaller motors often have none, which is why `motor_winding_temp_c` is missing for some pumps.
* **Duty cycle**: `continuous` pumps run around the clock; `intermittent` pumps are started on demand (many starts, fewer running hours).
* **Preventive maintenance (PM)**: a scheduled intervention every 26 weeks (re-greasing, alignment check, seal inspection). **Corrective maintenance**: repair after a failure.

---

## Part 2 - What condition monitoring is trying to do

Maintenance strategies form a ladder:

1. **Run to failure.** Cheapest until something breaks; then it is very expensive (emergency repair, production loss).
2. **Preventive (time-based).** Replace parts on a fixed schedule, whether they need it or not. Wastes life of good parts and still misses failures between services.
3. **Predictive (condition-based).** Measure the machine, detect that a failure is developing, intervene *just before* it happens. This is what the sensors in our dataset are for, and what the model in this project should enable.

The economics decide everything. In our plant an unplanned failure costs about **EUR 18 000**; an inspection triggered by a warning costs about **EUR 1 200** and prevents the failure if one was really coming. So a warning is worth issuing whenever the probability of failure exceeds roughly 1 200 / 18 000 ≈ 7 %. A model that only raises a flag at 50 % probability would leave most of the money on the table. Keep this ratio in mind: it turns
"how good is the model" into "how much money does it save".

---

## Part 3 - The statistics of rare events

Failures are rare: in our data about 4 pump-weeks in 100 end in a failure. This single fact changes almost every step of the analysis.

### Why accuracy is useless

A model that always says "no failure" is right 96 % of the time. It is also worthless. **Accuracy** rewards getting the majority right; it barely notices the minority. The same holds for any metric that averages over all rows without regard to class.

### The confusion matrix and what to look at instead

Every decision rule produces four counts:

|  | Predicted: failure | Predicted: healthy |
|---|---|---|
| **Actually failed** | true positive (TP), the catch | false negative (FN), the missed failure, EUR 18 000 |
| **Actually healthy** | false positive (FP), the unnecessary inspection, EUR 1 200 | true negative (TN) |

* **Recall** (sensitivity) = TP / (TP + FN): the share of real failures the model caught.
* **Precision** = TP / (TP + FP): the share of warnings that were justified.
* **F1** = harmonic mean of precision and recall, a single compromise number.
* **Cost** = 1 200 · (TP + FP) + 18 000 · FN. This is the number the maintenance manager cares about.

All four depend on the **threshold**: the probability above which the model raises a flag. Moving the threshold trades precision for recall. Choosing it is a business decision, not a modelling default, and 0.5 is almost never the right answer for a rare event.

### Threshold-free metrics

* **ROC curve / ROC-AUC**: true-positive rate against false-positive rate across all thresholds. ROC-AUC is the probability that a random failing week is ranked above a random healthy week. It is insensitive to class imbalance, which is both its strength and its weakness: a model can have ROC-AUC 0.9 and still produce ten false alarms per real warning.
* **Precision-recall curve / PR-AUC** (average precision): precision against recall across thresholds. Its baseline is the prevalence (≈ 0.04 here), so it shows directly how much better than guessing the model is in the region that matters. For rare events, report **both** ROC-AUC and PR-AUC.
* **Calibration**: whether a predicted probability of 0.2 really means 20 % of such pumps fail. A cost-based threshold is only meaningful if the probabilities are calibrated. Plot predicted probability (binned) against the observed failure rate.

### What the standard remedies do, and what they do not do

| Remedy | What it changes | What it does not change | Watch out for |
|---|---|---|---|
| **Move the threshold** | The operating point: more recall, less precision | The ranking of the pumps (ROC-AUC, PR-AUC unchanged) | Pick the threshold on training/validation data with a cost argument, not on the test set |
| **Class weights / cost-sensitive loss** | Tells the learner that a missed failure costs more; shifts the decision boundary and can help the model spend capacity on the rare class | Often little change to the ranking of a strong model | Predicted probabilities are inflated; they are no longer failure rates |
| **Random under-sampling** of the majority | Balances the training set, makes training fast, can help weak learners and ensembles | Throws away information | Probabilities are badly inflated; use prior correction or recalibration |
| **Over-sampling / SMOTE** | Adds (synthetic) minority rows | Rarely beats class weights for tree ensembles | **Must be done inside the cross-validation loop.** Done before the split, synthetic copies of test rows end up in training and the score becomes fiction |
| **Balanced ensembles** (balanced bagging, balanced random forest, EasyEnsemble) | Each base learner sees a balanced bootstrap; the ensemble averages many views of the majority | - | Same calibration problem as under-sampling |
| **Better features** | Gives every learner a cleaner signal | - | Not an imbalance method, but usually the biggest lever |

The trap is to evaluate a remedy by accuracy or by F1 at threshold 0.5. Evaluate by PR-AUC, by recall at a fixed inspection budget, and by cost at the best threshold, and you will see what each method really did.

### Prior correction (undoing the distortion)

If a model was trained on data where the positive share was artificially raised from π to π′ (by weights or sampling), its predicted odds are inflated by the factor (π′/(1−π′)) / (π/(1−π)). Dividing the odds by this factor restores probabilities on the original scale. For a model trained with `class_weight="balanced"`, π′ = 0.5. This is exact for logistic regression and only approximate for tree ensembles (boosting with early stopping and
bagging do not reproduce the training prior exactly). The robust alternative is to fit a **calibrator** (Platt scaling, i.e. a logistic regression on the model's score, or isotonic regression) on held-out predictions, for example cross-wise on the out-of-fold predictions, and to check the result with a calibration curve.

### Several rare classes at once

The failure modes are themselves imbalanced: bearings fail far more often than motors. A multi-class model trained without weights learns the common modes and gives up on the rare ones (recall 0). Class weights, macro-averaged metrics (every class counts equally) and a per-class confusion matrix are the tools here.

---

## Part 4 - Validation when rows are not independent

Rows in this dataset are not independent samples:

* The same pump appears in up to 52 rows. Pumps differ systematically (alignment, foundation, age), so a model can learn "pump P117 is a bad pump" and look brilliant when P117 is in both training and test. Use **GroupKFold** with `pump_id` as the group to estimate how the model does on a pump it has never seen.
* Time runs forward. The model will be used on future weeks, so a **temporal split** (train on the first months, test on the last) is the most honest estimate of deployment performance. It also exposes seasonal effects.
* Sensor history matters. A pump's vibration *relative to its own recent baseline* is more informative than the absolute value, because every pump has its own normal level. Features built from previous weeks are legitimate; features built from *future* weeks are leakage.

---

## Part 5 - Leakage, specifically here

A column leaks when it is only known *after* the event you are predicting. In this dataset, `repair_cost_eur` is filled in only when a failure happened. A model given this column will be perfect and useless. `failure_mode` is the second target, not a feature. Everything else is known on Sunday evening before the week you are predicting.

---

## Part 6 - Code you will need

The snippets below are starting points, not solutions. Each one is the few lines that stand between knowing the name of a method and having run it. Read them, run them on the data, then adapt them. Column names are those of the data dictionary; `df` is the loaded table.

### Grouped and temporal validation

```python
import numpy as np, pandas as pd
from sklearn.model_selection import GroupKFold, cross_val_predict
df = pd.read_csv("data/pump_weekly_condition.csv", parse_dates=["week_start"])
cv = GroupKFold(n_splits=5)                                     # groups=df.pump_id
weeks = sorted(df.week_start.unique())
train, test = df.week_start < weeks[39], df.week_start >= weeks[39]     # first 39 weeks / last 13
```

### Everything that touches the training data goes inside the pipeline

```python
# uv add imbalanced-learn
from imblearn.pipeline import Pipeline            # imblearn's Pipeline accepts samplers; sklearn's does not
from imblearn.over_sampling import SMOTE
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
pipe = Pipeline([("impute", SimpleImputer(strategy="median")), ("scale", StandardScaler()),
                 ("smote", SMOTE(random_state=0)), ("clf", LogisticRegression(max_iter=2000))])
proba = cross_val_predict(pipe, X, y, cv=cv, groups=df.pump_id, method="predict_proba")[:, 1]
```

### Cost of a threshold, and the cost-optimal threshold

```python
def cost(proba, y, t):
    flag = proba >= t
    return 1200 * flag.sum() + 18000 * ((y == 1) & ~flag).sum()
ts = np.linspace(0.01, 0.99, 99)
best_t = ts[np.argmin([cost(proba_train, y_train, t) for t in ts])]   # chosen on training folds, not on the test weeks
```

### Prior correction after class weights or under-sampling

```python
pi, pi_train = y.mean(), 0.5            # true prevalence; prevalence the model was trained on (0.5 for balanced)
odds = proba / (1 - proba) * (pi / (1 - pi)) / (pi_train / (1 - pi_train))
proba_corrected = odds / (1 + odds)     # exact for logistic regression, approximate for trees; check with a calibration curve
```

### Features relative to the pump's own past

```python
g = df.sort_values("week_start").groupby("pump_id")
df["vib_median_4w"] = g.vibration_rms_mm_s.transform(lambda s: s.shift(1).rolling(4, min_periods=1).median())
df["vib_rel"] = df.vibration_rms_mm_s - df.vib_median_4w        # only past weeks: shift(1) keeps this week out
```

