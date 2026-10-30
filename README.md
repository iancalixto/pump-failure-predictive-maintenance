# DSNSE 2026 - Final team projects

Data Science in Natural Sciences and Engineering (DSNSE), FH Kufstein, winter semester 2026/27.

These projects exist to familiarise you with applying your data-science skills in the natural sciences and in engineering. Each project works with a type of data that is common in one branch of these fields, and each one centres on a single methodological problem that exists in that dataset. 

## The projects

| Folder | Field | Context | The problem the project addresses |
|---|---|---|---|
| [Chemometrics_Compound_Library_Representative_Sampling](Chemometrics_Compound_Library_Representative_Sampling/PROJECT.md) | Medicinal chemistry / drug discovery | A biotech company can test only 1 000 of its 10 000 compounds against a new kinase target and must decide which 500 to test first | Representative sampling in a structured population; honest validation of a model that must generalise to chemistry it has not seen |
| [Chemometrics_NIR_Tablet_Dimension_Reduction](Chemometrics_NIR_Tablet_Dimension_Reduction/PROJECT.md) | Pharmaceutical process analytics | A tablet manufacturer wants to replace a slow HPLC lab assay with a five-second near-infrared spectrum (350 wavelengths) | Dimension reduction (PCA, PLS) when there are far more variables than real degrees of freedom; batch and instrument effects |
| [Health_Data_Rare_Disease_Data_Scarcity](Health_Data_Rare_Disease_Data_Scarcity/PROJECT.md) | Clinical research | A clinic has 140 labelled patients on a new drug, 2 500 unlabelled ones, and a 7 000-patient registry on an older drug | Prediction under data scarcity: validation with tiny n, transfer learning from related data, using unlabelled patients and surrogate outcomes |
| [Instrument_Data_Hardness_Tester_Drift](Instrument_Data_Hardness_Tester_Drift/PROJECT.md) | Materials / production engineering | A heat-treatment plant's hardness tester drifts as its diamond tip wears, and the tip is replaced halfway through two years of data | Detecting measurement drift, telling instrument change from process change, harmonising data from before and after an instrument change |
| [Predictive_Maintenance_Pump_Failure_Early_Imbalanced_Data](Predictive_Maintenance_Pump_Failure_Early_Imbalanced_Data/PROJECT.md) | Mechanical / process engineering | A fleet of 200 pumps with weekly condition-monitoring data; about 4 % of pump-weeks end in a failure | Classification with a rare positive class: metrics, resampling and weighting, calibration, cost-based decisions |
| [Product_LifeCycle_Management_Li_Ion_Field_Trends](Product_LifeCycle_Management_Li_Ion_Field_Trends/PROJECT.md) | Electrochemistry / battery manufacturing | A cell manufacturer merges factory, telematics and warranty data for 6 500 lithium-ion cells and reads trends from pivot tables | Confounding and Simpson's paradox: correlations that reverse when stratified, mix shift, feature governance for a deployment model |
| [Screening_Patients_Iron_Overload_Anomaly_Detection](Screening_Patients_Iron_Overload_Anomaly_Detection/PROJECT.md) | Population health / laboratory medicine | A screening study of 10 000 adults with a blood panel and a genotype; the clinic's referral rule finds some cases and misses others | Anomaly detection in a multivariate panel, and evaluating it when the labels were produced by the very process you want to replace |
| [Telemedicine_Hypertension_Coaching_Causality](Telemedicine_Hypertension_Coaching_Causality/PROJECT.md) | Health insurance / epidemiology | An insurer ran a blood-pressure coaching programme with voluntary enrolment, a randomised pilot, stock-outs and an invitation threshold | Causal inference from observational data: confounding, instruments, regression discontinuity, and why feature importance is not causation |

Each project folder contains:

* `PROJECT.md` - the situation, the claims you must test, the tasks per phase and the rules.
* `BACKGROUND.md` - a primer on the domain and on the statistical ideas the project is built around. Read it first if the field is new to you.
* `data/DATA_DICTIONARY.md` - every column, its unit, and when it becomes known.
* `data/*.csv` - the data. Nobody has cleaned it.
* `starter.ipynb` - a starter notebook: loads the data, runs the first audit steps, shows one project-specific first look and wires the correct cross-validation for the project. Open it first; it is a starting point, not a solution.

## Required and optional tasks

Every brief marks some tasks **(optional)**. The required tasks carry the learning goal of the project and are what the strategy and the final presentation are judged on. Optional tasks go further; do them only when every required task is done well. A complete project is one where every required task is done and defended, not one that touches every task.

The last part of every `BACKGROUND.md` is called **Code you will need**: short snippets for every method in the brief that a data-science student may not have used before (grouped cross-validation, Mahalanobis distance, a CUSUM chart, a Wald ratio, PLS-DA, ...). They are the few lines between knowing the name of a method and having run it. They are not solutions.

## How to work on this

The goal is **not** to feed the files to an AI and ask it to solve the project. The aim is to understand the dataset and the problem step by step, and to make sound decisions based on the available information and on what you read in the project brief, the background primer and the data dictionary. You will be asked to defend every decision: why this validation scheme, why this feature was excluded, why this model, why this threshold. "AI suggested it" is not an answer.

Work in your team, in the order the phases are given. Phase 0 (audit and feature governance) is where most projects are won or lost; do not skip it. Depth beats breadth: a team that does the required tasks of Phases 0 and 1 thoroughly and explains every decision is in a better position than a team that touches every task superficially.

## Timeline

| Date | Session | What is expected |
|---|---|---|
| Fr. 30.10.2026 | Today | We understand the problem: read the brief, the primer and the data dictionary, open the data, form your team |
| 30.10. - 05.11.2026 | Your own time | Work on the project |
| Fr. 06.11.2026 | Strategy discussion | You present your strategy: how you understand the problem, how you will validate, what you will build, in which order. I expect every team to have understood its project and to have a strategy |
| 06.11.2026 - 07.01.2027 | Your own time | Carry out the strategy |
| Fr. 08.01.2027 | Final session | Presentation of your outcomes and findings |

Every person in the group must participate in the work and in both presentations.

## Grading

**Project (50 %)**

* Strategy (20 %)
* Code (20 %)
* Documentation (10 %)

**Presentation of the project (25 %)**

* Peer feedback (15 %)
* Answering the question (10 %)

**In-class presence and participation (25 %)**, 5 % per half-day session:

| Day | Date | Time | Share |
|---|---|---|---|
| Sa. | 03.10.2026 | 08:45 - 13:00 | 5 % |
| Sa. | 03.10.2026 | 14:00 - 18:15 | 5 % |
| Fr. | 30.10.2026 | 14:00 - 18:30 | 5 % |
| Fr. | 06.11.2026 | 14:00 - 18:15 | 5 % |
| Fr. | 08.01.2027 | 14:00 - 19:30 | 5 % |

**Make-up points for approved absence** (only for those who miss a class):

* You must officially apply for an exemption (Freistellungsantrag) at the university administration.
* For each half day of class missed, and once your exemption is approved, you can do one bonus homework.
* Contact me before or after class, in person or by e-mail, if you missed a class, informed the university, and would like to make up for the lost points.
