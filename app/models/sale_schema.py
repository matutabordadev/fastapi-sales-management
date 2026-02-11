from pydantic import BaseModel
from typing import Literal
from datetime import datetime

class SaleCreate(BaseModel):
    customer_id: int
    tickets: int
    total_amount: float
    payment_method: Literal["cash", "transfer"]

class SaleOut(BaseModel):
    id: int
    sale_id: str
    customer_id: int
    tickets: int
    total_amount: float
    payment_method: str
    status: str
    created_at: datetime

    class Config:
        from_attributes = True