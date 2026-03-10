import pandas as pd
from datetime import date
from sqlalchemy import text
from database.db import engine
from services.stock_service import calculate_stock


def run_snapshot():

    df = calculate_stock()
    today = date.today()

    with engine.begin() as conn:

        for _, row in df.iterrows():

            query = text("""
                INSERT INTO stock_snapshot (sku, warehouse_id, qty, snapshot_date)
                VALUES (:sku, :warehouse_id, :qty, :snapshot_date)
                ON CONFLICT (sku, warehouse_id, snapshot_date)
                DO UPDATE SET qty = EXCLUDED.qty
            """)

            conn.execute(query, {
                "sku": row["sku"],
                "warehouse_id": int(row["warehouse_id"]),
                "qty": int(row["stock"]),
                "snapshot_date": today
            })

    print("Snapshot updated")


if __name__ == "__main__":
    run_snapshot()