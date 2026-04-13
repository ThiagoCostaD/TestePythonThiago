# Variables for easier maintenance
PYTHON = python3
PIP = pip
TEST_DIR = test
SRC_DIR = src

.PHONY: help install test clean lint format check requirements

help:
	@echo "Available commands:"
	@echo "  make install      - Installs dependencies (pytest, etc)"
	@echo "  make test         - Runs all tests using pytest"
	@echo "  make unittest     - Runs tests using the standard unittest"
	@echo "  make clean        - Removes Python cache files (__pycache__)"
	@echo "  make lint         - Checks code style (requires flake8)"
	@echo "  make coverage     - Generates test coverage report (requires pytest-cov)"
	@echo "  make format       - Formats code automatically with black"
	@echo "  make check        - Runs lint, tests and coverage in sequence"
	@echo "  make requirements - Updates requirements.txt with current dependencies"

install:
	$(PIP) install -r requirements.txt

test:
	pytest

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name ".DS_Store" -delete
	find . -type f -name "*:Zone.Identifier" -delete
	rm -f .coverage

lint:
	$(PIP) install flake8
	flake8 $(SRC_DIR) $(TEST_DIR)

coverage:
	pytest --cov=$(SRC_DIR) $(TEST_DIR) --cov-report=term-missing

format:
	$(PIP) install black
	black $(SRC_DIR) $(TEST_DIR)

check:
	$(MAKE) lint
	$(MAKE) test
	$(MAKE) coverage

requirements:
	pip freeze > requirements.txt