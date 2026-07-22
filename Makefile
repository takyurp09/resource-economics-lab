.PHONY: setup data build test lint all

setup:
	python -m pip install -e ".[dev]"

data:
	python scripts/fetch_real_data.py

build:
	python scripts/build_course.py
	python scripts/validate_notebooks.py
	python scripts/generate_outputs.py

test:
	pytest -q

lint:
	ruff check src scripts tests

all: data build test
