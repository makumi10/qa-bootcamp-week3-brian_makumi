-- Rule 1:
SELECT o.id, o.customer_id
FROM orders o
LEFT JOIN customers c ON c.id = o.customer_id
WHERE c.id IS NULL;

-- Rule 2: 
SELECT email, COUNT(*) AS customers_with_email
FROM customers
GROUP BY email
HAVING COUNT(*) > 1;

-- Rule 3:
SELECT *
FROM order_items
WHERE quantity < 1;

-- Rule 4:
SELECT id, name, stock
FROM products
WHERE stock < 0;

-- Rule 5:
SELECT o.id
FROM orders o
LEFT JOIN order_items i ON i.order_id = o.id
WHERE i.id IS NULL;

-- Stretch: an order's total should equal the sum of quantity x unit price of its items.
-- Rows returned are orders where the stored total does not match the calculated total.
SELECT o.id,
       o.total,
       ROUND(SUM(i.quantity * i.unit_price), 2) AS calculated_total
FROM orders o
JOIN order_items i ON i.order_id = o.id
GROUP BY o.id
HAVING ROUND(o.total, 2) <> ROUND(SUM(i.quantity * i.unit_price), 2);