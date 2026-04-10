# ENTRO-QUANTUM Makefile (E-LAB-07)

.PHONY: help install test clean build deploy docs docker

# Colors
GREEN := \033[0;32m
RED := \033[0;31m
NC := \033[0m # No Color

help:
	@echo "$(GREEN)ENTRO-QUANTUM Commands:$(NC)"
	@echo "  make install    - Install package"
	@echo "  make test       - Run tests"
	@echo "  make clean      - Clean build artifacts"
	@echo "  make build      - Build PyPI package"
	@echo "  make deploy     - Deploy to PyPI"
	@echo "  make docs       - Build documentation"
	@echo "  make docker     - Build Docker image"
	@echo "  make run        - Run quantum simulation"

install:
	pip install -e .

install-dev:
	pip install -e .[dev]
	pip install -r requirements-dev.txt

test:
	pytest tests/ -v --cov=entro_quantum

test-verbose:
	pytest tests/ -v -s --cov=entro_quantum --cov-report=html

clean:
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info
	rm -rf __pycache__
	rm -rf .pytest_cache
	rm -rf .coverage
	rm -rf htmlcov
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete

build: clean
	python -m build

deploy: build
	twine upload dist/*

docker:
	docker build -t entro-quantum:latest .

docker-run:
	docker run --rm entro-quantum:latest --steps 500

run:
	python bin/run_simulation.py --steps 500 --verbose

run-uncertainty:
	python bin/run_simulation.py --test uncertainty --verbose

run-entanglement:
	python bin/run_simulation.py --test entanglement --nodes 3 --verbose

run-observer:
	python bin/run_simulation.py --test observer --verbose

lint:
	flake8 entro_quantum tests
	black --check entro_quantum tests

format:
	black entro_quantum tests

pre-commit:
	pre-commit run --all-files

version:
	@echo "ENTRO-QUANTUM v1.0.0 (E-LAB-07)"
	@echo "DOI: 10.5281/zenodo.19478805"

docs:
	cd docs && make html

serve-docs:
	cd docs && python -m http.server 8000

release: test build
	@echo "$(GREEN)Ready to release v1.0.0$(NC)"
	@echo "Run: git tag v1.0.0 && git push --tags"
