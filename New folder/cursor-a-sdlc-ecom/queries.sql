-- Query 1: JOIN QUERY
-- Return: client info, transaction info, product info, segment_name, 
-- quantity, unit_price, line_total, transaction_total
SELECT 
    c.client_id,
    c.first_name,
    c.last_name,
    c.email,
    t.transaction_id,
    t.transaction_date,
    t.payment_method,
    t.status,
    t.transaction_total,
    p.product_id,
    p.sku,
    p.name AS product_name,
    s.segment_name,
    td.quantity,
    td.unit_price,
    td.line_total
FROM 
    client_directory c
    INNER JOIN transaction_log t ON c.client_id = t.client_id
    INNER JOIN transaction_details td ON t.transaction_id = td.transaction_id
    INNER JOIN product_master p ON td.product_id = p.product_id
    INNER JOIN segment_taxonomy s ON p.segment_id = s.segment_id
ORDER BY 
    t.transaction_date, t.transaction_id;

-- Query 2: REVENUE PER CLIENT
-- Return: client_id, first_name, last_name, email, total_revenue
-- (Only for completed transactions)
SELECT 
    c.client_id,
    c.first_name,
    c.last_name,
    c.email,
    SUM(t.transaction_total) AS total_revenue
FROM 
    client_directory c
    INNER JOIN transaction_log t ON c.client_id = t.client_id
WHERE 
    t.status = 'completed'
GROUP BY 
    c.client_id,
    c.first_name,
    c.last_name,
    c.email
ORDER BY 
    total_revenue DESC;

