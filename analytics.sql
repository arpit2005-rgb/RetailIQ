SELECT region, SUM(sales) AS revenue, SUM(profit) AS profit FROM sales GROUP BY region;
SELECT month, SUM(sales) AS revenue FROM sales GROUP BY month ORDER BY month;
WITH totals AS (SELECT category, SUM(sales) AS revenue FROM sales GROUP BY category)
SELECT category, revenue, DENSE_RANK() OVER (ORDER BY revenue DESC) AS revenue_rank FROM totals;
WITH monthly AS (SELECT month, SUM(sales) AS revenue FROM sales GROUP BY month)
SELECT month, revenue, LAG(revenue) OVER (ORDER BY month) AS previous_month FROM monthly;
