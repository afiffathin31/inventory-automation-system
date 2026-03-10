import pandas as pd
from sqlalchemy import create_engine

engine = create_engine(
"postgresql://inventory_user:password123@localhost:5432/inventory_system"
)

df = pd.read_csv("transactions.csv")

df.to_sql(
"transactions",
engine,
if_exists="append",
index=False
)

print("Transactions loaded")