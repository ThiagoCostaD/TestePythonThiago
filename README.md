# Python Technical Challenge

A Python project implementing two algorithmic solutions for banking operations, with full test coverage, linting, and code quality tooling.

---

## Project Structure

```
.
├── src/
│   ├── question1.py       # Contract and Contracts classes
│   └── question2.py       # Orders class
├── test/
│   ├── test_question1.py  # Tests for Question 1
│   └── test_question2.py  # Tests for Question 2
├── requirements.txt
├── Makefile
└── README.md
```

---

## Questions

### Question 1 — Top N Open Contracts

Given a list of contracts with outstanding debts and a list of associates who have already renegotiated, returns the IDs of the **top N debtors** who have not yet renegotiated, sorted from highest to lowest debt.

```python
contracts = [Contract(1, 1), Contract(2, 2), Contract(3, 3), Contract(4, 4), Contract(5, 5)]
renegotiated = [3]
top_n = 3

result = Contracts().get_top_N_open_contracts(contracts, renegotiated, top_n)
# result → [5, 4, 2]
```

### Question 2 — Combine Orders

Given a list of monetary requests from nearby agencies and a maximum value per trip, calculates the **minimum number of armored car trips** needed to fulfill all requests. Each trip carries at most 2 requests, and their combined value must not exceed `n_max`.

```python
orders = [70, 30, 10]
n_max = 100

result = Orders().combine_orders(orders, n_max)
# result → 2
```

---

## Requirements

- Python 3.8+
- pytest
- flake8 *(optional, for linting)*
- pytest-cov *(optional, for coverage)*
- black *(optional, for formatting)*

---

## Setup

**1. Create and activate a virtual environment:**

```bash
python3 -m venv venv
```

On macOS/Linux:
```bash
source venv/bin/activate
```

On Windows:
```bash
venv\Scripts\activate
```

**2. Install dependencies:**

```bash
make install
```

---

## Usage

| Command              | Description                                        |
|----------------------|----------------------------------------------------|
| `make help`          | Lists all available commands                       |
| `make install`       | Installs dependencies from requirements.txt        |
| `make test`          | Runs all tests with pytest                         |
| `make lint`          | Checks code style with flake8                      |
| `make format`        | Formats code automatically with black              |
| `make coverage`      | Generates test coverage report                     |
| `make check`         | Runs lint, tests and coverage in sequence          |
| `make requirements`  | Updates requirements.txt with current dependencies |
| `make clean`         | Removes Python cache files                         |

**Run tests:**
```bash
make test
```

**Check code style:**
```bash
make lint
```

**Generate coverage report:**
```bash
make coverage
```

---

## Running Tests Manually

```bash
pytest test/
```