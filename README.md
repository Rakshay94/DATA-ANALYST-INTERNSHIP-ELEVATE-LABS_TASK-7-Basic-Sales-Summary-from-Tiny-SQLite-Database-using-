# Basic Sales Summary (SQLite + Python)

## 📌 Overview
This project solves **TASK 7: Get Basic Sales Summary from a Tiny SQLite Database using Python**.
It connects to a small SQLite database, runs simple SQL aggregations, prints results, and shows a basic bar chart.

## 📂 Structure
```
Sales_SQLite_Summary/
│── dataset/           # sales_data.db (SQLite database)
│── script/            # sales_summary.py (runnable Python script)
│── notebook/          # Sales_Summary.ipynb (optional notebook)
│── results/           # CSV outputs of the queries
│── screenshots/       # sales_chart.png (bar chart)
│── report/            # report.md / report.pdf (findings & screenshots)
│── README.md          # this file
```

## 🛠 Requirements
- Python 3.x
- pandas, matplotlib (install with `pip install pandas matplotlib`)

## ▶️ Run
```bash
cd Sales_SQLite_Summary
python script/sales_summary.py
```
This prints the summary table and overall totals, and saves `screenshots/sales_chart.png`.

## 🧠 What it does
- Connects to `dataset/sales_data.db`
- SQL 1: per-product totals
- SQL 2: overall totals
- Bar chart: revenue by product

## 📝 Notes
- The DB is already seeded with a handful of rows for quick demo.
- Replace or extend the data by inserting more rows into `sales` table if needed.