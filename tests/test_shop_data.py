import pytest


@pytest.mark.xfail(
    reason="Known data defect: orders 1, 24 and 48 reference nonexistent customers, confirmed by the query and DBeaver.",
    strict=True,
)
def test_every_order_has_a_customer(db):
    rows = db.execute(
        """
        SELECT o.id, o.customer_id
        FROM orders o
        LEFT JOIN customers c ON c.id = o.customer_id
        WHERE c.id IS NULL
        """
    ).fetchall()

    assert rows == []

@pytest.mark.xfail(
    reason="Known data defect: the query found two customer email addresses used by multiple customers.",
    strict=True,
)
def test_no_two_customers_share_an_email(db):
    rows = db.execute(
        """
        SELECT email, COUNT(*)
        FROM customers
        GROUP BY email
        HAVING COUNT(*) > 1
        """
    ).fetchall()

    assert rows == []

@pytest.mark.xfail(
    reason="Known data defect: four order items have a quantity below 1, confirmed by the query.",
    strict=True,
)
def test_every_order_item_has_a_quantity_of_at_least_1(db):
    rows = db.execute("SELECT * FROM order_items WHERE quantity < 1").fetchall()

    assert rows == []


def test_no_product_has_negative_stock(db):
    rows = db.execute("SELECT id, name, stock FROM products WHERE stock < 0").fetchall()

    assert rows == []

@pytest.mark.xfail(
    reason="Known data defect: orders 11 and 36 have no order items, confirmed by the query.",
    strict=True,
)
def test_every_order_has_at_least_one_item(db):
    rows = db.execute(
        """
        SELECT o.id
        FROM orders o
        LEFT JOIN order_items i ON i.order_id = o.id
        WHERE i.id IS NULL
        """
    ).fetchall()

    assert rows == []