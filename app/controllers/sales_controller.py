from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.sale_schema import SaleCreate, SaleOut
from app.services.sale_service import SaleService

router = APIRouter(prefix="/sales", tags=["sales"])
service = SaleService()

@router.post("/", response_model=SaleOut)
def create_sale(payload: SaleCreate, db: Session = Depends(get_db)):
    return service.create_sale(
        db,
        payload.customer_id,
        payload.tickets,
        payload.total_amount,
        payload.payment_method,
    )

@router.get("/", response_model=list[SaleOut])
def list_sales(db: Session = Depends(get_db)):
    return service.list_sales(db)