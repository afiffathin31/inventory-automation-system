from fastapi import FastAPI
from sqlalchemy import text
from database.db import engine
from api.routes.transactions import router as transaction_router


app = FastAPI()


@app.get("/")
def root():
    return {"message": "Inventory API running"}
app.include_router(transaction_router)

@app.get("/stock/{sku}")
def get_stock(sku: str):

    query = text("""
        SELECT
            SUM(
                CASE
                    WHEN type='IN' THEN qty
                    WHEN type='OUT' THEN -qty
                    WHEN type='ADJUSTMENT' THEN qty
                END
            ) as stock
        FROM transactions
        WHERE sku = :sku
    """)

    with engine.connect() as conn:
        result = conn.execute(query, {"sku": sku}).fetchone()

    stock = result[0] if result[0] else 0

    return {
        "sku": sku,
        "stock": stock
    }