# Project: Which pump fails next week?

**Early warning for rare failures in an industrial pump fleet**
Data Science in Natural Sciences and Engineering (DSNSE), FH Kufstein, 2026
Final team project, 3-4 students

---

## 1. The situation

You are the data-science team of a process company that runs **200 centrifugal pumps** at three sites. Pumps move water, slurry and hot chemicals around the plants. When one fails unexpectedly, a production line stops, a technician is called out at night, and the bill is on average **EUR 18 000**. A planned inspection triggered in time costs about **EUR 1 200** and, if a failure was really coming, prevents it.

Over the last year the company equipped the fleet with condition-monitoring sensors (vibration, temperatures, pressures, seal leakage) and now has a full year of weekly data: for each pump and each week, the sensor averages, the operating conditions and the maintenance state, plus the record of whether the pump failed in the following week and why.

The maintenance manager wants one thing: **every Sunday evening, a list of the pumps to inspect in the coming week.** The list should catch as many of the coming failures as possible without sending technicians to pumps that are fine.

At the kick-off meeting you hear:

> **Claim A** - *"An intern built a model last month. It has 96 % accuracy, so the problem is basically solved."*
>
> **Claim B** - *"But the model almost never raises a flag, so maybe the sensors are not telling us anything."*
>
> **Claim C** - *"Site S2 has the worst failure rate. Whatever S2 is doing wrong, the other sites should not copy it."*
>
> **Claim D** - *"Bearings are the only thing that matters. Seals, cavitation and motors are noise; do not waste time on them."*
>
> **Claim E** - *"If the model says 30 % failure probability, three out of ten of those pumps will fail. We can budget on that."*

Your job: find out why the intern's model is useless despite its accuracy, build a model that actually produces a useful Sunday-evening list, prove how much money it saves, and tell the manager how far the numbers can be trusted.

## 2. The data

* `data/pump_weekly_condition.csv` - 10 249 rows, 30 columns, one row per pump and week (200 pumps, up to 52 weeks each).
* `data/DATA_DICTIONARY.md` - every column, its unit, and when it becomes known.
* `starter.ipynb` - loads the data, runs a first audit, shows the imbalance and wires the grouped and the temporal validation. Start there.

Two targets:

* `failure_next_week` (0/1): did the pump fail in the week after the one described by the row? About 4 % of rows are failures. This is the **primary target**.
* `failure_mode` (`bearing`, `seal`, `cavitation`, `motor`, `other`, `none`): the root cause recorded after the repair. Secondary target.

The export comes straight from the historian and the maintenance system. Nobody has cleaned it. 

## 3. Tasks

The project has four phases, one per week. The learning goal of this project is **how to work with a rare positive class**: how to recognise that the imbalance is the problem, which remedies help, which only look like they help, and how to turn a probability into a decision that is worth money.

Tasks marked **(optional)** go beyond the core of the project; do them only when every required task is done well. A complete project is one where every required task is done and defended, not one that touches every task.

### Phase 0 - Data audit and the intern's model

1. **Audit.** Check types, ranges, units, duplicates and missing values. For every column with missing values, find out *whether the missingness is random* (does it depend on site, install year, pump?). Decide and justify how you treat it. Look for values that are physically impossible.
2. **Feature governance.** For every column, answer: *is this known on Sunday evening, before the week we predict?* Columns that are not must never enter a model. Find the one that would make your model perfect and explain why it is useless.
3. **Describe the imbalance.** How rare are failures overall, per site, per fluid, per failure mode, per month? How many failures does a single pump have? How many pumps never fail? What does this mean for the amount of information you actually have?
4. **Reproduce the intern's model.** Train a default classifier of your choice on the deployment features and report its accuracy, then its confusion matrix at the default threshold. Explain claims A and B to the manager in three sentences.

### Phase 1 - Metrics and the first honest baseline

