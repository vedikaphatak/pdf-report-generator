
import sqlite3
from pathlib import Path
from datetime import date
from playwright.sync_api import sync_playwright

# 1. Connect to the database
connection = sqlite3.connect("report.db")
cursor = connection.cursor()

# 2. Get total orders
cursor.execute("SELECT COUNT(*) FROM orders")
total_orders = cursor.fetchone()[0]

# 3. Get total revenue
cursor.execute("SELECT SUM(amount) FROM orders")
total_revenue = cursor.fetchone()[0] or 0

# 4. Get average order value
cursor.execute("SELECT AVG(amount) FROM orders")
average_order = cursor.fetchone()[0] or 0

# 5. Get product-wise revenue
cursor.execute("""
SELECT product, SUM(amount)
FROM orders
GROUP BY product
ORDER BY SUM(amount) DESC
""")
products = cursor.fetchall()

# 6. Get daily revenue
cursor.execute("""
SELECT created_at, SUM(amount)
FROM orders
GROUP BY created_at
ORDER BY created_at
""")
daily_sales = cursor.fetchall()

connection.close()

# 7. Create HTML table rows
product_rows = ""

for product, revenue in products:
    product_rows += f"""
    <tr>
        <td>{product}</td>
        <td>₹{revenue:.2f}</td>
    </tr>
    """

daily_rows = ""

for day, revenue in daily_sales:
    daily_rows += f"""
    <tr>
        <td>{day}</td>
        <td>₹{revenue:.2f}</td>
    </tr>
    """

# 8. Create the HTML report
html = f"""
<html>
<head>
<style>
    body {{
        font-family: Arial, sans-serif;
        padding: 35px;
        color: #263238;
    }}

    h1 {{
        color: #234E70;
        text-align: center;
    }}

    .date {{
        text-align: center;
        color: gray;
    }}

    .summary {{
        display: flex;
        gap: 15px;
        margin: 30px 0;
    }}

    .card {{
        flex: 1;
        background: #EAF2F8;
        padding: 15px;
        text-align: center;
        border-radius: 8px;
    }}

    .card h2 {{
        color: #234E70;
    }}

    table {{
        width: 100%;
        border-collapse: collapse;
        margin-bottom: 30px;
    }}

    th, td {{
        border: 1px solid #ddd;
        padding: 10px;
        text-align: left;
    }}

    th {{
        background: #234E70;
        color: white;
    }}

    tr:nth-child(even) {{
        background: #f2f2f2;
    }}

    h3 {{
        color: #234E70;
    }}
</style>
</head>

<body>

<h1>SHOP SALES REPORT</h1>
<p class="date">Generated on: {date.today()}</p>

<div class="summary">

    <div class="card">
        <h3>Total Orders</h3>
        <h2>{total_orders}</h2>
    </div>

    <div class="card">
        <h3>Total Revenue</h3>
        <h2>₹{total_revenue:.2f}</h2>
    </div>

    <div class="card">
        <h3>Average Order</h3>
        <h2>₹{average_order:.2f}</h2>
    </div>

</div>

<h3>Revenue by Product</h3>

<table>
<tr>
    <th>Product</th>
    <th>Total Revenue</th>
</tr>
{product_rows}
</table>

<h3>Daily Revenue</h3>

<table>
<tr>
    <th>Date</th>
    <th>Revenue</th>
</tr>
{daily_rows}
</table>

</body>
</html>
"""

# 9. Create reports folder
Path("reports").mkdir(exist_ok=True)

# 10. Generate PDF using Chromium
pdf_path = Path("reports/sales_report.pdf").resolve()

with sync_playwright() as playwright:

    browser = playwright.chromium.launch(headless=True)

    page = browser.new_page()

    page.set_content(html, wait_until="load")

    page.pdf(
        path=str(pdf_path),
        format="A4",
        print_background=True
    )

    browser.close()

print("PDF generated successfully!")
print("PDF location:", pdf_path)
