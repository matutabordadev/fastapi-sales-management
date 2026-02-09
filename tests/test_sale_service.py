import pytest

from app.services.sale_service import SaleService
from app.repositories.sale_repository import InMemorySaleRepository
from app.models.sale import PaymentMethod
from app.exceptions.sale_exceptions import InvalidSaleDataError


def test_service_register_sale_persists_in_repo():
    repo = InMemorySaleRepository()
    service = SaleService(repo)

    sale = service.register_sale("Mateo", 2, 30000, PaymentMethod.CASH)

    stored = repo.get(sale.sale_id)
    assert stored.sale_id == sale.sale_id
    assert stored.customer_name == "Mateo"
    assert stored.tickets == 2
    assert stored.total_amount == 30000


def test_service_register_sale_invalid_bubbles_domain_error():
    repo = InMemorySaleRepository()
    service = SaleService(repo)

    with pytest.raises(InvalidSaleDataError):
        service.register_sale("", 1, 10000, PaymentMethod.CASH)