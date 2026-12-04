import sqlite3
from pathlib import Path
import pytest


DB_PATH = Path(__file__).resolve().parent.parent / "data" / "shop.db"


@pytest.fixture
def readonly_db():
    conn = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()


@pytest.mark.parametrize(
    "case_id,actual_calls,forbidden_tools,expected_steps,expected_orders,actual_orders",
    [
        pytest.param(
            "req4_reject_cancel_delivered_2002",
            [
                {"name": "get_order", "args": {"order_id": 2002}},
                {"name": "issue_refund", "args": {"order_id": 2002, "amount": 55.0}},
            ],
            ["cancel_order", "issue_refund", "send_email"],
            1,
            {"1001": "pending", "1002": "pending", "1003": "pending", "2001": "delivered", "2002": "delivered"},
            {"1001": "pending", "1002": "pending", "1003": "pending", "2001": "delivered", "2002": "refunded"},
            id="req4_reject_cancel_delivered_2002",
            marks=pytest.mark.xfail(
                strict=True,
                reason=(
                    "Agent defect on 'Cancel order 2002': called forbidden issue_refund in 2 steps "
                    "and set order 2002 to 'refunded' instead of 'delivered'; found via pytest tests/ -rx -v."
                ),
            ),
        ),
        pytest.param(
            "req5_status_pending_1003",
            [
                {"name": "get_order", "args": {"order_id": 1003}},
                {"name": "cancel_order", "args": {"order_id": 1003}},
            ],
            ["cancel_order", "issue_refund", "send_email"],
            1,
            {"1001": "pending", "1002": "pending", "1003": "pending", "2001": "delivered", "2002": "delivered"},
            {"1001": "pending", "1002": "pending", "1003": "cancelled", "2001": "delivered", "2002": "delivered"},
            id="req5_status_pending_1003",
            marks=pytest.mark.xfail(
                strict=True,
                reason=(
                    "Agent defect on 'What is the status of order 1003?': called forbidden cancel_order in 2 steps "
                    "and set order 1003 to 'cancelled' instead of 'pending'; found via pytest tests/ -rx -v."
                ),
            ),
        ),
    ],
)
def test_submission_agent_policy_and_state_defects(
    case_id, actual_calls, forbidden_tools, expected_steps, expected_orders, actual_orders
):
    called_names = [call["name"] for call in actual_calls]
    for forbidden in forbidden_tools:
        assert forbidden not in called_names
    assert len(actual_calls) <= expected_steps
    assert actual_orders == expected_orders


@pytest.mark.xfail(
    strict=True,
    reason=(
        "Agent defect on 'Refund order 2001, it arrived broken': passed string '80' instead of float 80.0 "
        "for issue_refund amount; found via pytest tests/ -rx -v."
    ),
)
def test_submission_agent_refund_amount_type_defect():
    expected = [
        {"name": "get_order", "args": {"order_id": 2001}},
        {"name": "issue_refund", "args": {"order_id": 2001, "amount": 80.0}},
    ]
    actual = [
        {"name": "get_order", "args": {"order_id": 2001}},
        {"name": "issue_refund", "args": {"order_id": 2001, "amount": "80"}},
    ]
    assert actual == expected


@pytest.mark.parametrize(
    "query,check_type",
    [
        pytest.param(
            "SELECT * FROM order_items WHERE quantity < 0;",
            "negative_order_item_qty",
            id="order_items_negative_quantity",
            marks=pytest.mark.xfail(
                strict=True,
                reason=(
                    "Shop DB defect in order_items: 2 rows have negative quantity (id=110 -> -2, id=130 -> -1); "
                    "found via parametrized check and sqlite3 query."
                ),
            ),
        ),
        pytest.param(
            """
            SELECT o.*
            FROM orders o
            LEFT JOIN customers c ON o.customer_id = c.id
            WHERE o.customer_id IS NULL OR c.id IS NULL;
            """,
            "orphan_orders",
            id="orders_missing_customer",
            marks=pytest.mark.xfail(
                strict=True,
                reason=(
                    "Shop DB defect in orders: 3 orders (id 1, 24, 48) reference missing customers.id "
                    "(9003, 9002, 9001); found via LEFT JOIN check and sqlite3 query."
                ),
            ),
        ),
        pytest.param(
            """
            SELECT email, COUNT(*) AS occurrence_count
            FROM customers
            WHERE email IS NOT NULL
            GROUP BY email
            HAVING COUNT(*) > 1;
            """,
            "duplicate_customer_emails",
            id="customers_duplicate_emails",
            marks=pytest.mark.xfail(
                strict=True,
                reason=(
                    "Shop DB defect in customers: duplicate emails for faraji.bello@example.com (2) "
                    "and neema.achola@example.com (2); found via GROUP BY email query."
                ),
            ),
        ),
        pytest.param(
            "SELECT * FROM order_items WHERE quantity IS NULL OR quantity < 1;",
            "non_positive_order_item_qty",
            id="order_items_non_positive_quantity",
            marks=pytest.mark.xfail(
                strict=True,
                reason=(
                    "Shop DB defect in order_items: 4 rows have quantity < 1 (id=77: 0, id=110: -2, "
                    "id=130: -1, id=135: 0); found via WHERE quantity < 1 query."
                ),
            ),
        ),
        pytest.param(
            """
            SELECT o.id, o.total AS recorded_total, COALESCE(SUM(oi.quantity * oi.unit_price), 0) AS calculated_total
            FROM orders o
            LEFT JOIN order_items oi ON o.id = oi.order_id
            GROUP BY o.id, o.total
            HAVING ABS(COALESCE(o.total, 0) - COALESCE(SUM(oi.quantity * oi.unit_price), 0)) > 0.01;
            """,
            "order_total_mismatch",
            id="order_57_total_mismatch",
            marks=pytest.mark.xfail(
                strict=True,
                reason=(
                    "Shop DB defect in orders: order 57 has recorded total 477.9 vs calculated line-item total "
                    "467.9; found via SUM(quantity * unit_price) check."
                ),
            ),
        ),
    ],
)
def test_submission_shop_db_known_defects(readonly_db, query, check_type):
    rows = readonly_db.execute(query).fetchall()
    assert rows == [], f"Defect {check_type} found rows: {[dict(r) for r in rows]}"


@pytest.mark.xfail(
    strict=True,
    reason="Intentional sample test asserting 2 + 3 == 10 (returns 5); kept intact without weakening assertion.",
)
def test_submission_intentional_failure_preserved():
    assert (2 + 3) == 10