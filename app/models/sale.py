from dataclasses import dataclass, field
from enum import Enum
from uuid import uuid4

from app.exceptions.sale_exceptions import InvalidSaleDataError


class PaymentMethod(str, Enum):
    CASH = "cash"
    TRANSFER = "transfer"


class SaleStatus(str, Enum):
    CONFIRMED = "confirmed"
    CANCELLED = "cancelled"


@dataclass(frozen=True)
class Sale:
    sale_id: str
    customer_name: str
    tickets: int
    total_amount: float
    payment_method: PaymentMethod
    status: SaleStatus = field(default=SaleStatus.CONFIRMED)

    @staticmethod
    def create(customer_name: str, tickets: int, total_amount: float, payment_method: PaymentMethod) -> "Sale":
        if not customer_name or not customer_name.strip():
            raise InvalidSaleDataError("customer_name is required")
        if tickets <= 0:
            raise InvalidSaleDataError("tickets must be > 0")
        if total_amount <= 0:
            raise InvalidSaleDataError("total_amount must be > 0")

        return Sale(
            sale_id=str(uuid4()),
            customer_name=customer_name.strip(),
            tickets=tickets,
            total_amount=total_amount,
            payment_method=payment_method,
        )