from sqlalchemy.orm import Session

from app.db.customer_entity import Customer
from app.db.sale_entity import SaleEntity
from app.domain.sale import Sale as DomainSale, PaymentMethod
from app.exceptions.http_exceptions import BadRequest, NotFound
from app.repositories.sale_repository import SaleRepository
from app.exceptions.sale_exceptions import InvalidSaleDataError

class SaleService:
    def __init__(self):
        self.repo = SaleRepository()

    def create_sale(self, db: Session, customer_id: int, tickets: int, total_amount: float, payment_method: str) -> SaleEntity:
        customer = db.query(Customer).filter(Customer.id == customer_id).first()
        if not customer:
            raise NotFound("Customer not found")

        try:
            domain_sale = DomainSale.create(
                customer_name=customer.full_name,
                tickets=tickets,
                total_amount=total_amount,
                payment_method=PaymentMethod(payment_method),
            )
        except InvalidSaleDataError as e:
            raise BadRequest(str(e))
        except ValueError:
            # por si mandan un payment_method fuera de enum
            raise BadRequest("payment_method must be 'cash' or 'transfer'")

        entity = SaleEntity(
            sale_id=domain_sale.sale_id,
            customer_id=customer_id,
            tickets=domain_sale.tickets,
            total_amount=domain_sale.total_amount,
            payment_method=domain_sale.payment_method.value,
            status=domain_sale.status.value,
        )
        return self.repo.create(db, entity)

    def list_sales(self, db: Session) -> list[SaleEntity]:
        return self.repo.list_all(db)