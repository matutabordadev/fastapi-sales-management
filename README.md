# PruebaSistema API

A FastAPI backend for managing customers and ticket sales with a clean layered architecture (controllers, services, repositories, domain).

## Features

- Versioned REST API (`/api/v1`)
- Customers: create and list
- Sales: create and list
- Domain layer with business rules (UUID sale_id, enums, validation)
- SQLite persistence with SQLAlchemy
- Swagger/OpenAPI documentation (`/docs`)
- Basic test suite

## Tech Stack

- Python 3.12
- FastAPI
- Uvicorn
- SQLAlchemy
- Pydantic
- SQLite

## Project Structure

PruebaSistema/
│
├── app/
│   ├── controllers/      # HTTP endpoints (routers)
│   ├── services/         # business use cases
│   ├── repositories/     # persistence access
│   ├── domain/           # domain entities & rules
│   ├── models/           # API schemas (Pydantic)
│   ├── db/               # SQLAlchemy base, engine/session, entities
│   ├── exceptions/       # custom exceptions
│   └── main.py           # app + router registration
│
├── tests/
├── requirements.txt
├── README.md
└── .gitignore

## Running the Project

1) Create and activate virtual environment (Windows PowerShell)

python -m venv .venv
.\.venv\Scripts\Activate.ps1

2) Install dependencies

python -m pip install -r requirements.txt

3) Start the API

python -m uvicorn app.main:app --reload

The API will be available at:

Swagger UI:
http://127.0.0.1:8000/docs

OpenAPI JSON:
http://127.0.0.1:8000/openapi.json

## API Endpoints

Base path: /api/v1

Health
- GET /api/v1/
- GET /api/v1/health

Customers
- POST /api/v1/customers/
- GET /api/v1/customers/

Example:

{
  "full_name": "Mateo Taborda",
  "phone": "3511234567",
  "email": "mateo@mail.com"
}

Sales
- POST /api/v1/sales/
- GET /api/v1/sales/

Example:

{
  "customer_id": 1,
  "tickets": 2,
  "total_amount": 30000,
  "payment_method": "cash"
}

## Database

SQLite is used for local development.
The database file (sales.db) is ignored by Git.

## Tests

Run from project root:

python -m pip install pytest
pytest

## Notes

Base.metadata.create_all() is used to create tables on startup for local development.
For production, migrations (e.g., Alembic) are recommended.