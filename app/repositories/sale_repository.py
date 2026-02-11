from sqlalchemy.orm import Session
from app.db.sale_entity import SaleEntity

class SaleRepository:
    def create(self, db: Session, entity: SaleEntity) -> SaleEntity:
        db.add(entity)
        db.commit()
        db.refresh(entity)
        return entity

    def list_all(self, db: Session) -> list[SaleEntity]:
        return db.query(SaleEntity).order_by(SaleEntity.id.desc()).all()