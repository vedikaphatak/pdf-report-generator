
import sqlite3

# Connect to our database
connection = sqlite3.connect("report.db")

# Create cursor
cursor = connection.cursor()

# 1. Total number of orders
cursor.execute("""
SELECT COUNT(*) FROM orders
""")
total_orders = cursor.fetchone()[0]

# 2. Total revenue
cursor.execute("""
SELECT SUM(amount) FROM orders
""")
total_revenue = cursor.fetchone()[0]

# 3. Average order value
cursor.execute("""
SELECT AVG(amount) FROM orders
""")
average_order = cursor.fetchone()[0]

# 4. Revenue by product
cursor.execute("""
SELECT product, SUM(amount) AS revenue
FROM orders
GROUP BY product
ORDER BY revenue DESC
""")
product_revenue = cursor.fetchall()

# 5. Daily revenue
cursor.execute("""
SELECT created_at, SUM(amount) AS revenue
FROM orders
GROUP BY created_at
ORDER BY created_at
""")
daily_revenue = cursor.fetchall()

# Display report
print("\n========== SHOP SALES REPORT ==========")

print("Total Orders:", total_orders)
print("Total Revenue:", round(total_revenue, 2))
print("Average Order Value:", round(average_order, 2))

print("\n----- Revenue by Product -----")
for product, revenue in product_revenue:
    print(product, ":", round(revenue, 2))

print("\n----- Daily Revenue -----")
for day, revenue in daily_revenue:
    print(day, ":", round(revenue, 2))

connection.close()
