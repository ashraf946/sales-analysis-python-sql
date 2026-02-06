import os
import sqlite3
import pandas as pd

# Database path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(BASE_DIR, "..", "database", "sales.db")

# Connect to database
conn = sqlite3.connect(db_path)

# SQL Query: Total spending by each customer
query = """
SELECT 
    c.name AS customer_name,
    SUM(p.amount) AS total_spent
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
JOIN payments p ON o.order_id = p.order_id
GROUP BY c.name
ORDER BY total_spent DESC;
"""

# Read SQL result into DataFrame
df = pd.read_sql(query, conn)

conn.close()

print(df)


import matplotlib.pyplot as plt

# Reconnect to database
conn = sqlite3.connect(db_path)

monthly_query = """
SELECT 
    strftime('%Y-%m', o.order_date) AS month,
    SUM(p.amount) AS total_sales
FROM orders o
JOIN payments p ON o.order_id = p.order_id
GROUP BY month
ORDER BY month;
"""

monthly_df = pd.read_sql(monthly_query, conn)
conn.close()

print("\nMonthly Sales Trend:")
print(monthly_df)

# Plot
plt.figure()
plt.plot(monthly_df["month"], monthly_df["total_sales"], marker='o')
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.title("Monthly Sales Trend")
plt.show()

# ---------- Top Selling Products ----------
conn = sqlite3.connect(db_path)

top_products_query = """
SELECT 
    pr.product_name,
    SUM(oi.quantity) AS total_quantity_sold
FROM order_items oi
JOIN products pr ON oi.product_id = pr.product_id
GROUP BY pr.product_name
ORDER BY total_quantity_sold DESC;
"""

top_products_df = pd.read_sql(top_products_query, conn)
conn.close()

print("\nTop Selling Products:")
print(top_products_df)

# Bar chart
plt.figure()
plt.bar(top_products_df["product_name"], top_products_df["total_quantity_sold"])
plt.xlabel("Product")
plt.ylabel("Quantity Sold")
plt.title("Top Selling Products")
plt.show()

# ---------- Category-wise Revenue ----------
conn = sqlite3.connect(db_path)

category_query = """
SELECT 
    pr.category,
    SUM(p.amount) AS total_revenue
FROM payments p
JOIN orders o ON p.order_id = o.order_id
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products pr ON oi.product_id = pr.product_id
GROUP BY pr.category
ORDER BY total_revenue DESC;
"""

category_df = pd.read_sql(category_query, conn)
conn.close()

print("\nCategory-wise Revenue:")
print(category_df)

# Pie chart
plt.figure()
plt.pie(
    category_df["total_revenue"],
    labels=category_df["category"],
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Category-wise Revenue Distribution")
plt.show()
