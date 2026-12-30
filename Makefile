.PHONY: install data test kernel

install:
	uv pip install -e ".[dev]"

data:
	cp "Predictive_Maintenance_Pump_Failure_Early_Imbalanced_Data/data/pump_weekly_condition.csv" data/raw/
	cp "Predictive_Maintenance_Pump_Failure_Early_Imbalanced_Data/data/DATA_DICTIONARY.md" docs/

test:
	.venv/bin/pytest -v

kernel:
	.venv/bin/python -m ipykernel install --user --name pumpfail --display-name "Python (pumpfail)"
