from fastapi import APIRouter, HTTPException
from sqlalchemy import text
from database.db import engine
from api.schemas.transaction import Transaction

router = APIRouter()

@router.post("/transactions")
def create_transaction(data: Transaction):

    sku = data.sku
    qty = data.qty
    tx_type = data.type
    warehouse_id = data.warehouse_id

    if qty <= 0:
        raise HTTPException(
            status_code=400,
            detail="Quantity harus lebih dari 0"
        )

    stock_query = text("""
    SELECT
    COALESCE(SUM(
    CASE
    WHEN type='IN' THEN qty
    WHEN type='OUT' THEN -qty
    WHEN type='ADJUSTMENT' THEN qty
    END
    ),0) as stock
    FROM transactions
    WHERE sku = :sku
    AND warehouse_id = :warehouse_id
    """)

    with engine.connect() as conn:
        result = conn.execute(
            stock_query,
            {"sku": sku, "warehouse_id": warehouse_id}
        ).fetchone()

    current_stock = result[0]

    if tx_type == "OUT" and qty > current_stock:
        raise HTTPException(
            status_code=400,
            detail="Stock tidak cukup"
        )

    insert_query = text("""
    INSERT INTO transactions
    (date, sku, warehouse_id, type, qty)
    VALUES (now(), :sku, :warehouse_id, :type, :qty)
    """)

    with engine.begin() as conn:
        conn.execute(insert_query,{
            "sku": sku,
            "warehouse_id": warehouse_id,
            "type": tx_type,
            "qty": qty
        })

    return {"message": "Transaction created"}