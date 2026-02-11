import pytest

from app.domain.sale import PaymentMethod, Sale
from app.exceptions.sale_exceptions import InvalidSaleDataError


def test_create_sale_ok():
    sale = Sale.create("Mateo", 2, 30000, PaymentMethod.CASH)
    assert sale.customer_name == "Mateo"
    assert sale.tickets == 2
    assert sale.total_amount == 30000
    assert sale.payment_method == PaymentMethod.CASH
    assert sale.sale_id  # no vacío


@pytest.mark.parametrize(
    "customer,tickets,total,method,expected_msg",
    [
        ("", 1, 10000, PaymentMethod.CASH, "customer_name is required"),
        ("   ", 1, 10000, PaymentMethod.CASH, "customer_name is required"),
        ("Mateo", 0, 10000, PaymentMethod.CASH, "tickets must be > 0"),
        ("Mateo", -1, 10000, PaymentMethod.CASH, "tickets must be > 0"),
        ("Mateo", 1, 0, PaymentMethod.CASH, "total_amount must be > 0"),
        ("Mateo", 1, -10, PaymentMethod.CASH, "total_amount must be > 0"),
    ],
)
def test_create_sale_invalid(customer, tickets, total, method, expected_msg):
    with pytest.raises(InvalidSaleDataError) as exc:
        Sale.create(customer, tickets, total, method)
    assert expected_msg in str(exc.value)