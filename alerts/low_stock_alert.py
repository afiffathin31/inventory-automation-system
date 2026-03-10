import pandas as pd
import requests
from sqlalchemy import create_engine

engine = create_engine(
"postgresql://inventory_user:password123@localhost/inventory_system"
)

query = """
SELECT
s.sku,
SUM(
CASE
WHEN t.type='IN' THEN t.qty
WHEN t.type='OUT' THEN -t.qty
END
) AS stock,
s.safety_stock
FROM transactions t
JOIN sku_master s ON s.sku=t.sku
GROUP BY s.sku,s.safety_stock
HAVING SUM(
CASE
WHEN t.type='IN' THEN t.qty
WHEN t.type='OUT' THEN -t.qty
END
) < s.safety_stock
"""

df = pd.read_sql(query,engine)

if not df.empty:

    message = "⚠ Low stock detected\n"

    for _,row in df.iterrows():
        message += f"{row['sku']} stock={row['stock']}\n"

    webhook = "SLACK_WEBHOOK"

    requests.post(webhook,json={"text":message})