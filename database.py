import sqlite3

# Connect to SQLite database
conn = sqlite3.connect("sales.db")

# Create cursor
cursor = conn.cursor()

# =========================
# CREATE TABLES
# =========================

# Customers table
cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    customer_id INTEGER PRIMARY KEY,
    customer_name TEXT,
    city TEXT
)
""")

# Products table
cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    product_id INTEGER PRIMARY KEY,
    product_name TEXT,
    category TEXT,
    price REAL
)
""")

# Orders table
cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    order_date TEXT,

    FOREIGN KEY(customer_id) REFERENCES customers(customer_id),
    FOREIGN KEY(product_id) REFERENCES products(product_id)
)
""")

# =========================
# INSERT SAMPLE DATA
# =========================

# Clear old data
cursor.execute("DELETE FROM customers")
cursor.execute("DELETE FROM products")
cursor.execute("DELETE FROM orders")

# Customers data
customers_data = [
    (1, "Riya Sharma", "Delhi"),
    (2, "Amit Verma", "Mumbai"),
    (3, "Sneha Reddy", "Hyderabad"),
    (4, "Rahul Mehta", "Bangalore"),
    (5, "Priya Singh", "Pune"),
    (6, "Arjun Patel", "Ahmedabad"),
    (7, "Neha Kapoor", "Chennai"),
    (8, "Vikram Rao", "Kolkata"),
    (9, "Anjali Gupta", "Jaipur"),
    (10, "Karan Malhotra", "Lucknow")
]

cursor.executemany("""
INSERT INTO customers VALUES (?, ?, ?)
""", customers_data)

# Products data
products_data = [
    (1, "Laptop", "Electronics", 75000),
    (2, "Smartphone", "Electronics", 45000),
    (3, "Headphones", "Accessories", 3000),
    (4, "Office Chair", "Furniture", 12000),
    (5, "Desk Lamp", "Furniture", 2500),
    (6, "Running Shoes", "Fashion", 4000),
    (7, "Backpack", "Fashion", 2000),
    (8, "Smart Watch", "Electronics", 15000),
    (9, "Water Bottle", "Lifestyle", 800),
    (10, "Notebook", "Stationery", 200)
]

cursor.executemany("""
INSERT INTO products VALUES (?, ?, ?, ?)
""", products_data)

# Orders data
orders_data = [
    (1, 1, 1, 1, "2025-01-05"),
    (2, 2, 2, 2, "2025-01-10"),
    (3, 3, 3, 3, "2025-01-15"),
    (4, 4, 4, 1, "2025-01-18"),
    (5, 5, 5, 2, "2025-01-20"),
    (6, 6, 6, 1, "2025-01-22"),
    (7, 7, 7, 4, "2025-01-25"),
    (8, 8, 8, 1, "2025-02-01"),
    (9, 9, 9, 5, "2025-02-03"),
    (10, 10, 10, 10, "2025-02-05"),
    (11, 1, 2, 1, "2025-02-08"),
    (12, 2, 3, 2, "2025-02-10"),
    (13, 3, 4, 1, "2025-02-12"),
    (14, 4, 5, 3, "2025-02-15"),
    (15, 5, 6, 2, "2025-02-18"),
    (16, 6, 7, 1, "2025-02-20"),
    (17, 7, 8, 2, "2025-02-22"),
    (18, 8, 9, 6, "2025-02-25"),
    (19, 9, 1, 1, "2025-03-01"),
    (20, 10, 2, 1, "2025-03-03")
]

cursor.executemany("""
INSERT INTO orders VALUES (?, ?, ?, ?, ?)
""", orders_data)

# Save changes
conn.commit()

# Close connection
conn.close()

print("Database and sample data inserted successfully")