from app.models.sale import PaymentMethod
from app.services.sale_service import SaleService
from app.exceptions.sale_exceptions import SaleError


class SaleController:
    def __init__(self, service: SaleService) -> None:
        self._service = service

    def create_sale(self, customer: str, tickets: int, total: float, method: str) -> str:
        try:
            payment_method = PaymentMethod(method)
            sale = self._service.register_sale(customer, tickets, total, payment_method)
            return f"Sale created: {sale.sale_id}"
        except ValueError:
            return "Invalid payment method"
        except SaleError as e:
            return f"Error: {e}"