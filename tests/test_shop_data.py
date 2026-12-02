def test_every_order_has_a_customer(db):
    query = """
        SELECT o.*
        FROM orders o
        LEFT JOIN customers c ON o.customer_id = c.id
        WHERE o.customer_id IS NULL OR c.id IS NULL;
    """
    rows = db.execute(query).fetchall()
    assert rows == [], f"Found {len(rows)} orphaned orders: {[dict(r) for r in rows]}"


def test_no_duplicate_customer_emails(db):
    query = """
        SELECT email, COUNT(*) AS occurrence_count
        FROM customers
        WHERE email IS NOT NULL
        GROUP BY email
        HAVING COUNT(*) > 1;
    """
    rows = db.execute(query).fetchall()
    assert rows == [], f"Found duplicate customer emails: {[dict(r) for r in rows]}"


# Optional checks for Rules 3–5
def test_order_items_have_positive_quantity(db):
    query = """
        SELECT *
        FROM order_items
        WHERE quantity IS NULL OR quantity < 1;
    """
    rows = db.execute(query).fetchall()
    assert rows == [], f"Found invalid order_items quantities: {[dict(r) for r in rows]}"


def test_products_have_valid_price(db):
    query = """
        SELECT *
        FROM products
        WHERE price IS NULL OR price <= 0;
    """
    rows = db.execute(query).fetchall()
    assert rows == [], f"Found invalid product prices: {[dict(r) for r in rows]}"


def test_order_totals_match_line_items(db):
    query = """
        SELECT o.id, o.total AS recorded_total, COALESCE(SUM(oi.quantity * oi.unit_price), 0) AS calculated_total
        FROM orders o
        LEFT JOIN order_items oi ON o.id = oi.order_id
        GROUP BY o.id, o.total
        HAVING ABS(COALESCE(o.total, 0) - COALESCE(SUM(oi.quantity * oi.unit_price), 0)) > 0.01;
    """
    rows = db.execute(query).fetchall()
    assert rows == [], f"Found order total mismatches: {[dict(r) for r in rows]}"