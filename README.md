# QA Bootcamp: Week 3

Week 3 repository covering SQL data-quality auditing on an online hardware shop database, Python fundamentals, porting the Week 2 TypeScript profile validator to Python, and automated API, unit, and database tests with `pytest`.

## What's in here

| Path | What it's for |
|---|---|
| `data/` | `shop.db`, a SQLite database for an online hardware shop (`customers`, `products`, `orders`, `order_items`). |
| `sql/` | SQL practice and data-quality queries (`sql/data-quality.sql`). |
| `python_basics/` | Code-along Python scripts covering dictionaries, functions, conditionals (`if`/`elif`/`else`), `None`, and `requests` (`get_products.py`). |
| `src/` | Application and utility code, including `profile_validator.py` plus black-box modules (`chatbot/` and `agent/`). |
| `tests/` | `pytest` test suite, shared fixtures (`conftest.py`), and `test_setup.py` environment check. |

## Prerequisites

- Python 3.9 or newer (`python3 --version` on Linux/macOS, `python --version` on Windows)
- SQLite CLI or DBeaver (read-only connection recommended when inspecting `data/shop.db`)
- `requests` and `pytest` installed in your virtual environment

## Set up

Create a virtual environment in the project folder:

```bash
python3 -m venv venv
```

Activate it:

- **Mac or Linux:**

  ```bash
  source venv/bin/activate
  ```

- **Windows:**

  ```powershell
  venv\Scripts\activate
  ```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run SQL Data-Quality Checks

Run the five data-integrity rule queries against `data/shop.db`:

```bash
sqlite3 data/shop.db < sql/data-quality.sql
```

Checks covered in `sql/data-quality.sql`:

1. Orphaned orders referencing non-existent customers
2. Duplicate customer email addresses
3. `order_items` rows with zero, negative, or `NULL` quantities
4. Products with missing or invalid prices
5. Order total mismatches against summed line items

## Run Python Scripts & Validator

Run the practice scripts and `requests` check in `python_basics/`:

```bash
python3 python_basics/dictionaries.py
python3 python_basics/functions.py
python3 python_basics/conditionals.py
python3 python_basics/none_example.py
python3 python_basics/get_products.py
```

Run the ported profile validator (`is_notified`):

```bash
python3 src/profile_validator.py
```

## Run the Tests

Run individual test files or the full `pytest` suite:

```bash
pytest tests/test_pytest_basics.py -v
pytest tests/test_profile_validator.py -v
pytest tests/test_api.py -v
pytest tests/test_cart.py -v -s
pytest tests/test_shop_data.py -v
pytest
```

Because `pytest.ini` adds `src` to the Python path, tests can import modules directly:

```python
from profile_validator import is_notified
from chatbot import ask, all_answers
from agent import run_agent
```

Fixtures in `tests/conftest.py`:

- `cart`: Creates a cart via `POST /carts`, yields the cart ID, and deletes it via `DELETE /carts/{id}` on teardown (`timeout=10`).
- `db`: Opens `data/shop.db` in read-only mode (`?mode=ro`) and closes the connection on teardown.