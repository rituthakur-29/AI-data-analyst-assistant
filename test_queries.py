import sqlite3
import pandas as pd

# Connect to database
conn = sqlite3.connect("sales.db")

# =========================
# QUERY 1
# =========================

query_1 = """
SELECT * FROM customers
"""

df1 = pd.read_sql_query(query_1, conn)

print("CUSTOMERS TABLE")
print(df1)

print("\n")


# =========================
# QUERY 2
# =========================

query_2 = """
SELECT 
    p.product_name,
    SUM(o.quantity) AS total_quantity
FROM orders o
JOIN products p
ON o.product_id = p.product_id
GROUP BY p.product_name
ORDER BY total_quantity DESC
"""

df2 = pd.read_sql_query(query_2, conn)

print("TOP SELLING PRODUCTS")
print(df2)

print("\n")


# =========================
# QUERY 3
# =========================

query_3 = """
SELECT 
    p.category,
    SUM(o.quantity * p.price) AS total_sales
FROM orders o
JOIN products p
ON o.product_id = p.product_id
GROUP BY p.category
ORDER BY total_sales DESC
"""

df3 = pd.read_sql_query(query_3, conn)

print("TOTAL SALES BY CATEGORY")
print(df3)

print("\n")


# Close connection ONLY ONCE
conn.close()