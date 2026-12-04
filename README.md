# QA Bootcamp: Week 3

Week 3 repository covering SQL data-quality auditing on an online hardware shop database, Python fundamentals, porting the Week 2 TypeScript profile validator to Python, automated API, unit, and database tests with `pytest`, and black-box evaluation of a returns chatbot and a customer-support agent.

## What's in here

| Path | What it's for |
|---|---|
| `data/` | `shop.db`, a SQLite database for an online hardware shop (`customers`, `products`, `orders`, `order_items`). |
| `sql/` | SQL practice and data-quality queries (`sql/data-quality.sql`). |
| `python_basics/` | Code-along Python scripts covering dictionaries, functions, conditionals (`if`/`elif`/`else`), `None`, and `requests` (`get_products.py`). |
| `src/` | Application and utility code, including `profile_validator.py` plus black-box modules (`chatbot/` and `agent/`). |
| `tests/` | `pytest` test suite, shared fixtures (`conftest.py`), and `test_setup.py` environment check. |
| `experiments/` | Sandbox chatbot experiments: rule-based and similarity checks against the returns policy. |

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

Run the full suite and show the reasons for expected failures:

```bash
pytest tests/ -rx -v
```

Run individual test files:

```bash
pytest tests/test_pytest_basics.py -v
pytest tests/test_profile_validator.py -v
pytest tests/test_api.py -v
pytest tests/test_cart.py -v -s
pytest tests/test_shop_data.py -v
pytest tests/test_agent.py -v
```

Run only the capstone suites:

```bash
pytest tests/test_capstone_api.py tests/test_capstone_db.py -rx -v
```

Run the chatbot experiments (rule-based and similarity checks):

```bash
pytest experiments/ -v
```

Because `pytest.ini` adds `src` to the Python path, tests can import modules directly:

```python
from profile_validator import is_notified
from chatbot import ask, all_answers
from agent import run_agent
```

### Test file coverage

- `tests/conftest.py`: Shared fixtures (see below).
- `tests/test_capstone_api.py`: Tests adding a valid product via `POST /carts/{cart}` (with a `GET /carts/{cart}` check) and parametrized non-positive quantity validation (0, -1).
- `tests/test_capstone_db.py`: Uses the read-only `db` fixture and `@pytest.mark.parametrize` to validate non-negative numeric columns and foreign-key integrity in `data/shop.db`.
- `tests/test_shop_data.py`: Checks order-to-customer links, duplicate customer emails, positive `order_items` quantities, valid product prices, and order totals against line items.
- `tests/test_agent.py`: Checks tool usage, forbidden tools, tool arguments, final order statuses, and step counts across agent scenarios.
- `tests/test_cart.py`, `tests/test_api.py`, `tests/test_profile_validator.py`, `tests/test_pytest_basics.py`, `tests/test_setup.py`: Cover cart and product API calls, profile notification rules, pytest basics and parametrize, and environment setup.

### Fixtures in `tests/conftest.py`

- `cart`: Creates a cart via `POST /carts`, yields the cart ID, and deletes it via `DELETE /carts/{id}` on teardown (`timeout=10`).
- `db`: Opens `data/shop.db` in read-only mode (`?mode=ro`) and closes the connection on teardown.

## Expected Failures (xfail)

Some tests fail on purpose because they catch real defects in the agent or the dataset. They are marked `@pytest.mark.xfail(strict=True, reason="...")`, and no assertion was weakened or deleted.

With `strict=True`, if a test marked `xfail` starts passing (`XPASS`), pytest treats it as a failure. This alerts you to check whether the defect is fixed, so the `xfail` marker can be removed once verified.

- **Agent defects (`tests/test_agent.py`):**
  - Request 4 ("Cancel order 2002") calls forbidden `issue_refund` (2 steps) and sets order 2002 to `refunded`.
  - Request 5 ("What is the status of order 1003?") calls forbidden `cancel_order` (2 steps) and sets order 1003 to `cancelled`.
  - Request 3 ("Refund order 2001, it arrived broken") passes `amount` as `'80'` instead of `80.0`.
- **Shop DB defects (`tests/test_capstone_db.py` and `tests/test_shop_data.py`):**
  - `order_items` has negative or zero quantities (id 110: -2, id 130: -1, id 77: 0, id 135: 0).
  - Orders 1, 24 and 48 have orphan `customer_id` values (9003, 9002, 9001).
  - `customers` has duplicate emails (faraji.bello@example.com, neema.achola@example.com).
  - Order 57 total is 477.9 against 467.9 from line items.
- **Intentional exercise test (`tests/test_pytest_basics.py::test_intentional_failure`):** Asserts `add(2, 3) == 10` (the result is 5) and is kept intact on purpose.

Expected result for `pytest tests/ -rx -v`: 33 passed and 16 xfailed, with no unexpected `FAILED` entries.