"""
E-commerce Sample Data Generator
---------------------------------
Generates 4 related CSV files simulating a simple e-commerce system:
  - customers.csv
  - products.csv
  - orders.csv
  - order_items.csv

Usage:
    python generate_ecommerce_data.py

Output CSVs are written to the current directory.
Tune NUM_CUSTOMERS / NUM_PRODUCTS / NUM_ORDERS below to scale the dataset.
"""

import csv
import random
from datetime import datetime, timedelta
from faker import Faker

fake = Faker()
Faker.seed(42)
random.seed(42)

# ---- Config ----
NUM_CUSTOMERS = 200
NUM_PRODUCTS = 50
NUM_ORDERS = 1000
START_DATE = datetime(2024, 1, 1)
END_DATE = datetime(2026, 7, 16)

CATEGORIES = ["Electronics", "Home & Kitchen", "Apparel", "Books", "Sports", "Beauty", "Toys"]
ORDER_STATUSES = ["Completed", "Shipped", "Pending", "Cancelled", "Returned"]
PAYMENT_METHODS = ["Credit Card", "Debit Card", "UPI", "PayPal", "Net Banking"]


def random_date(start, end):
    delta = end - start
    random_days = random.randint(0, delta.days)
    return start + timedelta(days=random_days)


def generate_customers(n):
    customers = []
    for i in range(1, n + 1):
        created = random_date(START_DATE, END_DATE)
        customers.append({
            "customer_id": i,
            "first_name": fake.first_name(),
            "last_name": fake.last_name(),
            "email": fake.unique.email(),
            "phone": fake.phone_number(),
            "city": fake.city(),
            "state": fake.state(),
            "country": fake.country(),
            "signup_date": created.strftime("%Y-%m-%d"),
        })
    return customers


def generate_products(n):
    products = []
    for i in range(1, n + 1):
        category = random.choice(CATEGORIES)
        products.append({
            "product_id": i,
            "product_name": fake.unique.catch_phrase(),
            "category": category,
            "unit_price": round(random.uniform(5, 500), 2),
            "stock_quantity": random.randint(0, 1000),
        })
    return products


def generate_orders_and_items(num_orders, num_customers, products):
    orders = []
    order_items = []
    item_id = 1

    for order_id in range(1, num_orders + 1):
        customer_id = random.randint(1, num_customers)
        order_date = random_date(START_DATE, END_DATE)
        status = random.choices(
            ORDER_STATUSES, weights=[55, 20, 10, 8, 7], k=1
        )[0]
        payment_method = random.choice(PAYMENT_METHODS)

        num_items = random.randint(1, 5)
        chosen_products = random.sample(products, num_items)
        order_total = 0.0

        for p in chosen_products:
            qty = random.randint(1, 4)
            line_total = round(qty * p["unit_price"], 2)
            order_total += line_total
            order_items.append({
                "order_item_id": item_id,
                "order_id": order_id,
                "product_id": p["product_id"],
                "quantity": qty,
                "unit_price": p["unit_price"],
                "line_total": line_total,
            })
            item_id += 1

        # simulate incremental "last modified" timestamp for Fabric watermark practice
        modified_date = order_date + timedelta(days=random.randint(0, 5))

        orders.append({
            "order_id": order_id,
            "customer_id": customer_id,
            "order_date": order_date.strftime("%Y-%m-%d"),
            "modified_date": modified_date.strftime("%Y-%m-%d"),
            "status": status,
            "payment_method": payment_method,
            "order_total": round(order_total, 2),
        })

    return orders, order_items


def write_csv(filename, rows):
    if not rows:
        return
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} rows -> {filename}")


if __name__ == "__main__":
    customers = generate_customers(NUM_CUSTOMERS)
    products = generate_products(NUM_PRODUCTS)
    orders, order_items = generate_orders_and_items(NUM_ORDERS, NUM_CUSTOMERS, products)

    write_csv("customers.csv", customers)
    write_csv("products.csv", products)
    write_csv("orders.csv", orders)
    write_csv("order_items.csv", order_items)

    print("\nDone. 4 CSV files generated: customers.csv, products.csv, orders.csv, order_items.csv")