1. **Validation design.** Rows of the same pump are not independent, and the model will be used on future weeks. Compare a random stratified K-fold with a **GroupKFold** by `pump_id` and with a **temporal split** (train on the first 39 weeks, test on the last 13). State which number you would put in front of the manager, and why.
2. **Metrics that fit the problem.** For the baseline model report ROC-AUC, PR-AUC (average precision), the precision-recall curve, recall at a fixed inspection budget (e.g. flag the 5 % highest-risk pump-weeks), and a calibration curve. Explain, with the numbers, why accuracy and F1 at threshold 0.5 are the wrong summaries here.
3. **Cost.** Using EUR 18 000 per missed failure and EUR 1 200 per inspection, compute the total yearly cost for: never inspecting, inspecting everything, the baseline model at threshold 0.5, and the baseline model at the **cost-optimal threshold**. Show how the threshold was chosen without touching the test data.
4. **Which failures does the model catch?** Break recall down by `failure_mode`. Which modes are caught, which are lost, and what does that tell you about where the information is?

### Phase 2 - Dealing with the imbalance

Build a systematic comparison. Use the same honest validation for every variant and the same set of metrics (PR-AUC, recall at fixed budget, cost at best threshold, calibration). Variants:

* **Threshold moving** on the plain model (your Phase 1 result).
* **Class weights / cost-sensitive learning** for at least a linear model and a tree ensemble.
* **Resampling**: random under-sampling and SMOTE (or another over-sampler), applied **inside** the cross-validation pipeline. Then, deliberately, apply SMOTE to the whole table *before* splitting and report what happens to the score. Explain the mechanism.
* **(optional) Balanced ensembles**: one of balanced bagging, balanced random forest, EasyEnsemble.
* **Probability repair**: show what class weights and under-sampling do to the predicted probabilities, and fix it (prior correction or a calibrator fitted on held-out folds). Answer claim E.
* **Feature engineering with the time structure**: every pump has its own normal vibration and temperature level. Build features that express the current week *relative to the pump's own recent past* (differences to the previous weeks' median, week-over-week slopes) and physically motivated indicators (e.g. a cavitation-risk flag from suction pressure and flow ratio). Measure what this does compared with the imbalance remedies.
* **Failure modes.** Train a multi-class model for `failure_mode` with and without class weights. Report per-class recall and macro-averaged scores. Answer claim D.

Finish with a table that ranks every variant by the metric the manager cares about, and a short paragraph for each remedy: what it changed, what it did not change, and why.

### Phase 3 - The Sunday-evening list

1. **Your recommended system.** Model, features, threshold rule, and the expected yearly cost compared with the current practice (no model). Give an uncertainty range (e.g. by bootstrapping the test weeks or across temporal folds).
2. **The manager's constraints.** The team can inspect at most **12 pumps per week**. How many failures per year does your list catch under that budget, and what would a second technician (24 pumps per week) be worth?
3. **Claim C.** Is S2 really doing something wrong? Compare the sites within fluid type and duty cycle before you answer.
4. **Sensors.** Some pumps have no vibration sensor and some motors have no winding-temperature sensor. How much worse is the model for those pumps? Is it worth retrofitting sensors, and on which pumps first?
5. **Limits.** Which failures will this system never catch, and why? Where would you expect the model to degrade (new pumps, new fluids, next year's seasons)?

## 4. Rules and hints

* You may use any Python library (`scikit-learn`, `imbalanced-learn`, `lightgbm`, `xgboost`, …). Document the environment.
* Everything in the report must be reproducible from the notebook.
* A high cross-validation score is not a result. A result is a yearly cost the manager can rely on, plus the reasons why.
* The first thing to do with a classifier for a rare event is to look at the confusion matrix, not the accuracy.
* Whatever you do to the training data (weights, sampling, feature scaling, imputation) must happen inside the cross-validation loop. If the score jumps to 0.99, you have not found a great model. You have found a leak.
* A probability that was produced after re-weighting is not a failure rate. Say so, or fix it.
* If a feature predicts the target perfectly, be suspicious before you are happy.
* There is no prize for the most complicated model. There is a prize for the most money saved per technician hour.
