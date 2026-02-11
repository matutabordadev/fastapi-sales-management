from fastapi import APIRouter
from app.models.health_response import HealthResponse

router = APIRouter()

@router.get("/", response_model=HealthResponse)
def root():
    return {"status": "ok"}

@router.get("/health", response_model=HealthResponse, tags=["health"])
def health():
    return {"status": "ok"}