import pytest


@pytest.mark.parametrize(
    "table,column",
    [
        ("products", "price"),
        ("products", "stock"),
        ("order_items", "quantity"),
        ("order_items", "unit_price"),
        ("orders", "total"),
    ],
)
def test_capstone_db_non_negative_numeric_values(db, table, column):
    """Domain rule: monetary amounts, stock levels, and item quantities must not be negative."""
    row = db.execute(
        f"SELECT COUNT(*) AS cnt FROM {table} WHERE {column} < 0"
    ).fetchone()
    assert row["cnt"] == 0, (
        f"Found {row['cnt']} negative row(s) in {table}.{column}"
    )


@pytest.mark.parametrize(
    "child_table,child_col,parent_table,parent_col",
    [
        ("order_items", "order_id", "orders", "id"),
        ("order_items", "product_id", "products", "id"),
        ("orders", "customer_id", "customers", "id"),
    ],
)
def test_capstone_db_foreign_key_integrity(
    db, child_table, child_col, parent_table, parent_col
):
    """Referential rule: every foreign key value must match an existing parent primary key."""
    row = db.execute(
        f"""
        SELECT COUNT(*) AS cnt
        FROM {child_table} c
        LEFT JOIN {parent_table} p ON c.{child_col} = p.{parent_col}
        WHERE p.{parent_col} IS NULL
        """
    ).fetchone()
    assert row["cnt"] == 0, (
        f"Found {row['cnt']} orphan reference(s) in {child_table}.{child_col} -> {parent_table}.{parent_col}"
    )