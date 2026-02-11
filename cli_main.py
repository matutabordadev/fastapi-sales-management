from pathlib import Path

from app.controllers.sales_controller import SaleController
from app.repositories.sqlite_sale_repository import SQLiteSaleRepository
from app.services.sale_service import SaleService


def main() -> None:
    db_path = Path(__file__).parent / "sales.db"
    repo = SQLiteSaleRepository(str(db_path))

    service = SaleService(repo)
    controller = SaleController(service)

    print(controller.create_sale("Mateo", 2, 30000, "cash"))


if __name__ == "__main__":
    main()