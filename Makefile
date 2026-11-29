.PHONY: install test lint build

install:
	python -m pip install -e . pytest

test:
	PYTHONPATH=src python -m pytest -q

lint:
	python -m compileall -q src

build:
	python -m build
