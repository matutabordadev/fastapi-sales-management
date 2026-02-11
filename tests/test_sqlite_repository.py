from pathlib import Path

import pytest

from app.domain.sale import Sale, PaymentMethod
from app.repositories.sqlite_sale_repository import SQLiteSaleRepository
from app.exceptions.sale_exceptions import SaleNotFoundError


def test_sqlite_repo_add_and_get(tmp_path: Path):
    db_path = tmp_path / "test.db"
    repo = SQLiteSaleRepository(str(db_path))

    sale = Sale.create("Mateo", 2, 30000, PaymentMethod.CASH)
    repo.add(sale)

    loaded = repo.get(sale.sale_id)
    assert loaded.sale_id == sale.sale_id
    assert loaded.customer_name == "Mateo"
    assert loaded.tickets == 2
    assert loaded.total_amount == 30000


def test_sqlite_repo_get_missing(tmp_path: Path):
    db_path = tmp_path / "test.db"
    repo = SQLiteSaleRepository(str(db_path))

    with pytest.raises(SaleNotFoundError):
        repo.get("does-not-exist")