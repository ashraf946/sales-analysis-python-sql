import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(BASE_DIR, "..", "database", "sales.db")

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Insert customers
cursor.executemany(
    "INSERT INTO customers VALUES (?, ?, ?, ?)",
    [
        (1, "Ashraf", "ashraf@gmail.com", "Hyderabad"),
        (2, "Rahul", "rahul@gmail.com", "Delhi"),
        (3, "Sneha", "sneha@gmail.com", "Bangalore"),
        (4, "Amit", "amit@gmail.com", "Mumbai")
    ]
)

# Insert products
cursor.executemany(
    "INSERT INTO products VALUES (?, ?, ?, ?)",
    [
        (1, "Laptop", 55000, "Electronics"),
        (2, "Smartphone", 25000, "Electronics"),
        (3, "Headphones", 2000, "Accessories"),
        (4, "Keyboard", 1500, "Accessories")
    ]
)

# Insert orders
cursor.executemany(
    "INSERT INTO orders VALUES (?, ?, ?)",
    [
        (1, 1, "2025-01-10"),
        (2, 2, "2025-01-15"),
        (3, 1, "2025-02-01"),
        (4, 3, "2025-02-10")
    ]
)

# Insert order items
cursor.executemany(
    "INSERT INTO order_items VALUES (?, ?, ?, ?)",
    [
        (1, 1, 1, 1),
        (2, 2, 2, 1),
        (3, 3, 3, 2),
        (4, 4, 4, 1)
    ]
)

# Insert payments
cursor.executemany(
    "INSERT INTO payments VALUES (?, ?, ?, ?)",
    [
        (1, 1, 55000, "Card"),
        (2, 2, 25000, "UPI"),
        (3, 3, 4000, "Cash"),
        (4, 4, 1500, "UPI")
    ]
)

conn.commit()
conn.close()

print("✅ Sample data inserted successfully")
