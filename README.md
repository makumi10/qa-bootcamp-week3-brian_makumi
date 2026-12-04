# QA Bootcamp: Week 3 starter

This is your starting point for Week 3. Create your own copy with **Use this template**, then clone your copy.

## What's in here

| Folder | What it's for |
|---|---|
| `data/` | `shop.db`, a SQLite database for an online hardware shop (customers, products, orders, order_items). |
| `sql/` | Your SQL queries go here. |
| `python_basics/` | Your Python practice scripts go here. |
| `src/` | Code you will test: `chatbot/` (a returns-policy chatbot) and `agent/` (a customer-support agent). Treat both as black boxes: test them through their functions and don't read their code. |
| `tests/` | Your pytest tests. `test_setup.py` checks your environment is ready. |

## You need

Python 3.9 or newer. Check with `python3 --version` (on Windows: `python --version`).

## Set up

Create a virtual environment in the project folder:

```bash
python3 -m venv venv
```

Activate it.

Mac or Linux:

```bash
source venv/bin/activate
```

Windows:

```
venv\Scripts\activate
```

Install the packages:

```bash
pip install -r requirements.txt
```

## Run the tests

```bash
pytest
```

You should see `1 passed`. Because `pytest.ini` puts `src` on the path, your tests can import the code directly:

```python
from chatbot import ask, all_answers
from agent import run_agent
```

## Week 3, Day 12: SQL and Python

- `sql/data-quality.sql` has five queries that find data problems in `shop.db`, one for each rule (orders without customers, shared emails, bad quantities, negative stock and orders without items).
- `python_basics/` has my Python practice files.
- `src/profile_validator.py` is the Python version of my profile validator. It returns whether a user has notifications turned on, and `False` when `settings` or `notifications` is missing.

Run the validator with `python src/profile_validator.py`.

## Week 3, Day 13: pytest

Run all the tests with `pytest` from the project root.

- `tests/test_pytest_basics.py`: code-along practice from the pytest video.
- `tests/test_profile_validator.py`: tests for `is_notified`, one case for each situation, including a missing `settings` and a missing `notifications`.
- `tests/test_profile_validator1.py`: same as `tests/test_profile_validator.py`but for this the code is parameterized.
- `tests/test_api.py`: checks that `GET /products` returns 200 with a total above zero, and that the first product has a name and a price.
- `tests/test_cart.py`: checks that a product can be added to a cart and that a missing quantity is rejected. The `cart` fixture creates a cart and deletes it afterwards.
- `tests/test_shop_data.py`: checks the shop database against five data rules. Four of these fail on purpose (see the pull request).
- `tests/conftest.py`: the shared `cart` and `db` fixtures.

## Week 3, Day 14: AI evaluation

- `tests/test_agent.py` contains regression tests for the mock support agent.
- `experiments/test_chatbot_rules.py` contains today's chatbot rule-check experiment.

Run the regression tests with `pytest` and today's experiments with `pytest experiments/`.

## Week 3 Day 15: Week 3 Capstone

## Running the tests

Run the regression tests from the project root:

```bash
pytest
```

To see why tests are marked as expected failures, run:

```bash
pytest -rx
```

The regression suite covers:

- `tests/test_agent.py` checks the support agent’s tool calls, arguments, resulting order statuses, and number of steps.
- `tests/test_api.py` checks the products API endpoint.
- `tests/test_capstone_agent.py` checks the capstone agent cases’ permitted actions and resulting order states.
- `tests/test_capstone_api.py` checks adding a product with a quantity to a cart and rejecting an add request without a quantity.
- `tests/test_cart.py` checks cart operations, including the missing-quantity case.
- `tests/test_main.py` and `tests/test_setup.py` check the application and its setup.
- `tests/test_profile_validator.py` and `tests/test_profile_validator_1.py` check the profile validator.
- `tests/test_shop_data.py` checks data-integrity rules in the shop database.

## Expected failures

The expected failures document known defects; they are not ordinary test failures.

In `tests/test_agent.py`, the support agent makes incorrect tool calls when asked to cancel delivered order `2002` or check the status of order `1003`. When asked to refund order `2001`, it sends the refund amount as text (`"80"`) instead of a number. The affected checks also verify the resulting order statuses and whether the agent takes more steps than accepted.

In `tests/test_capstone_agent.py`, the delivered-order `2002` case is expected to fail because the agent issues a refund and changes the order status to `refunded` instead of cancelling the order.

Four checks in `tests/test_shop_data.py` are expected to fail because the database contains orders with nonexistent customers, duplicate customer email addresses, quantities below 1, and orders without items.

These known-defect tests use `strict=True`. If a marked test starts passing, pytest reports it as a failure so the marker can be reviewed and removed if the defect has been fixed.

## Chatbot evaluation experiments

The chatbot evaluation experiments are separate from the regression suite. Run them from the project root with:

```bash
pytest experiments/
```