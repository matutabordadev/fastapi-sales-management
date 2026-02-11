from sqlalchemy.orm import Session
from app.repositories.customer_repository import CustomerRepository
from app.db.customer_entity import Customer
from app.exceptions.http_exceptions import BadRequest

class CustomerService:
    def __init__(self):
        self.repo = CustomerRepository()

    def create_customer(self, db: Session, full_name: str, phone: str | None, email: str | None) -> Customer:
        if not full_name or not full_name.strip():
            raise BadRequest("full_name is required")
        return self.repo.create(db, full_name, phone, email)

    def list_customers(self, db: Session) -> list[Customer]:
        return self.repo.list_all(db)