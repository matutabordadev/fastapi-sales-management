from fastapi import FastAPI

# Routers
from app.controllers.health_controller import router as health_router
from app.controllers.customers_controller import router as customers_router
from app.controllers.sales_controller import router as sales_router

# DB
from app.db.database import engine
from app.db.base import Base

# Entities (importar solo para que SQLAlchemy cree las tablas)
from app.db.customer_entity import Customer  # noqa: F401
from app.db.sale_entity import SaleEntity    # noqa: F401


# Crear tablas
Base.metadata.create_all(bind=engine)

# App
app = FastAPI(title="PruebaSistema API")

# Routers versionados
app.include_router(health_router, prefix="/api/v1")
app.include_router(customers_router, prefix="/api/v1")
app.include_router(sales_router, prefix="/api/v1")