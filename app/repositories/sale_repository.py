from typing import Dict, List

from app.models.sale import Sale
from app.exceptions.sale_exceptions import SaleNotFoundError


class SaleRepository:
    def add(self, sale: Sale) -> None:
        raise NotImplementedError

    def get(self, sale_id: str) -> Sale:
        raise NotImplementedError

    def list_all(self) -> List[Sale]:
        raise NotImplementedError


class InMemorySaleRepository(SaleRepository):
    def __init__(self) -> None:
        self._storage: Dict[str, Sale] = {}

    def add(self, sale: Sale) -> None:
        self._storage[sale.sale_id] = sale

    def get(self, sale_id: str) -> Sale:
        if sale_id not in self._storage:
            raise SaleNotFoundError("Sale not found")
        return self._storage[sale_id]

    def list_all(self) -> List[Sale]:
        return list(self._storage.values())