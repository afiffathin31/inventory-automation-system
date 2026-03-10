import random
import psycopg2
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()

# DATABASE CONNECTION
conn = psycopg2.connect(
    host="localhost",
    database="inventory_system",
    user="inventory_user",
    password="password123"
)

cursor = conn.cursor()

# ---------------------------
# CREATE WAREHOUSES
# ---------------------------

warehouses = [
    ("WH1","Main Warehouse"),
    ("WH2","Secondary Warehouse")
]

# CLEAR TABLES (correct order)

cursor.execute("DELETE FROM transactions")
cursor.execute("DELETE FROM sku_master")
cursor.execute("DELETE FROM warehouse")

warehouse_ids = []

for code,name in warehouses:
    cursor.execute(
        "INSERT INTO warehouse (code,name) VALUES (%s,%s) RETURNING id",
        (code,name)
    )
    warehouse_id = cursor.fetchone()[0]
    warehouse_ids.append(warehouse_id)
# ---------------------------
# CREATE SKU
# ---------------------------

cursor.execute("DELETE FROM sku_master")

skus = []

for i in range(1,11):

    sku = f"SKU{i:03}"
    skus.append(sku)

    cursor.execute(
        """
        INSERT INTO sku_master
        (sku,name,category,uom,safety_stock,lead_time_days)
        VALUES (%s,%s,%s,%s,%s,%s)
        """,
        (
            sku,
            fake.word().capitalize(),
            "General",
            "pcs",
            random.randint(10,50),
            random.randint(3,14)
        )
    )

# ---------------------------
# GENERATE TRANSACTIONS
# ---------------------------

cursor.execute("DELETE FROM transactions")

for _ in range(1000):

    sku = random.choice(skus)
    warehouse_id = random.choice(warehouse_ids)

    tx_type = random.choice(["IN","OUT"])

    qty = random.randint(1,50)

    date = fake.date_time_between(
        start_date="-60d",
        end_date="now"
    )

    cursor.execute(
        """
        INSERT INTO transactions
        (date,sku,warehouse_id,type,qty)
        VALUES (%s,%s,%s,%s,%s)
        """,
        (date,sku,warehouse_id,tx_type,qty)
    )

conn.commit()

print("✅ Data generation complete")

cursor.close()
conn.close()