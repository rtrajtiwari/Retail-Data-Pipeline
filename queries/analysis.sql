-- Monthly revenue
SELECT strftime('%m', "Order Date") AS month, SUM(Revenue) AS total_revenue
FROM sales
GROUP BY month;

-- Top 5 products
SELECT Product, SUM("Quantity Ordered") AS total_quantity
FROM sales
GROUP BY Product
ORDER BY total_quantity DESC
LIMIT 5;
