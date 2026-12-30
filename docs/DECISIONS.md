# Engineering Decision Log

Every methodological, data-cleaning, validation, and modeling choice in this project is recorded below so every team member can defend it with empirical and domain evidence.

| ID | Step / Phase | Decision | Rationale & Domain Evidence | Discarded Alternative |
| :--- | :--- | :--- | :--- | :--- |
| **D-001** | Step 1 (Setup) | Package reusable logic in `src/pumpfail/` with `pytest` tests and isolate raw data in `data/raw/` (git-ignored). | Guarantees identical data loading, cleaning, validation splits, and cost calculations across all notebooks and team machines without risking accidental edits to raw historian exports. | Copy-pasting ad-hoc helper functions across notebooks or committing raw CSV binaries to Git branches. |
