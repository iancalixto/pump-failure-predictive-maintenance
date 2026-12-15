# Feature Governance Register — The Sunday 23:59 Deployment Rule

**Deployment Cutoff:** Every Sunday at **23:59**, the model generates the prioritized inspection list for the upcoming calendar week (Monday 00:00 to Sunday 23:59).  
**Rule:** A column may enter the predictor matrix `X` **if and only if** (1) its value is deterministically known by Sunday 23:59 *before* the target week starts, and (2) it generalizes physically across unseen pumps and future operating years.

## Complete 32-Column Audit (`data/interim/pump_clean.csv`)

| # | Column | Group | Known on Sunday 23:59? | Governance Role | Engineering Justification |
| :- | :--- | :--- | :---: | :--- | :--- |
| 1 | `record_id` | Identifier | Yes | **Excluded (ID)** | Arbitrary database export key with zero physical meaning. |
| 2 | `pump_id` | Identifier | Yes | **Excluded (Group Key)** | Used strictly for `GroupKFold` and per-pump past rolling windows. Feeding tag IDs into `X` causes pump memorization instead of physical generalization. |
| 3 | `week_start` | Temporal Key | Yes | **Excluded (Time Key)** | Used strictly for chronological sorting and temporal splitting. Absolute 2025 timestamps do not generalize to 2026+; seasonal physics are captured by temperature/humidity sensors. |
| 4 | `site` | Master Data | Yes | **Feature (Categorical)** | Static plant location (`S1`, `S2`, `S3`), capturing environmental/operational context. |
| 5 | `fluid` | Master Data | Yes | **Feature (Categorical)** | Pumped medium (`clean_water`, `slurry`, `chemical`) driving abrasion and corrosion rates. |
| 6 | `rated_power_kw` | Master Data | Yes | **Feature (Numeric)** | Nominal motor power known since installation. |
| 7 | `rated_speed_rpm` | Master Data | Yes | **Feature (Numeric)** | Shaft speed (`1450` or `2950` rpm) governing mechanical stress frequency. |
| 8 | `install_year` | Master Data | Yes | **Feature (Numeric)** | Commissioning year reflecting cumulative structural age. |
| 9 | `duty_cycle` | Master Data | Yes | **Feature (Categorical)** | `continuous` vs. `intermittent` operating regime. |
| 10 | `running_hours` | Operating | Yes | **Feature (Numeric)** | Active operating hours accumulated during the week just ended (`<= 168 h`). |
| 11 | `starts_count` | Operating | Yes | **Feature (Numeric)** | Weekly motor start cycles (inrush thermal and mechanical torque stress). |
| 12 | `flow_ratio_bep` | Operating | Yes | **Feature (Numeric)** | Operating flow relative to Best Efficiency Point (`1.0 = optimal`; off-BEP induces radial thrust and cavitation). |
| 13 | `suction_pressure_bar` | Operating | Yes | **Feature (Numeric)** | Inlet gauge pressure; low values erode Net Positive Suction Head (NPSH) margin. |
| 14 | `discharge_pressure_bar` | Operating | Yes | **Feature (Numeric)** | Outlet gauge pressure reflecting hydraulic head load. |
| 15 | `fluid_temp_c` | Operating | Yes | **Feature (Numeric)** | Pumped fluid temperature (accelerates vapor pressure / cavitation and seal degradation). |
| 16 | `ambient_temp_c` | Operating | Yes | **Feature (Numeric)** | Pump-house air temperature affecting cooling efficiency. |
| 17 | `ambient_humidity_pct` | Operating | Yes | **Feature (Numeric)** | Relative humidity affecting motor insulation and bearing housing condensation. |
| 18 | `control_valve_pos_pct` | Operating | Yes | **Feature (Numeric)** | Discharge throttling valve opening (`%`). |
| 19 | `vibration_rms_mm_s` | Sensor | Yes | **Feature (Numeric)** | Weekly RMS bearing housing vibration velocity (ISO 20816 primary bearing wear signal). |
| 20 | `bearing_temp_c` | Sensor | Yes | **Feature (Numeric)** | Drive-end bearing temperature reflecting friction and lubrication breakdown. |
| 21 | `motor_winding_temp_c` | Sensor | Yes | **Feature (Numeric)** | Stator winding RTD temperature reflecting electrical/thermal overload. |
| 22 | `motor_current_pct` | Sensor | Yes | **Feature (Numeric)** | Mean motor current (`%` of rated) capturing shaft torque demand. |
| 23 | `seal_leak_rate_ml_h` | Sensor | Yes | **Feature (Numeric)** | Mechanical-seal drain leakage rate (`ml/h`). |
| 24 | `days_since_lubrication` | Maintenance | Yes | **Feature (Numeric)** | Days elapsed since last bearing re-greasing as of Sunday evening. |
| 25 | `weeks_since_pm` | Maintenance | Yes | **Feature (Numeric)** | Weeks elapsed since last scheduled preventive maintenance (nominal 26-week cycle). |
| 26 | `hours_since_overhaul` | Maintenance | Yes | **Feature (Numeric)** | Cumulative running hours since last major overhaul. |
| 27 | `last_maintenance_type` | Maintenance | Yes | **Feature (Categorical)** | Type of most recent completed intervention (`preventive` vs. `corrective`). |
| 28 | `has_vib_sensor` | Hardware Flag | Yes | **Feature (Numeric 0/1)** | Static equipment flag indicating presence of an online accelerometer (`175/200` pumps). |
| 29 | `has_rtd_sensor` | Hardware Flag | Yes | **Feature (Numeric 0/1)** | Static equipment flag indicating presence of a motor winding RTD (`171/200` pumps). |
| 30 | `failure_next_week` | Outcome | **No (Future)** | **Primary Target (`y`)** | Binary indicator (`0/1`) of unplanned breakdown during the *following* 7 days. |
| 31 | `failure_mode` | Outcome | **No (Future)** | **Secondary Target / Leak** | Root cause recorded by technicians *after* post-failure teardown (`none` when `y=0`). |
| 32 | `repair_cost_eur` | Outcome | **No (Future)** | **Forbidden Leakage** | Emergency work-order invoice booked *after* breakdown. Non-null iff `failure_next_week == 1`. |

## Why `repair_cost_eur` Produces a Perfect 1.0 Score Yet Is Useless

In `data/interim/pump_clean.csv`, `repair_cost_eur` is non-null on **402 out of 402** failures (`failure_next_week == 1`) and missing (`NaN`) on **9,807 out of 9,807** non-failures (`failure_next_week == 0`). Any tree ensemble or simple rule `repair_cost_eur.notna()` achieves **ROC-AUC = 1.000 and PR-AUC = 1.000** offline. However, on Sunday at 23:59 the breakdown has not occurred yet, so no emergency repair work order exists—making the feature 100% unavailable at prediction time (textbook target leakage).