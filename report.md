# TASK 7 — Basic Sales Summary Report

**Objective:** Use SQL inside Python to pull simple sales info and display it with prints and a bar chart.

## SQL Used

```sql
SELECT
  product,
  SUM(quantity) AS total_qty,
  ROUND(SUM(quantity * price), 2) AS revenue
FROM sales
GROUP BY product
ORDER BY revenue DESC;
```

## Results — Per Product

```
 product  total_qty  revenue
 Stapler         46   231.83
Notebook         78   191.19
  Folder         86    84.54
  Marker         45    54.97
     Pen         39    30.85
```

## Results — Overall Totals

```
 total_qty_all  total_revenue
           294         593.38
```

## Visualization

![Revenue by Product](../screenshots/sales_chart.png)

## Interview Questions (Suggested Answers)

- **How did you connect Python to a database?** Using `sqlite3.connect('dataset/sales_data.db')`.

- **What SQL query did you run?** Grouped by `product` to compute `SUM(quantity)` and `SUM(quantity*price)`.

- **What does GROUP BY do?** Aggregates rows sharing the same values in specified columns (here, per product).

- **How did you calculate revenue?** `SUM(quantity * price)` in SQL.

- **How did you visualize the result?** Matplotlib bar chart of revenue by product.

- **What does pandas do in your code?** Loads SQL result into a DataFrame and facilitates CSV/printing.

- **Benefit of using SQL inside Python?** Combines database power with Python’s analysis/plotting ecosystem.
