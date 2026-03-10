from pydantic import BaseModel

class Transaction(BaseModel):
    sku: str
    qty: int
    type: str
    warehouse_id: int