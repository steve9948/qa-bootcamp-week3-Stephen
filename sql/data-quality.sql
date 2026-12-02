-- Rule 1: Every order belongs to a customer that exists.
SELECT o.*
FROM orders o
LEFT JOIN customers c ON o.customer_id = c.id
WHERE o.customer_id IS NULL OR c.id IS NULL;

-- Rule 2: No two customers share an email address.
SELECT email, COUNT(*) AS occurrence_count
FROM customers
WHERE email IS NOT NULL
GROUP BY email
HAVING COUNT(*) > 1;

-- Rule 3: Every order item has a quantity of at least 1.
SELECT *
FROM order_items
WHERE quantity IS NULL OR quantity < 1;

-- Rule 4: No product has negative stock.
SELECT *
FROM products
WHERE stock < 0;

