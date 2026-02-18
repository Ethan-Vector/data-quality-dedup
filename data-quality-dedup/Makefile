PYTHON ?= python3
VENV ?= .venv
PY := $(VENV)/bin/python
PY_CACHE := .pycache

.PHONY: install run test lint format clean package

install:
	$(PYTHON) -m venv $(VENV)

run:
	PYTHONPATH=src PYTHONPYCACHEPREFIX=$(PY_CACHE) $(PY) -m data_quality_dedup.cli run --input examples/sample_records.json --output output/cleaned.json

test:
	PYTHONPATH=src PYTHONPYCACHEPREFIX=$(PY_CACHE) $(PY) -m unittest discover -s tests -p 'test_*.py'

lint:
	PYTHONPATH=src PYTHONPYCACHEPREFIX=$(PY_CACHE) bash scripts/lint.sh

format:
	bash scripts/format.sh

clean:
	rm -rf .venv .pytest_cache .ruff_cache .pycache build dist *.egg-info output

package:
	bash scripts/package.sh
