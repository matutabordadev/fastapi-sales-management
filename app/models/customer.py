from pydantic import BaseModel, EmailStr
from typing import Optional

class CustomerCreate(BaseModel):
    full_name: str
    phone: Optional[str] = None
    email: Optional[EmailStr] = None

class CustomerOut(BaseModel):
    id: int
    full_name: str
    phone: Optional[str] = None
    email: Optional[EmailStr] = None

    class Config:
        from_attributes = True