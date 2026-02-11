from sqlalchemy.orm import Session
from app.db.customer_entity import Customer

class CustomerRepository:
    def create(self, db: Session, full_name: str, phone: str | None, email: str | None) -> Customer:
        customer = Customer(full_name=full_name.strip(), phone=phone, email=email)
        db.add(customer)
        db.commit()
        db.refresh(customer)
        return customer

    def list_all(self, db: Session) -> list[Customer]:
        return db.query(Customer).order_by(Customer.id.desc()).all()