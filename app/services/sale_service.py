from typing import List

from app.models.sale import Sale, PaymentMethod
from app.repositories.sale_repository import SaleRepository


class SaleService:
    def __init__(self, repo: SaleRepository) -> None:
        self._repo = repo

    def register_sale(
        self,
        customer_name: str,
        tickets: int,
        total_amount: float,
        payment_method: PaymentMethod,
    ) -> Sale:
        sale = Sale.create(customer_name, tickets, total_amount, payment_method)
        self._repo.add(sale)
        return sale

    def list_sales(self) -> List[Sale]:
        return self._repo.list_all()