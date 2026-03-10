import pandas as pd
from sqlalchemy import text
from database.db import engine


def calculate_stock():

    query = """
    SELECT
        sku,
        warehouse_id,
        SUM(
            CASE
                WHEN type='IN' THEN qty
                WHEN type='OUT' THEN -qty
                WHEN type='ADJUSTMENT' THEN qty
            END
        ) as stock
    FROM transactions
    GROUP BY sku, warehouse_id
    """

    with engine.connect() as conn:
        df = pd.read_sql(query, conn)

    return df