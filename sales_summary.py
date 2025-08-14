#!/usr/bin/env python3
# Basic Sales Summary from a tiny SQLite DB
# - Connects to dataset/sales_data.db
# - Runs SQL to compute total quantity and revenue by product
# - Prints results and saves a bar chart to screenshots/sales_chart.png

import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DB = BASE / "dataset" / "sales_data.db"
SCREENSHOTS = BASE / "screenshots"
RESULTS = BASE / "results"
SCREENSHOTS.mkdir(exist_ok=True, parents=True)
RESULTS.mkdir(exist_ok=True, parents=True)

def main():
    conn = sqlite3.connect(str(DB))
    # Query 1
    q1 = """
    SELECT product,
           SUM(quantity) AS total_qty,
           ROUND(SUM(quantity * price), 2) AS revenue
    FROM sales
    GROUP BY product
    ORDER BY revenue DESC;
    """
    df = pd.read_sql_query(q1, conn)
    # Query 2 (overall totals)
    q2 = "SELECT SUM(quantity) AS total_qty_all, ROUND(SUM(quantity * price), 2) AS total_revenue FROM sales;"
    totals = pd.read_sql_query(q2, conn)
    conn.close()

    print("=== Sales Summary by Product ===")
    print(df.to_string(index=False))
    print("\n=== Overall Totals ===")
    print(totals.to_string(index=False))

    # Bar chart
    plt.figure(figsize=(8,5))
    plt.bar(df["product"], df["revenue"])
    plt.title("Revenue by Product")
    plt.xlabel("Product")
    plt.ylabel("Revenue (USD)")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    out = SCREENSHOTS / "sales_chart.png"
    plt.savefig(out)
    print(f"Saved chart to: {out}")

    # Save CSV outputs
    df.to_csv(RESULTS / "summary_by_product.csv", index=False)
    totals.to_csv(RESULTS / "overall_totals.csv", index=False)

if __name__ == "__main__":
    main()
