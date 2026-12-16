
import sqlite3
import random
from datetime import date, timedelta

# 1. Connect to the database
connection = sqlite3.connect("report.db")

# 2. Create a cursor
cursor = connection.cursor()

# 3. Create the orders table
cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer TEXT,
    product TEXT,
    amount REAL,
    created_at DATE
)
""")

# 4. Delete old records
cursor.execute("DELETE FROM orders")

# 5. Sample customer and product names
customers = [
    "Rahul", "Priya", "Amit", "Sneha",
    "Riya", "Arjun", "Neha", "Karan"
]

products = [
    "Laptop", "Mouse", "Keyboard",
    "Monitor", "Phone", "Headphones"
]

# 6. Generate 200 random orders
orders = []

for i in range(200):

    customer = random.choice(customers)
    product = random.choice(products)

    amount = round(random.uniform(5, 200), 2)

    random_days = random.randint(0, 29)
    order_date = date.today() - timedelta(days=random_days)

    orders.append((
        customer,
        product,
        amount,
        order_date.isoformat()
    ))

# 7. Insert all orders into the database
cursor.executemany("""
INSERT INTO orders (customer, product, amount, created_at)
VALUES (?, ?, ?, ?)
""", orders)

# 8. Save changes
connection.commit()

# 9. Check the number of orders
cursor.execute("SELECT COUNT(*) FROM orders")
total = cursor.fetchone()[0]

print("Database created successfully!")
print("Total orders:", total)

# 10. Close the connection
connection.close()
